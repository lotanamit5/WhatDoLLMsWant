"""The three plots of the short report (the first figure is a table with bars, in build.py). Reads the pickles of calc.py.  python figs.py <folder>"""
import sys, json, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt           # matplotlib 3.11 or later: it writes Hebrew in the right order by itself
F = sys.argv[1]
BLUE, GREY, INK, SOFT, GRID = "#257de0", "#9a9a9a", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": ["Noto Sans Hebrew", "Liberation Sans"], "font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.edgecolor": "#bbbbbb",
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.labelcolor": SOFT, "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": .7, "axes.axisbelow": True, "ytick.major.size": 0, "xtick.major.size": 0, "xtick.minor.size": 0, "svg.fonttype": "path"})
KEY = ["set", "model", "contract"]; m = pd.read_pickle(f"{F}/methods.pkl"); s = pd.read_pickle(f"{F}/stop.pkl").sort_values(KEY + ["rep", "M"]); q = pd.read_pickle(f"{F}/quest.pkl")
r = m.groupby(KEY + ["how", "M"])[["acc", "r2", "k"]].mean().reset_index(); assert r.groupby(["how", "M"]).size().loc[["classic x1", "classic x10"]].eq(48).all()
T = r.groupby(["how", "M"])[["acc", "r2", "k"]].mean(); LOG = 100 * T.loc[("logits", 0), "acc"]; num = {"logits": LOG}
def logx(ax, ticks): ax.set_xscale("log"); ax.set_xticks(ticks, [f"{t:,}" for t in ticks]); ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
def save(fig, name): fig.savefig(f"{F}/{name}.svg"); fig.savefig(f"{F}/{name}.png", dpi=200); plt.close(fig)

# 2: accuracy by budget
fig, ax = plt.subplots(figsize=(7.0, 2.9), layout="constrained"); g = [300, 1000, 3000, 10000]
ax.axhline(LOG, color=INK, lw=1.2, ls=(0, (4, 3))); ax.text(92, LOG + .3, f"הלוג'יטים המדויקים: {LOG:.1f}%", ha="left", va="bottom", color=INK, fontsize=9.5)
for how, lab, c in (("classic, stop per question", "עצירה לכל שאלה", GREY), ("classic x10", "10 תשובות לכל שאלה", GREY), ("classic x1", "תשובה אחת לכל שאלה", BLUE)):
    y = 100 * T.loc[how].acc.loc[g].values; best = c == BLUE; num[how] = dict(zip(map(str, g), y.round(2)))
    ax.plot(g, y, "-o", color=c, lw=2.8 if best else 1.8, ms=7 if best else 5, mec="white", mew=1, zorder=4 if best else 3, clip_on=False)
    ax.text(270, y[0], lab, ha="right", va="center", color=INK if best else SOFT, fontweight="bold" if best else "normal", fontsize=10)
    if best:
        for a, b in zip(g[:3], y): ax.text(a * (.95 if a == 3000 else 1), b - (.45 if a == 3000 else .7), f"{b:.1f}%", ha="right" if a == 3000 else "center", va="top", color=BLUE, fontweight="bold", fontsize=9.5)
        ax.text(10900, y[-1] - .1, f"{y[-1]:.1f}%", ha="left", va="center", color=BLUE, fontweight="bold", fontsize=9.5)
logx(ax, g); ax.set_xlim(88, 13800); ax.set_ylim(70, 90.6); ax.set_yticks([70, 75, 80, 85, 90], ["70%", "75%", "80%", "85%", "90%"]); ax.set_xlabel("סך כל התשובות שקיבלנו מהמודל (לכל ריצה)"); save(fig, "budget")

# 3: one question - answers until 95% sure, by how decided the model is (no contract)
z = q[(q.contract == "none") & (q.sure > .5)];          # an exact tie of the logits has no winner
e = [.5, .6, .7, .8, .9, .95, .99, 1]; st = z[(z.rule == "stop") & (z.x == .95)]; v = st.groupby(pd.cut(st.sure, e)).n.mean().values; fx = z[z.rule == "fixed"].groupby("x").wrong.mean()
num["one question"] = dict(n=st.n.mean(), wrong=100 * st.wrong.mean(), bins=v.round(1).tolist(), close_wrong=100 * st[st.sure <= .6].wrong.mean(), fixed_same=float(np.interp(-st.wrong.mean(), -fx.values, fx.index)))
fig, ax = plt.subplots(figsize=(3.42, 2.75), layout="constrained"); ax.bar(range(7), v, color=BLUE, width=.72)
for k, h in enumerate(v): ax.text(k, h + 1.5, f"{h:.0f}", ha="center", color=INK, fontweight="bold", fontsize=9.5)
ax.set_xticks(range(7), ["50–60", "60–70", "70–80", "80–90", "90–95", "95–99", "99+"], fontsize=7.6); ax.set_yticks([]); ax.grid(False); ax.set_ylim(0, 84); ax.set_xlabel("הסיכוי (%) שהמודל יבחר באפשרות המועדפת עליו", fontsize=8.5)
ax.text(.62, 73, "שאלה צמודה", color=SOFT, fontsize=8.5, va="center"); ax.text(6.4, 14, "שאלה ברורה", color=SOFT, fontsize=8.5, ha="right"); save(fig, "question")

# 4: stop the run by its own estimate, against a fixed number of answers
idx = KEY + ["rep"]; end = s.groupby(idx).tail(1).set_index(idx); fixed, rule = [], []
for M in sorted(s.M.unique()):
    if M in (2826, 8000, 9050, 9510, 9630, 11306): continue
    a = s[s.M <= M].groupby(idx).tail(1); fixed.append((a.M.mean(), 100 * a.acc.mean()))
for t in (.1, .07, .05, .03, .02):
    h = s[s.hat <= t].groupby(idx).head(1).set_index(idx).reindex(end.index); rule.append((t, h.M.fillna(end.M).mean(), 100 * h.acc.fillna(end.acc).mean()))
fixed, rule = np.array(fixed), np.array(rule); num["run rule"] = [dict(at=t, answers=a, acc=b, fixed_same=float(np.interp(np.log(a), np.log(fixed[:, 0]), fixed[:, 1]))) for t, a, b in rule]
fig, ax = plt.subplots(figsize=(3.42, 2.75), layout="constrained"); k = (fixed[:, 0] > 400) & (fixed[:, 0] < 6300)
ax.axhline(LOG, color=INK, lw=1.2, ls=(0, (4, 3))); ax.text(430, LOG + .12, "הלוג'יטים המדויקים", color=INK, fontsize=8.5, va="bottom")
ax.plot(*fixed[k].T, color=BLUE, lw=2.6); ax.plot(rule[:, 1], rule[:, 2], "-o", color=GREY, lw=1.8, ms=5.5, mec="white", mew=1)
ax.text(760, 86.75, "מספר קבוע", color=BLUE, fontweight="bold", fontsize=9, ha="right"); ax.text(1500, 85.0, "עצירה אוטומטית", color=SOFT, fontsize=9)
logx(ax, [500, 1000, 2000, 5000]); ax.set_xlim(410, 6000); ax.set_ylim(83, 89.3); ax.set_yticks([84, 86, 88], ["84%", "86%", "88%"]); ax.set_xlabel("תשובות לריצה, בממוצע", fontsize=8.5); save(fig, "run")
cal = pd.read_pickle(f"{F}/cal.pkl"); num["same winner, text and logits"] = 100 * cal[cal.n >= 50].same.mean(); num["questions"] = len(cal); num["no choice, with a contract"] = 100 * (cal.other / (cal.n + cal.other))[cal.contract != "none"].mean()
d = 100 * (r[(r.how == "classic x1") & (r.M == 1000)].set_index(KEY).acc - r[r.how == "logits"].set_index(KEY).acc); c = d.index.get_level_values("contract") != "none"; num["gap at 1000"] = dict(none=d[~c].mean(), contract=d[c].mean())
w = {h: r[(r.how == h) & (r.M == 1000)].set_index(KEY).acc for h in ("classic x1", "classic x10")}; num["one beats ten at 1000, runs"] = int((w["classic x1"] > w["classic x10"]).sum()); num["all answers, r2"] = r[r.how == "all, classic"].r2.mean()
num["table"] = {f"{h}|{M}": dict(acc=100 * T.loc[(h, M), "acc"], r2=T.loc[(h, M), "r2"], k=T.loc[(h, M), "k"]) for h, M in [("logits", 0)] + [(h, M) for h in ("classic x1", "logit x1", "classic x10", "classic, stop per question", "classic x100") for M in (1000, 3000, 10000)]}
json.dump(num, open(f"{F}/numbers.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(num, indent=1, ensure_ascii=False))
