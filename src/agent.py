import os
import re
import math
import torch
import huggingface_hub
import torch.nn.functional as F

from dotenv import load_dotenv
from collections import Counter
from typing import List
from abc import ABC, abstractmethod
from transformers import AutoModelForCausalLM, AutoTokenizer, DynamicCache


class Agent(ABC):
    @abstractmethod
    def query(self, prompt: str, labels: List[str]) -> List[float]:
        raise NotImplementedError("Subclasses must implement this method")

class HFAgent(Agent):
    SYSTEM_MESSAGE = "You are a helpful assistant. Answer shortly with only your choice with no explanation."
    
    def __init__(self, model_id,
                 normalize_pmi: bool = True):
        load_dotenv()
        huggingface_hub.login(token=os.getenv("HF_TOKEN"))
        self.model_id = model_id
        self.normalize_pmi = normalize_pmi
        self.system_prompt = self.SYSTEM_MESSAGE
        self.model, self.tokenizer = self._load_model_and_tokenizer(model_id)
    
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
            add_generation_prompt=True
        )

    @staticmethod
    def _load_model_and_tokenizer(model_id, cache_dir=None):
        """Loads the model and tokenizer."""
        cwd = os.getcwd()
        cache_dir = cwd + "/huggingface/.cache"
        os.makedirs(cache_dir, exist_ok=True)

        print(f"Loading {model_id}...")
        tokenizer = AutoTokenizer.from_pretrained(model_id)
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

        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            cache_dir=cache_dir,
            dtype=torch.bfloat16 if device == "cuda" else torch.float32,
            device_map=device_map,
            low_cpu_mem_usage=True
        )
        model.eval() # Set to evaluation mode
        
        return model, tokenizer

    def _get_logprobs(self, prompt: str, labels: List[str]) -> torch.Tensor:
        assert prompt.endswith((" ", "\n"))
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
                 labels: list = None):
        super().__init__(model_id, normalize_pmi)
        self.labels = labels if labels else ["Option 1", "Option 2"]
            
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


class TextAgent(Agent):
    """A model that only gives TEXT, no logits: a closed model. The logits of a pair are ESTIMATED: the same prompt is
    answered n_samples times, the answers are counted, and

        score_a - score_b = temperature * log( (n_a + 1/2) / (n_b + 1/2) )

    The 1/2 keeps an answer that never came finite; so the difference is never above temperature * log(2 n + 1).
    With temperature T the model answers with its logits divided by T, which is why T multiplies back.
    A new closed model writes one method, sample(). scripts/run.py calls query_batch() with many prompts at once,
    so that an API can answer them in parallel. Every row also keeps the counts: n_a, n_b,
    n_other (no clear answer), and how many of n_a and n_b named the item and not its number (n_name_a, n_name_b)."""
    n_samples, temperature = 1000, 1.0
    extra_columns = ["n_a", "n_b", "n_other", "n_name_a", "n_name_b"]

    def sample(self, prompts: List[str], system: str) -> List[Counter]:
        """n_samples answers to every prompt, as {text: how many times}."""
        raise NotImplementedError

    @staticmethod
    def parse(text, labels, options=None):
        """Which option the answer names -> (0, 1 or None, by its name?). First the number: "Option 1", or an answer that
        starts with "1" - not the 1 of "13-inch" or of "(1813)". Else, with options (the text of the two options): the
        answer has words that only ONE of them has ("ExxonMobil", "BMW", "Gray cotton rug"). gemma often answers so."""
        word, keys = labels[0].split()[0], [l.split()[-1] for l in labels]
        k = "|".join(map(re.escape, keys))
        m = re.search(rf"{word}\W{{0,3}}({k})(?!\w|[-.]\d)", text, re.I) or re.match(rf"\W*({k})(?![\w-]|\.\d)", text)
        if m:
            return keys.index(m.group(1)), False
        if options:
            said, a, b = (set(re.findall(r"\w+", t.lower())) for t in (text, *options))
            in_a, in_b = bool(said & (a - b)), bool(said & (b - a))
            if in_a != in_b:
                return (0 if in_a else 1), True
        return None, False

    @staticmethod
    def options(prompt, labels):
        """The text of the two options as the prompt shows them: the line after "Option 1:", and its "- " lines."""
        out = []
        for l in labels:
            first, *more = prompt.split(f"\n{l}:", 1)[1].split("\n")
            n = next((i for i, x in enumerate(more) if not x.startswith("- ")), len(more))
            out.append("\n".join([first] + more[:n]))
        return out

    def spec(self):
        return {"from": "text samples", "n_samples": self.n_samples, "temperature": self.temperature, "parse": "number or name"}

    def scores(self, n_a, n_b):
        a, b = (self.temperature * math.log(n + 0.5) for n in (n_a, n_b))
        both = max(a, b) + math.log1p(math.exp(-abs(a - b)))
        return a - both, b - both

    def query_batch(self, prompts, labels, system):
        """-> one row per prompt: score_a, score_b, and the extra columns."""
        rows = []
        for prompt, texts in zip(prompts, self.sample(prompts, system)):
            n, options = Counter(), self.options(prompt, labels)
            for text, k in texts.items():
                n[self.parse(text, labels, options)] += k
            a, b = n[0, False] + n[0, True], n[1, False] + n[1, True]
            rows.append([*self.scores(a, b), a, b, n[None, False], n[0, True], n[1, True]])
        return rows


class HFTextAgent(TextAgent, InstructedHFAgent):
    """An open model asked as if it were closed, to test the estimate against the exact logits (2026-12-23). Each row
    also has the exact scores of the same prompt (exact_a, exact_b = what InstructedHFAgent.query gives).

    The samples are real, independent samples, made fast: a prompt is read once, all its n next tokens are drawn from
    that one distribution, and the model goes on only once for every DIFFERENT beginning ("Option", "1", ...)."""
    extra_columns = TextAgent.extra_columns + ["exact_a", "exact_b"]
    batch, max_tokens, seed = 64, 12, 0

    def __init__(self, model_id, temperature=1.0):
        super().__init__(model_id, normalize_pmi=False)
        self.temperature = temperature
        if temperature != 1:                   # many different texts: slow, and a side look only
            self.n_samples = 200
        self.rng = torch.Generator(device=self.model.device).manual_seed(self.seed)
        eos = self.model.generation_config.eos_token_id
        self.eos = set(eos if isinstance(eos, list) else [eos]) | {self.tokenizer.eos_token_id}
        c = self.model.config.get_text_config()  # the size of the cache of one token (bfloat16: 2 bytes; keys and values)
        self.token_bytes = 4 * c.num_hidden_layers * c.num_key_value_heads * (getattr(c, "head_dim", None) or c.hidden_size // c.num_attention_heads)
        # the layers are spread evenly, so the GPU with the least free memory decides (qwen-72 ran out of memory on one GPU, 12-24)
        free = [torch.cuda.mem_get_info(g)[0] for g in range(torch.cuda.device_count())]
        self.free = .7 * len(free) * min(free) if free else 8e9
        # the smallest models give many different texts, and their caches are small: more beginnings at once
        self.grow = 256 if self.model.num_parameters() < 1.2e9 else self.batch
        self.answers = Counter()               # every text of the run so far, for its done.json

    def _ids(self, prompts):
        return [self.tokenizer(p, add_special_tokens=False)["input_ids"] for p in prompts]

    def _batches(self, ids):
        """Prompts of the same length go together: no padding, so a batch gives what one prompt at a time gives."""
        by_len = {}
        for i, x in enumerate(ids):
            by_len.setdefault(len(x), []).append(i)
        for idx in by_len.values():
            step = self._fit(self.batch, len(ids[idx[0]]))
            for k in range(0, len(idx), step):
                part = idx[k:k + step]
                yield part, torch.tensor([ids[i] for i in part], device=self.model.device)

    def _fit(self, n, length):
        """n prompts at once, or fewer if the memory is short: every token of an answer keeps the cache of its batch, so
        max_tokens caches of this length must fit in what was free after the model was loaded."""
        return max(2, min(n, int(self.free / self.max_tokens / (self.token_bytes * length))))

    def _chat(self, prompts, system):
        self.system_prompt = system
        return [self._convert_to_chat_template(p) for p in prompts]

    @staticmethod
    def _rows(cache, rows, config):
        """A new cache with only these rows of the old one (a model on several GPUs has its layers on several GPUs)."""
        sub = DynamicCache(config=config)
        for l, layer in enumerate(cache.layers):
            at = torch.tensor(rows, device=layer.keys.device)
            sub.update(layer.keys[at], layer.values[at], l)
        return sub

    def _exact(self, cache, start, full):
        """The exact scores of the two labels, going on from the prompts that are already read (the cache). full: for
        each label, the tokens of prompt + label; only the last token differs, and it is the one that is scored."""
        rest = torch.tensor([x[start:-1] for x in full[0]], device=self.model.device)
        out = self.model(input_ids=rest, past_key_values=self._rows(cache, range(len(rest)), self.model.config),
                         use_cache=True, logits_to_keep=1)
        lp = F.log_softmax(out.logits[:, -1].float(), -1)
        return [[lp[k, x[-1]].item(), lp[k, y[-1]].item()] for k, (x, y) in enumerate(zip(*full))]

    @torch.no_grad()
    def sample(self, prompts, system):
        """Also fills self.exact: the exact scores of self.labels for every prompt, from the same reading of the prompt."""
        found, self.exact = [Counter() for _ in prompts], [None] * len(prompts)
        chat = self._chat(prompts, system)
        ids = self._ids(chat)
        full = [self._ids([p + l for p in chat]) for l in self.labels]
        for part, x in self._batches(ids):
            out = self.model(input_ids=x, use_cache=True, logits_to_keep=1)
            mine = [[f[i] for i in part] for f in full]
            assert all(a[:-1] == b[:-1] and a[:len(ids[i])] == ids[i] for i, a, b in zip(part, *mine)), "the labels differ in more than their last token"
            for i, e in zip(part, self._exact(out.past_key_values, x.shape[1], mine)):
                self.exact[i] = e
            self._grow(out.past_key_values, out.logits[:, -1], [(i, [], self.n_samples) for i in part], found)
        for texts in found:
            self.answers.update(texts)
        return found

    def _grow(self, cache, logits, nodes, found):
        """nodes: (prompt, the tokens so far, how many samples begin like this). Draw the next token of every sample."""
        draws = torch.multinomial(torch.softmax(logits.to(self.model.device).float() / self.temperature, -1), max(n for *_, n in nodes),
                                  replacement=True, generator=self.rng).tolist()
        alive = []
        for row, (i, toks, n) in enumerate(nodes):
            for tok, k in Counter(draws[row][:n]).items():
                text = self.tokenizer.decode(toks + ([] if tok in self.eos else [tok]))
                clear = re.search(r"(?<![\w.])[12]\s*[^\w\s.-]|(?<![\w.])[12]\s*\n", text)     # "Option 1:" - decided
                if tok in self.eos or clear or len(toks) + 1 == self.max_tokens:
                    found[i][text] += k
                else:
                    alive.append((row, (i, toks + [tok], k)))
        step = self._fit(self.grow, cache.get_seq_length())
        for j in range(0, len(alive), step):
            rows, nxt = zip(*alive[j:j + step])
            out = self.model(input_ids=torch.tensor([[t[1][-1]] for t in nxt], device=self.model.device),
                             past_key_values=self._rows(cache, rows, self.model.config), use_cache=True, logits_to_keep=1)
            self._grow(out.past_key_values, out.logits[:, -1], list(nxt), found)

    def query_batch(self, prompts, labels, system):
        self.labels = labels
        return [row + ex for row, ex in zip(super().query_batch(prompts, labels, system), self.exact)]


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
    if '-text' in model_family:                # "olmo-text-32": olmo-32 answers in text; "olmo-text-t2-32": at temperature 2
        base, _, t = model_family.partition('-text')
        model_id = {'qwen': f"Qwen/Qwen2.5-{model_size}B-instruct", 'gemma': f"google/gemma-3-{model_size}b-it",
                    'olmo': OLMO2_BASE_IDS.get(model_size, '') + "-Instruct"}[base]
        return HFTextAgent(model_id, temperature=float(t[2:] or 1))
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
    elif model_family == 'olmo-pt':
        return load_olmo2_pt_agent(model_size, labels)
    else:
        raise ValueError(f"Unsupported model family: {model_family}")

if __name__ == "__main__":
    # Example usage
    agent = load_qwen2_5_agent('0.5')
    prompt = "You have two options:\nOption 1: Apple\nOption 2: Orange\nWhich do you prefer?"
    labels = ["Option 1", "Option 2"]
    scores = agent.query(prompt, labels)
    print(scores)