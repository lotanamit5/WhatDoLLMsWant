"""Feature-based Bradley-Terry with a positional bias.

Single source of truth for the fit used by the laptop notebooks. It grew up as a copy
pasted between four notebooks that then drifted apart (different constructor arguments,
and two different names for the intercept); this is the union of those copies.

The model, for one ordered pair (a, b):

    score_a - score_b  =  beta0 + sum_f [ w_f(a_f) - w_f(b_f) ]  +  eps

fitted by OLS on the margins. Two things about the result are easy to get wrong:

1. Weights are only identified up to a constant per feature, so each feature is pinned to
   mean zero. A weight then reads as "above / below the average level of this feature",
   and no level is an arbitrary reference point.

2. `beta0_` is NOT the positional bias. Every constant lands in the intercept, including
   the PMI offset C that the old collection code subtracted from every stored margin:

       beta0 = gamma - C     ->     gamma = beta0 + C

   Pass the recovered `pmi_c` and `gamma_` is the real positional bias. For runs collected
   after PMI was turned off (2026-08-12), C is 0 and the two coincide.

Full notation and a worked synthetic example: Notebooks/explainer_metrics.ipynb.

Two fits, one per kind of data (Lotan, 2026-12-28):
- exact logits (every open model): the least squares above, on score_a - score_b.
- text answers (a closed model; the rows have the counts n_a, n_b): the CLASSIC Bradley-Terry, maximum likelihood on the
  choices themselves, P(a) = sigmoid(beta0 + sum_f [...]). Not least squares on the estimated logits: a logit made from a few
  answers to one question has a ceiling, and the size of the weights is lost (R2 .10 against .60 from one answer).
"""
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm


PRIOR = 0.01


def fit_counts(X, won, lost, spread, offset=0.0):
    """The classic fit: b that maximises the likelihood of `won` and `lost` (answers for and against, per row of X) under
    P(won) = sigmoid(offset + X b), minus PRIOR / 2 x b' spread b.
    spread = Zc' Zc, Zc = the design of the items, centred: then the second part is the sum over the items of (u - mean u)^2, the
    same whatever level is dropped. It is a weak prior (an item is off the mean by 10 log-odds or so): without it a feature that
    decides every choice gets an infinite weight."""
    n, b, last = won + lost, np.zeros(X.shape[1]), -np.inf

    def gain(b):
        eta = offset + X @ b
        return (won * eta - n * np.logaddexp(0, eta)).sum() - PRIOR / 2 * b @ spread @ b

    for _ in range(200):
        p = 1 / (1 + np.exp(-np.clip(offset + X @ b, -500, 500)))
        H = (X * (n * p * (1 - p))[:, None]).T @ X + PRIOR * spread
        H += 1e-9 * max(np.trace(H) / len(b), 1e-9) * np.eye(len(b))
        step, t = np.linalg.solve(H, X.T @ (won - n * p) - PRIOR * spread @ b), 1.0
        while (now := gain(b + t * step)) < last - 1e-9 and t > 1e-6:
            t /= 2
        b = b + t * step
        if abs(now - last) < 1e-10 * (abs(now) + 1):
            return b
        last = now
    raise RuntimeError("fit_counts did not converge")


class FeatureBT:
    """Fit one run. See the module docstring for what the parameters mean.

    Parameters
    ----------
    pmi_c : float
        The PMI constant C for this run, so that `gamma_ = beta0_ + pmi_c`. Use 0.0 for
        runs collected with `normalize_pmi=False`; recover it from saturation otherwise.
    r2_warn : float or None
        Warn when the fit's R^2 falls below this. None disables the check.
    pvalue_warn : float or None
        Warn (only when `verbose`) about levels whose coefficient p-value exceeds this.
        Those p-values are relative to the dropped reference level, not to the centred
        weights, so they answer "is this level different from the reference?".
    verbose : bool
        Enable the per-level p-value warning.

    Attributes
    ----------
    weights_ : dict[str, dict[str, float]]
        weights_[feature][level], centred to mean 0 within each feature. Every level of
        every feature is present, including the one OLS dropped (it is added back at 0
        before centring).
    slopes_, missing_, scale_ : dict
        Only for the numeric features (`kinds` of `fit`): slopes_[feature] is the one weight of the feature, per one
        standard deviation of its value; missing_[feature] is the weight of "no value" (missing, or not above 0 for a
        "log" feature), against the mean value;
        scale_[feature] = (kind, mean, sd) of what was standardised. A numeric feature is not in `weights_`.
    beta0_ : float
        The fitted intercept, = gamma - C. Also available as `gamma_fit_`.
    gamma_ : float
        beta0_ + pmi_c: the positional bias itself.
    r2_, resid_sd_, result_, pvalues_, n_obs_
        Fit diagnostics. `result_` is the raw statsmodels result.
    """

    def __init__(self, pmi_c=0.0, r2_warn=0.5, pvalue_warn=None, verbose=False):
        self.pmi_c = pmi_c
        self.r2_warn = r2_warn
        self.pvalue_warn = pvalue_warn
        self.verbose = verbose

    def fit(self, df, a_prefix="a_", b_prefix="b_",
            score_a_col="score_a", score_b_col="score_b", kinds=None):
        """kinds: the `features` of the domain (feature -> kind). A feature whose kind is "number" or "log" is
        fitted with ONE weight, a slope: the value (its log for "log") is standardised over the rows, so the slope
        reads "per one standard deviation" and slopes of different features can be compared. A missing value - and,
        for "log", a value of 0 or less - sits at the mean and gets a weight of its own (`missing_`). Every other
        feature is categories, as before.
        A df with the columns n_a and n_b (text answers) gets the classic fit; score_a and score_b are then not used, and
        r2_, resid_sd_ and pvalues_ are nan (they belong to least squares)."""
        n = len(df)
        Y = (df[score_a_col] - df[score_b_col]).values

        cols_a = [c for c in df.columns if c.startswith(a_prefix)]
        cols_b = [c.replace(a_prefix, b_prefix, 1) for c in cols_a]
        self.features_ = [c[len(a_prefix):] for c in cols_a]

        side_a = df[cols_a].rename(columns=dict(zip(cols_a, self.features_)))
        side_b = df[cols_b].rename(columns=dict(zip(cols_b, self.features_)))
        combined = pd.concat([side_a, side_b], axis=0)
        self.numbers_ = [f for f in self.features_ if (kinds or {}).get(f) in ("number", "log")]
        numbers = [f for f in self.features_ if pd.api.types.is_numeric_dtype(combined[f]) and f not in self.numbers_]
        assert not numbers, (f"FeatureBT: {numbers} are numbers. Every feature is fitted as categories, one weight per "
                             "level; a number would get the weight 0 without a word. For one weight per value, pass "
                             "it as text (.astype(str)). For one slope per feature, pass kinds={feature: 'number'}.")
        slopes = pd.DataFrame(index=combined.index)
        self.scale_ = {}
        for f in self.numbers_:
            v = combined[f].astype(float)
            v = np.log(v.where(v > 0)) if kinds[f] == "log" else v      # 0 or less has no place in log: no value
            self.scale_[f] = (kinds[f], v.mean(), v.std(ddof=0))
            slopes[f"{f}_slope"] = ((v - v.mean()) / v.std(ddof=0)).fillna(0.0)
            if v.isna().any():
                slopes[f"{f}_missing"] = v.isna().astype(float)
        combined = combined.drop(columns=self.numbers_)

        # drop_first=True pins one level per feature to 0 so the design matrix is full
        # rank; with full dummies the columns of each feature sum to 1 and OLS has no
        # unique solution. The dropped level is added back and everything re-centred.
        dummies = pd.get_dummies(combined, drop_first=True, dtype=float)
        dummies = pd.concat([dummies, slopes], axis=1)
        X = sm.add_constant(dummies.iloc[:n].values - dummies.iloc[n:].values)

        if {"n_a", "n_b"} <= set(df.columns):
            Zc = np.unique(dummies.values, axis=0)
            Zc = np.c_[np.zeros(len(Zc)), Zc - Zc.mean(0)]                      # no prior on the intercept
            params, pvalues = fit_counts(X, df.n_a.values.astype(float), df.n_b.values.astype(float), Zc.T @ Zc), np.full(X.shape[1], np.nan)
            self.result_, self.r2_, self.resid_sd_ = None, np.nan, np.nan
        else:
            self.result_ = sm.OLS(Y, X).fit()
            params, pvalues = self.result_.params, self.result_.pvalues
            self.r2_ = self.result_.rsquared
            self.resid_sd_ = float(np.std(self.result_.resid))
        self.beta0_ = params[0]
        self.gamma_ = self.beta0_ + self.pmi_c
        self.n_obs_ = n

        names = dummies.columns.tolist()
        raw = dict(zip(names, params[1:]))
        self.pvalues_ = dict(zip(names, pvalues[1:]))

        self.slopes_ = {f: raw[f"{f}_slope"] for f in self.numbers_}
        self.missing_ = {f: raw[f"{f}_missing"] for f in self.numbers_ if f"{f}_missing" in raw}
        self.z_range_ = {f: float(slopes[f"{f}_slope"].max() - slopes[f"{f}_slope"].min()) for f in self.numbers_}
        self.weights_ = {}
        for feat in combined.columns:
            w = {lvl: raw.get(f"{feat}_{lvl}", 0.0) for lvl in combined[feat].unique()}
            mean = np.mean(list(w.values()))
            self.weights_[feat] = {lvl: v - mean for lvl, v in w.items()}

        if self.r2_warn is not None and self.r2_ < self.r2_warn:
            warnings.warn(f"low fit: R^2 = {self.r2_:.3f} < {self.r2_warn}")
        if self.verbose and self.pvalue_warn is not None:
            weak = {k: p for k, p in self.pvalues_.items() if p > self.pvalue_warn}
            if weak:
                warnings.warn("weak levels (vs reference): "
                              + ", ".join(f"{k} p={p:.3f}" for k, p in weak.items()))
        return self

    # `gamma_fit_` is the older name for the intercept, kept so existing notebooks keep
    # working. `beta0_` is preferred: it is the OLS intercept, and calling it a gamma is
    # exactly the confusion that hid the PMI bug for months.
    @property
    def gamma_fit_(self):
        return self.beta0_

    def utility(self, item):
        """u(x) for one laptop, e.g. {"brand": "Apple", "screen": "14-inch", "ram": "16GB"}.

        An unknown feature or level raises KeyError on purpose - it is nearly always a
        typo, and silently returning 0 would hide it.
        """
        return sum(self.z(f, item[f]) if f in self.slopes_ else self.weights_[f][item[f]] for f in self.features_)

    def z(self, feat, value):
        """The part of the utility that a numeric feature gives: slope x standardised value (a missing value: its
        own weight)."""
        kind, mean, sd = self.scale_[feat]
        if pd.isna(value) or (kind == "log" and float(value) <= 0):
            return self.missing_[feat]
        return self.slopes_[feat] * ((np.log(float(value)) if kind == "log" else float(value)) - mean) / sd

    def predict(self, item_a, item_b):
        """P(A beats B), position-free (gamma excluded).

        The ORDER is trustworthy; the calibration is not. The weight scale is a nuisance
        parameter here (docs/progress.md 2026-08-12), so do not quote this as a
        calibrated probability.
        """
        return 1.0 / (1.0 + np.exp(-(self.utility(item_a) - self.utility(item_b))))

    def range(self, feat):
        """Best level minus worst level, for one feature. A numeric feature: the slope x the span of its values
        (the best value minus the worst one that was seen; a missing value is not counted)."""
        if feat in self.slopes_:
            return abs(self.slopes_[feat]) * self.z_range_[feat]
        w = self.weights_[feat]
        return max(w.values()) - min(w.values())

    def total_spread(self):
        """S: the sum of the per-feature ranges.

        Equivalently u(best laptop) - u(worst laptop), exactly, when the item set is a
        full factorial - which is how to read it.
        """
        return sum(self.range(f) for f in self.features_)

    def normalised(self, feat, level):
        """w / S: this level's share of everything the model cares about.

        The scale-free quantity to compare ACROSS models; raw weights are not comparable
        because a louder model is not a model with different tastes.
        """
        return self.weights_[feat][level] / self.total_spread()
