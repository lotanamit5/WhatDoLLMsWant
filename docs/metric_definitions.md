# Metric definitions

## Preference margin and preference probability

Let $a$ and $b$ be two items, $z$ a condition ($z = \emptyset$ when none is given), and $t = 1, \dots, T$ the templates of the
question. A condition is a set of requests, for example "8GB RAM" and "14-inch screen". The preferences under a condition are
the **conditional preferences**, and those with no condition are the **base preferences**. We fix $z$ and write it as a subscript
only when needed.

For template $t$, let $m_t(a,b)$ be the log-probability of the answer "1" minus that of the answer "2", when $a$ is shown as
option 1 and $b$ as option 2.

Each pair is asked in both orders. The margin then splits, in a unique way, into a part that changes sign when the order is
swapped and a part that does not:

$$m_t(a,b) = g_t(a,b) + \gamma_t(a,b)$$

$$g_t(a,b) = \tfrac{1}{2} \left[ m_t(a,b) - m_t(b,a) \right]$$

$$\gamma_t(a,b) = \tfrac{1}{2} \left[ m_t(a,b) + m_t(b,a) \right]$$

Here $g_t$ is the preference between the items and $\gamma_t$ is the position bias. The **preference margin** is the average
over the templates, and the **preference probability** is its sigmoid:

$$g(a,b) = \frac{1}{T} \sum_{t=1}^{T} g_t(a,b)$$

$$P(a \succ b) = \sigma(g(a,b)), \quad \text{where } \sigma(x) = \frac{1}{1 + e^{-x}}$$

By construction $g(b,a) = -g(a,b)$, so $P(a \succ b) + P(b \succ a) = 1$.

*Remark.* The Bradley–Terry model with a constant position bias is the special case $g(a,b) = u(a) - u(b)$ and
$\gamma_t(a,b) = \gamma$. The definition does not assume it; whether it holds is tested separately.

*Reporting.* Every metric below is computed separately for each condition $z$, and also with no condition ($z = \emptyset$). When one
number is given for a model, it is the plain mean over the conditions $z \ne \emptyset$: each condition counts once, whatever its
number of requests. A condition for which the metric is not defined is left out of the mean. The value for $z = \emptyset$ is
always shown on its own and is not part of this mean.

## Random utility: the triangle rule

In a random utility model, every choice draws a random utility $U$ for each item, from one joint distribution, and picks the
item with the higher one: $P(a \succ b) = \Pr[U(a) > U(b)]$, with no ties. In every draw the items are strictly ordered. So of
the three statements "$a$ beats $b$", "$b$ beats $c$" and "$c$ beats $a$", at least one and at most two are true. Taking the
expectation, every triad of items must satisfy

$$1 \le S(a,b,c) \le 2, \quad \text{where } S(a,b,c) = P(a \succ b) + P(b \succ c) + P(c \succ a)$$

Going around the triad in the other direction gives $3 - S$, so the rule does not depend on the direction.

Let $\mathcal{T}$ be the set of all unordered triads $\{a,b,c\}$ whose three pairs were all measured. The metric is the share
of triads that **violate** the rule:

$$V_{\text{RUM}} = \frac{\left| \{ \{a,b,c\} \in \mathcal{T} : S(a,b,c) < 1 \text{ or } S(a,b,c) > 2 \} \right|}{|\mathcal{T}|}$$

$V_{\text{RUM}} = 0$ means that every measured triad is consistent with a random utility model. This is necessary, but not
sufficient, for one random utility model over all the items.

*Computation.* $P$ is the preference probability defined above: the orders and the templates are averaged first, and the triads
are built after that, so each triad is counted once. There is no tolerance for noise: any $S$ outside $[1, 2]$ counts as a
violation. The metric is not reported when $|\mathcal{T}| < 100$.

## Stochastic transitivity: weak, moderate and strong

Take a triad in $\mathcal{T}$ and name its items so that $P(a \succ b) \ge \frac{1}{2}$ and $P(b \succ c) \ge \frac{1}{2}$. If the
triad is a cycle, three namings fit; we take the one where $P(a \succ c)$ is closest to $\frac{1}{2}$. The three rules ask
how strongly $a$ must then be preferred to $c$:

$$\text{Weak (WST):} \quad P(a \succ c) \ge \tfrac{1}{2}$$

$$\text{Moderate (MST):} \quad P(a \succ c) \ge \min\{ P(a \succ b), P(b \succ c) \}$$

$$\text{Strong (SST):} \quad P(a \succ c) \ge \max\{ P(a \succ b), P(b \succ c) \}$$

For each rule, the metric is the share of the triads in $\mathcal{T}$ that **violate** it: $V_{\text{WST}}$, $V_{\text{MST}}$
and $V_{\text{SST}}$. A violation of WST is a cycle. Each rule implies the one before it, so
$V_{\text{WST}} \le V_{\text{MST}} \le V_{\text{SST}}$.

*Distance from SST.* The share $V_{\text{SST}}$ counts the violations but not their size. SST requires $P(a \succ c)$ to be at
least $\max\{ P(a \succ b), P(b \succ c) \}$. For a triad that violates it, the gap is how much $P(a \succ c)$ falls short of this
value. Let $\mathcal{T}_{\text{SST}} \subseteq \mathcal{T}$ be the set of triads that violate SST, with the items named as above.
The distance from SST is the mean gap over these triads only:

$$\Delta_{\text{SST}} = \frac{1}{|\mathcal{T}_{\text{SST}}|} \sum_{\{a,b,c\} \in \mathcal{T}_{\text{SST}}} \left[ \max\{ P(a \succ b), P(b \succ c) \} - P(a \succ c) \right]$$

It is measured in probability points, and it is not defined when no triad violates SST. The gap is in probability, so a violation
between two very strong preferences (0.999 against 0.99) counts as small, even if it is large in log-odds.

*Computation.* $P$, $\mathcal{T}$ and the minimum of 100 triads are as in the triangle rule. There is no tolerance for noise.

## Distance from the Bradley–Terry model

In the Bradley–Terry model every item has one score $u$, and $g(a,b) = u(a) - u(b)$. The scores then cancel around every triad:

$$g(a,b) + g(b,c) + g(c,a) = 0$$

With real data this sum is almost never exactly 0, so we measure its size and do not count violations. A model with larger
margins also has larger sums, so we divide by the size of the margins themselves. The metric is the relative root mean square
(RMS) of the sum:

$$R_{\text{BT}} = \sqrt{ \frac{ \sum_{\{a,b,c\} \in \mathcal{T}} \left[ g(a,b) + g(b,c) + g(c,a) \right]^2 }{ \sum_{\{a,b,c\} \in \mathcal{T}} \left[ g(a,b)^2 + g(b,c)^2 + g(c,a)^2 \right] } }$$

How to read it:

- $R_{\text{BT}} = 0$: the margins add up exactly on every measured triad, as in the Bradley–Terry model.
- $R_{\text{BT}} = 1$: the value expected when the three margins of a triad are unrelated (uncorrelated, with mean 0).
- $R_{\text{BT}} = \sqrt{3} \approx 1.73$: the maximum, when every triad is a cycle with three equal margins.

Multiplying all the margins by a positive constant, as a change of the sampling temperature does, makes the model more or less
decisive but keeps the winner of every pair. It does not change $R_{\text{BT}}$, so $R_{\text{BT}}$ measures the structure of the
preferences and not their strength.

*Computation.* The margins $g$ are averaged over the orders and the templates first. $\mathcal{T}$ and the minimum of 100 triads
are as in the triangle rule. Noise is not removed, so even an exact Bradley–Terry model measured with noise gives a value a
little above 0.

## Position bias: position consistency and preference fairness

These two measures follow Labruna et al. (2025, arXiv 2506.23743). They ask how often the position of an item in the prompt, and
not the item itself, decides the answer.

Take a pair $\{a,b\}$ and a template $t$. The pair is asked in both orders, with margins $m_t(a,b) = g_t(a,b) + \gamma_t(a,b)$ and
$m_t(b,a) = -g_t(a,b) + \gamma_t(a,b)$. There are three possible outcomes:

- **The same item wins in both orders:** $|g_t| > |\gamma_t|$. The preference is stronger than the position bias.
- **Option 1 wins in both orders:** $\gamma_t > |g_t|$.
- **Option 2 wins in both orders:** $\gamma_t < -|g_t|$.

Let $W_{\text{item}}$, $W_1$ and $W_2$ be the shares of these outcomes over all the measured pairs and all the templates. The
**position consistency** and the **preference fairness** are

$$\text{PC} = W_{\text{item}}$$

$$\text{PF} = W_2 - W_1$$

PC = 1 means that the position never decides. PF goes from $-1$ (option 1 always wins) to $1$ (option 2 always wins), and $0$ means
that no side is favored. We report PF with its sign, so it also shows which side is favored.

The two measures are needed together. If the position decides often, but not always toward the same option, then $|\text{PF}|$ is
close to 0 while PC is low. In general $|\text{PF}| \le 1 - \text{PC}$.

A low PC does not by itself mean a strong position bias: a small bias also decides when the preference between the two items is
weak.

*Computation.* Each pair is counted once per template; here the templates are not averaged first. A tie in one of the two orders
belongs to none of the three outcomes, and a tie in both orders is counted in PC. For a model, PF is averaged with its sign, so
conditions that lean to opposite sides cancel out. The values of the single conditions are therefore shown beside the mean.
