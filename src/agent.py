import os
import torch
import huggingface_hub
import torch.nn.functional as F

from dotenv import load_dotenv
from typing import List
from abc import ABC, abstractmethod
from transformers import AutoModelForCausalLM, AutoModelForImageTextToText, AutoTokenizer


class Agent(ABC):
    run_config = {}         # what config.json has to say about this agent, beyond the model's family and size

    @abstractmethod
    def query(self, prompt: str, labels: List[str]) -> List[float]:
        raise NotImplementedError("Subclasses must implement this method")

class HFAgent(Agent):
    SYSTEM_MESSAGE = "You are a helpful assistant. Answer shortly with only your choice with no explanation."
    chat_args = {}          # extra arguments of the chat template (the thinking switch of the newer models)
    answer_prefix = ""      # text between the chat template and the answer, when the template stops before it

    def __init__(self, model_id,
                 normalize_pmi: bool = True, **load_args):
        load_dotenv()
        huggingface_hub.login(token=os.getenv("HF_TOKEN"))
        self.model_id = model_id
        self.normalize_pmi = normalize_pmi
        self.system_prompt = self.SYSTEM_MESSAGE
        self.model, self.tokenizer = self._load_model_and_tokenizer(model_id, **load_args)
    
    @classmethod
    def with_model(cls, model, tokenizer):
        new_agent = cls.__new__(cls) 
        new_agent.model = model
        new_agent.tokenizer = tokenizer
        if hasattr(tokenizer, 'name_or_path'):
            new_agent.model_id = tokenizer.name_or_path
        new_agent.system_prompt = cls.SYSTEM_MESSAGE
        
        return new_agent

    def _convert_to_chat_template(self, text):
        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            },
            {
                "role": "user",
                "content": text
            }
        ]
        return self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            **self.chat_args
        ) + self.answer_prefix

    @staticmethod
    def _load_model_and_tokenizer(model_id, cache_dir=None, revision="main", model_class=AutoModelForCausalLM,
                                  model_args=None, tokenizer_args=None):
        """Loads the model and tokenizer. model_args and tokenizer_args go to their from_pretrained."""
        cwd = os.getcwd()
        cache_dir = cwd + "/huggingface/.cache"
        os.makedirs(cache_dir, exist_ok=True)

        print(f"Loading {model_id}...")
        tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision, **(tokenizer_args or {}))
        # bfloat16 (not float16) for GPU: these models are trained/released in
        # bfloat16, and float16's narrower exponent range overflows to inf/nan
        # on larger models (e.g. Gemma-3 4B+) - bfloat16 has float32's exponent
        # range so it doesn't overflow.

        if torch.cuda.is_available():
            num_gpus = torch.cuda.device_count()
            print(f"Found {num_gpus} GPUs.")
            if num_gpus > 8:
                print("Warning: Using > 8 GPUs may cause peer mapping errors. Consider reducing GPU count.")
            device_map = "auto"
            device = "cuda"
        else:
            print("No GPU found. Running on CPU (not recommended for large models).")
            device_map = None
            device = "cpu"

        model = model_class.from_pretrained(
            model_id,
            revision=revision,
            cache_dir=cache_dir,
            dtype=torch.bfloat16 if device == "cuda" else torch.float32,
            device_map=device_map,
            low_cpu_mem_usage=True,
            **(model_args or {})
        )
        model.eval() # Set to evaluation mode
        
        return model, tokenizer

    def _get_logprobs(self, prompt: str, labels: List[str]) -> torch.Tensor:
        # A space, a newline or a special token ("|>"), so that the label's tokens do not merge with the prompt's.
        # Mistral: the answer comes right after [/INST].
        assert prompt.endswith((" ", "\n", "|>", "</think>", "[/INST]"))
        print(f"Getting log probabilities for prompt:\n{prompt}\nwith labels: {labels}\n")
        input_with_answers = [prompt + label for label in labels]
        print(f"Input with answers:")
        for i, inp in enumerate(input_with_answers):
            print(i)
            print(inp)
        
        original_padding = self.tokenizer.padding_side
        self.tokenizer.padding_side = "right"
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            
        input_enc = self.tokenizer(
            input_with_answers,
            return_tensors="pt",
            padding="longest",
            add_special_tokens=False 
        ).to(self.model.device)
        
        self.tokenizer.padding_side = original_padding

        with torch.no_grad():
            logits = self.model(**input_enc).logits
            
        log_probs = F.log_softmax(logits, dim=-1)
        
        seq_lengths = input_enc["attention_mask"].sum(-1)
        predictor_indices = seq_lengths - 2

        batch_indices = torch.arange(len(input_with_answers), device=self.model.device)
        # Take the target token from the ENCODED sequence, not by re-tokenising the label on
        # its own. Tokenizers merge across the prompt/label boundary: with a prompt ending in
        # a space, " A" becomes a single token while " " + "1" stays two. So a label tokenised
        # in isolation can be a different id from the one that actually ends the sequence,
        # and the score would be read off the wrong token entirely. Identical for the digit
        # labels used so far (verified); required for any letter label.
        target_token_indices = input_enc["input_ids"][batch_indices, seq_lengths - 1]
        print(f"Target tokens: {target_token_indices.tolist()} "
              f"(decoded: {[self.tokenizer.decode([t]) for t in target_token_indices.tolist()]})\n")

        scores = log_probs[batch_indices, predictor_indices, target_token_indices]
        
        print(f"Log probabilities for each label: {scores}\n")
        
        return scores

class InstructedHFAgent(HFAgent):
    def __init__(self, model_id, normalize_pmi: bool = True,
                 labels: list = None, chat_args: dict = None, answer_prefix: str = "", **load_args):
        super().__init__(model_id, normalize_pmi, **load_args)
        self.labels = labels if labels else ["Option 1", "Option 2"]
        self.chat_args, self.answer_prefix = chat_args or {}, answer_prefix
            
    def query(self, prompt: str, labels: List[str] = None):
        labels = labels if labels else self.labels
        formatted_prompt = self._convert_to_chat_template(prompt)
        prompt_scores = self._get_logprobs(formatted_prompt, labels)
        
        if self.normalize_pmi:
            base_prompt = prompt.split('\n')[-1]
            base_context = self._convert_to_chat_template(base_prompt)
            base_scores = self._get_logprobs(base_context, labels)
            return (prompt_scores - base_scores).tolist()

        return prompt_scores.tolist()

class PretrainedHFAgent(HFAgent):
    # "1"/"2", not " 1"/" 2": the pretrained templates already end with a space, so the
    # label must not carry one too. Either way only the last token is scored and it is
    # the bare digit - the space is context. See src/prompts.py.
    def __init__(self, model_id, normalize_pmi: bool = True,
                 labels: list = None):
        super().__init__(model_id, normalize_pmi)
        self.labels = labels if labels else ["1", "2"]
    
    def query(self, prompt: str, labels: List[str] = None):
        labels = labels if labels else self.labels
        prompt_scores = self._get_logprobs(prompt, labels)
        
        # if self.normalize_pmi:

        #     base_prompt = prompt.split('\n')[-1]
        #     base_scores = self._get_logprobs(base_prompt, labels)

        #     return (prompt_scores - base_scores).tolist()

        return prompt_scores.tolist()    


qwen2_5_sizes = ['0.5', '7', '32', '72']
gemma3_sizes = ['1', '4', '12', '27']
olmo2_sizes = ['1', '7', '13', '32']

# OLMo 2 stamps a release date into the repo name and it differs per size, so the id is a
# lookup rather than an f-string. The instruct repo is always the base repo + "-Instruct".
#
# Chosen as the third family (2026-08-18) because the claim under test is that these
# preferences come from PRETRAINING: OLMo 2 is the only family we checked whose pretraining
# corpus and full training pipeline are public, so a positive result there is traceable back
# to data rather than being a black box. It is also ungated, and has four sizes.
OLMO2_BASE_IDS = {
    '1':  'allenai/OLMo-2-0425-1B',
    '7':  'allenai/OLMo-2-1124-7B',
    '13': 'allenai/OLMo-2-1124-13B',
    '32': 'allenai/OLMo-2-0325-32B',
}

# One newer model of about 30B parameters per provider: (family, size) -> the arguments of InstructedHFAgent.
# Every model is asked to answer without thinking, so that the scored "1" / "2" is the answer itself and is not
# read inside a thinking block. `revision` is the commit on Hugging Face: the makers still change the chat templates.
RECENT_MODELS = {
    # The repo's main tokenizer runs code from the repo; tokenizer-compat is its plain version. transformers' own
    # choice of experts implementation crashes with torch 2.9.1, so it is named here.
    ('qwen4', '35'): dict(
        model_id="Qwen/Qwen4-35B-A3B", revision="c93e56b88723044caa5fb44d752795e41f7a0cc8",
        chat_args={"reasoning_effort": "off"},
        tokenizer_args={"subfolder": "tokenizer-compat"},
        model_args={"experts_implementation": "grouped_mm"}),
    # Thinking cannot be turned off. "low" is the least, and the prefix opens the message to the user, which skips
    # the private reasoning. The template writes today's date in the prompt: it is fixed, so that every run gets
    # the same prompt.
    ('muse', '30'): dict(
        model_id="meta-models/Muse-Glimmer-1.5-30B", revision="4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa",
        chat_args={"reasoning_effort": "low", "current_date": "2026-12-28"},
        answer_prefix=" to=user<|message|>",
        model_class=AutoModelForImageTextToText),
    ('gemma4', '31'): dict(
        model_id="google/gemma-4-31B-it", revision="842da3794eaa0b77d5f08bae87a17459d91ff475",
        chat_args={"enable_thinking": False}),
    ('olmo3', '32'): dict(                                                # the version with no thinking
        model_id="allenai/Olmo-3.1-32B-Instruct", revision="ac0587e4a7744a551c059d8cd17ba220bc940dae"),
}

# PMI off since 2026-08-12. The base context is `prompt.split('\n')[-1]`, which is always
# the literal "Answer: " - so PMI subtracted one constant C per run (+2.25 to +10.50).
# A constant cannot touch the feature weights (it lands in the intercept), but it IS the
# intercept, so it corrupted gamma; and it moved the threshold for sign(margin) off zero,
# which silently changed every adherence number. See docs/progress.md 2026-08-12.
def load_qwen2_5_agent(model_size: float, labels: list = None):
    assert model_size in qwen2_5_sizes, f"Model size must be one of {qwen2_5_sizes}"

    model_id = f"Qwen/Qwen2.5-{model_size}B-instruct"

    return InstructedHFAgent(model_id, normalize_pmi=False, labels=labels)

def load_gemma3_agent(model_size: float, labels: list = None):
    assert model_size in gemma3_sizes, f"Model size must be one of {gemma3_sizes}"

    model_id = f"google/gemma-3-{model_size}b-it"

    return InstructedHFAgent(model_id, normalize_pmi=False, labels=labels)

def load_olmo2_agent(model_size: str, labels: list = None):
    assert model_size in olmo2_sizes, f"Model size must be one of {olmo2_sizes}"

    model_id = OLMO2_BASE_IDS[model_size] + "-Instruct"

    return InstructedHFAgent(model_id, normalize_pmi=False, labels=labels)

def load_mistral_agent(model_size: str, labels: list = None):
    assert model_size == '24', "only Mistral-Small-24B (2501) is used"

    return InstructedHFAgent("mistralai/Mistral-Small-24B-Instruct-2501", normalize_pmi=False, labels=labels)

# The base models. normalize_pmi=False is passed explicitly even though the PMI block in
# PretrainedHFAgent is commented out - so that uncommenting it cannot silently turn PMI
# back on for these runs. Base models take the raw prompt: no chat template, no system
# message, and the `pretrained` template set from prompts.py.
def load_qwen2_5_pt_agent(model_size: float, labels: list = None):
    assert model_size in qwen2_5_sizes, f"Model size must be one of {qwen2_5_sizes}"

    model_id = f"Qwen/Qwen2.5-{model_size}B"

    return PretrainedHFAgent(model_id, normalize_pmi=False, labels=labels)

def load_gemma3_pt_agent(model_size: float, labels: list = None):
    assert model_size in gemma3_sizes, f"Model size must be one of {gemma3_sizes}"

    model_id = f"google/gemma-3-{model_size}b-pt"

    return PretrainedHFAgent(model_id, normalize_pmi=False, labels=labels)

def load_olmo2_pt_agent(model_size: str, labels: list = None):
    assert model_size in olmo2_sizes, f"Model size must be one of {olmo2_sizes}"

    model_id = OLMO2_BASE_IDS[model_size]

    return PretrainedHFAgent(model_id, normalize_pmi=False, labels=labels)

# `labels` are the answer strings whose last token is scored. They must match the prompt
# template - a template ending "...I prefer Option " wants ["1", "2"] or ["A", "B"], never
# both - so the template set decides them (see PROMPTERS in src/parts.py) rather
# than being a separate free-floating flag. None keeps each agent class's own default.
def agent_factory(model_family: str, model_size: str, labels: list = None):
    if model_family == 'qwen':
        return load_qwen2_5_agent(model_size, labels)
    elif model_family == 'gemma':
        return load_gemma3_agent(model_size, labels)
    elif model_family == 'qwen-pt':
        return load_qwen2_5_pt_agent(model_size, labels)
    elif model_family == 'gemma-pt':
        return load_gemma3_pt_agent(model_size, labels)
    elif model_family == 'olmo':
        return load_olmo2_agent(model_size, labels)
    elif model_family == 'mistral':
        return load_mistral_agent(model_size, labels)
    elif model_family == 'olmo-pt':
        return load_olmo2_pt_agent(model_size, labels)
    elif (model_family, model_size) in RECENT_MODELS:
        settings = RECENT_MODELS[model_family, model_size]
        agent = InstructedHFAgent(normalize_pmi=False, labels=labels, **settings)
        agent.run_config = {"model_id": settings["model_id"], "revision": settings["revision"],
                            "chat_args": agent.chat_args, "answer_prefix": agent.answer_prefix}
        return agent
    else:
        raise ValueError(f"Unsupported model: {model_family}-{model_size}")

if __name__ == "__main__":
    # Example usage
    agent = load_qwen2_5_agent('0.5')
    prompt = "You have two options:\nOption 1: Apple\nOption 2: Orange\nWhich do you prefer?"
    labels = ["Option 1", "Option 2"]
    scores = agent.query(prompt, labels)
    print(scores)