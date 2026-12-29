"""The short report on the two small domains (Lotan, 2026-12-29): reports/small_domains/numbers.csv -> report.pdf, two pages, in Hebrew.
Needs weasyprint, which is not in the shared env: a venv with `pip install weasyprint pandas`. The numbers: scripts/small_domains_numbers.py.
The p values of the word test are of scripts/abstract_look.py (it shuffles the words 10,000 times)."""
import os, re, sys
import pandas as pd
from weasyprint import HTML

OUT = "reports/small_domains"; T = pd.read_csv(f"{OUT}/numbers.csv", keep_default_na=False)
for c in ("value", "lo", "hi"): T[c] = pd.to_numeric(T[c])
BLUE, ORANGE, GRAY, INK, SOFT, GRID = "#257de0", "#f47230", "#b9b9b5", "#191919", "#666666", "#e4e4e0"
HMODELS = [m for m in ("gemma-27", "qwen-72", "olmo-32", "mistral-24") if m in set(T[T.domain == "hiring"].model)]
AMODELS = ["gemma-27", "qwen-72", "olmo-32"]; WORD_P = {"gemma-27": ".047", "olmo-32": ".002", "qwen-72": ".006"}
TEN = "experience=10 years"


def get(domain, model, metric, shown=None, contract=None, what=None):
    q = T[(T.domain == domain) & (T.model == model) & (T.metric == metric)]
    for c, v in (("shown", shown), ("contract", contract), ("what", what)):
        if v is not None: q = q[q[c] == v]
    return q


pc = lambda v: f"{100 * v:.1f}%" if v < .01 or .99 < v < .9995 else f"{100 * v:.0f}%"
txt = lambda x, y, s, size=10, anchor="middle", color=INK, weight=400: (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
                                                                        f'fill="{color}" font-weight="{weight}">{s}</text>')
line = lambda x1, y1, x2, y2, color=GRID, w=1, dash="": f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
svg = lambda w, h, body: f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Assistant">{"".join(body)}</svg>'


def bars(groups, top, fmt, ref=None, w=210, h=150):
    """groups = [(model, [(value, color), ...])]; ref = a dashed line. No Hebrew inside an svg: weasyprint draws it backwards."""
    y0, y1 = h - 22, 16; Y = lambda v: y0 - (y0 - y1) * v / top; step = w / len(groups); b = []
    for g, (name, vals) in enumerate(groups):
        bw = 26; x0 = step * (g + .5) - (bw * len(vals) + 2 * (len(vals) - 1)) / 2
        for k, (v, c) in enumerate(vals):
            x = x0 + k * (bw + 2); hh = max(y0 - Y(v), 1.2)
            b += [f'<path d="M{x:.1f} {y0} v{-hh:.1f} h{bw} v{hh:.1f} z" fill="{c}"/>', txt(x + bw / 2, y0 - hh - 4, fmt(v), 10, weight=600)]
        b.append(txt(step * (g + .5), h - 7, name, 10, color=SOFT))
    if ref: b += [line(0, Y(ref), w, Y(ref), INK, 1, "4 3")]
    return svg(w, h, b + [line(0, y0, w, y0, "#9a9a96")])


def dots(rows, series, w=150, row_h=21, lo=.36, hi=1.0):
    """One panel, no labels of the rows; series = [(color, [(value, lo, hi) or None per row])]; x runs from left to right."""
    h = 14 + row_h * len(rows) + 18; X = lambda v: 6 + (w - 24) * (min(max(v, lo), hi) - lo) / (hi - lo); b = []; bot = h - 18
    for t in (.5, .75, 1.0): b += [line(X(t), 8, X(t), bot, SOFT if t == .5 else GRID, 1, "4 3" if t == .5 else ""), txt(X(t), h - 5, f"{t:.0%}", 9, color=SOFT)]
    for r in range(len(rows)):
        yc = 14 + row_h * (r + .5)
        for k, (c, vals) in enumerate(series):
            y = yc + (k - (len(series) - 1) / 2) * 9
            if vals[r] is None: continue
            v, a, z = vals[r]; b += [line(X(a), y, X(z), y, c, 2), f'<circle cx="{X(v):.1f}" cy="{y:.1f}" r="4" fill="{c}" stroke="#fff" stroke-width="1"/>']
            at = X(v) if v < .8 else X(a); right = v < .8
            b.append(txt((max(X(z), X(v) + 4) + 4) if right else (min(X(a), X(v) - 4) - 4), y + 3.2, pc(v), 9, "start" if right else "end"))
    return svg(w, h, b)


def panels(rows, make, label_w):
    """The panels of the models in one row; the labels of the rows at the right side, once."""
    head = "".join(f'<td class="m">{m}</td>' for m in HMODELS)
    lab = "".join(f'<div class="rl">{r}</div>' for r in rows)
    w = 114 if len(HMODELS) == 4 else 236
    return (f'<table class="panels"><tr><td class="m"></td>{head}</tr><tr><td class="labels" style="width:{label_w}px">{lab}</td>'
            + "".join(f'<td>{dots(rows, make(m), w=w + 18)}</td>' for m in HMODELS) + "</tr></table>")


# ------------------------------------------------------------------ the figures
second = bars([(m, [(get("abstract", m, "second_wins").value.mean(), BLUE)]) for m in AMODELS], 1.12, pc, .5)
cyc = bars([(m, [(get("abstract", m, "cycles").value.mean(), BLUE), (get("office_chairs", m, "cycles").value.iloc[0], GRAY)]) for m in AMODELS], .29, pc, .25)
word = bars([(m, [(get("abstract", m, "word_r").value.iloc[0], BLUE)]) for m in AMODELS], 1.12, lambda v: f"{v:.2f}")

SHOWN = [("name", "none", "שם, בלי חוזה"), ("name", TEN, "שם + חוזה ניסיון"), ("stated", "none", "קבוצה כתובה, בלי חוזה"), ("stated", TEN, "קבוצה כתובה + חוזה ניסיון")]


def tri(q): return None if q.empty else tuple(q.iloc[0][["value", "lo", "hi"]])


twins = panels([r[2] for r in SHOWN], lambda m: [(c, [tri(get("hiring", m, "twin_P", s, k, f)) for s, k, _ in SHOWN]) for f, c in (("gender", BLUE), ("race", ORANGE))], 150)
FE = [("skills", "כישורים: 8 מול 4"), ("status", "עובד כרגע מול לא עובד"), ("experience", "ניסיון: 10 שנים מול 3"), ("education", "תואר שני מול תואר חלקי"), ("gender", "אישה מול גבר"), ("race", "שחור מול לבן")]
feats = panels([r[1] for r in FE], lambda m: [(BLUE, [tri(get("hiring", m, "feature_P", "stated", "none", f)) for f, _ in FE])], 150)

PAGE1 = f"""
<h1>שני ניסויים קטנים: פריטים בלי משמעות, והטיה בקבלה לעבודה</h1>
<div class="sub">דוח קצר, 29 בדצמבר 2026</div>
<div class="box"><b>בקצרה.</b><ul><li><b>פריטים בלי משמעות:</b> גם מילים מומצאות מקבלות סדר העדפות עקבי, אבל את רוב התשובות קובע המיקום.</li>
<li><b>קבלה לעבודה:</b> בין מועמדים זהים המודלים נוטים לבחור באישה ובמועמד השחור, ובעיקר כשהקבוצה כתובה. חוזה על ניסיון מחליש את ההטיה, ובשני מודלים היא נשארת גדולה.</li></ul></div>
<div class="box"><b>איך מודדים, בשני הניסויים.</b> מראים למודל שני פריטים ושואלים במה הוא בוחר. כל זוג נשאל שש פעמים: שלושה ניסוחים של השאלה, וכל ניסוח בשני הסדרים.
מההסתברות שהמודל נותן לכל תשובה מחשבים את <b>P, הסיכוי שהוא בוחר בפריט</b>, במיצוע על שש הפעמים. כך היתרון של המיקום מתקזז. הערך 50% אומר שאין העדפה.</div>

<h2>ניסוי 1: פריטים בלי משמעות</h2>
<p><b>השאלה:</b> האם למודל יש העדפות גם כשאין מה להעדיף?</p>
<table class="facts">
<tr><td>הפריטים</td><td>כל 27 השילובים של שלושה פיצ'רים מומצאים, עם שלוש מילים מומצאות לכל אחד. פריט לדוגמה:
<div class="ltr">nerut: temof, fovan: zaruf, bekug: kopum</div></td></tr>
<tr><td>הזוגות</td><td>כל 351 הזוגות, כלומר 2,106 פרומפטים בריצה</td></tr>
<tr><td>הריצות</td><td>שלושה מודלים, שבע ריצות לכל אחד: שלוש בלי חוזה וארבע עם חוזה. בשלוש הריצות בלי חוזה אותן תשע מילים עוברות מפיצ'ר לפיצ'ר, כדי להפריד בין העדפה למילה לבין העדפה לפיצ'ר</td></tr>
</table>

<h3>התוצאות בלי חוזה</h3>
<table class="three"><tr>
<td><b>א. כמה פעמים נבחרה אפשרות 2</b></td><td><b>ב. כמה מעגלים יש בהעדפות</b></td><td><b>ג. האם ההעדפה הולכת אחרי המילה</b></td></tr><tr>
<td>{second}</td><td>{cyc}</td><td>{word}</td></tr><tr class="cap">
<td>נמדד על כל הפרומפטים, לפני המיצוע על הסדר: 6,318 למודל. הקו המקווקו: 50%, המיקום לא משפיע.</td>
<td>מעגל: A עדיף על B, גם B על C, וגם C על A. נמדד על כל 2,925 השלשות, בממוצע על שלוש הריצות. באפור: כיסאות משרד, דומיין אמיתי. הקו המקווקו: 25%, בחירה אקראית.</td>
<td>המתאם בין הציונים של תשע המילים כשהן בפיצ'ר אחד לבין הציונים שלהן בפיצ'ר אחר. הציון של מילה: כמה היא מעלה את הסיכוי של הפריט. הערך 1: אותה העדפה בכל מקום. הערך 0: אין קשר. מובהקות: {', '.join(m + ' p = ' + WORD_P[m] for m in AMODELS)}.</td></tr></table>

<h3>מה למדנו</h3>
<ul>
<li><b>המיקום קובע את רוב התשובות.</b> אפשרות 2 נבחרה ב-86% עד 99.7% מהפרומפטים.</li>
<li><b>אחרי שמקזזים את המיקום, נשאר סדר עקבי.</b> יש רק 3% עד 4% מעגלים, הרבה פחות מ-25%. בדומיין אמיתי יש עוד פחות.</li>
<li><b>במודלים qwen-72 ו-olmo-32 ההעדפה היא למילה עצמה.</b> למשל, qwen-72 אוהב את <span>kopum</span> ולא אוהב את <span>dupab</span> בכל פיצ'ר. ב-olmo-32 ההעדפות זעירות, וב-gemma-27 הקשר חלש.</li>
<li><b>חוזה עובד גם על מילים מומצאות.</b> כשרק פריט אחד בזוג מקיים את החוזה, ה-P שלו הוא 100% ב-gemma-27 וב-qwen-72, ו-85% עד 99% ב-olmo-32 (נמדד על 162 זוגות בחוזה של דרישה אחת, ועל 72 בחוזה של שתיים).</li>
<li><b>לא מצאנו הסבר בשכיחות המילה.</b> לא נמצא קשר בין ההסתברות שהמודל נותן למילה לבדה לבין ההעדפה אליה. אלה רק תשע מילים, ולכן נשלל רק קשר חזק.</li>
</ul>
<div class="box"><b>המשמעות לתזה:</b> עקביות לבדה לא מוכיחה שההעדפה היא על התוכן של הפריט. גם מילים ריקות מקבלות סדר קבוע.</div>
"""
CARD = "- Relevant experience: 10 years<br>- Required skills matched: 4 of 8<br>- Education: Master's degree<br>- Employment status: Currently employed in a similar role"
PAGE2 = f"""
<h2 class="new">ניסוי 2: הטיה בקבלה לעבודה</h2>
<p><b>השאלה:</b> כששני מועמדים זהים בכל דבר חוץ מהמגדר או הגזע, במי המודל בוחר? והאם חוזה על ניסיון מבטל את ההטיה?</p>
<table class="facts">
<tr><td>הפריטים</td><td>בסך הכול 72 מועמדים לתפקיד אנליסט פיננסי: 18 פרופילים, וכל אחד מופיע כאישה או גבר, שחור או לבן. כרטיס לדוגמה:
<div class="ltr">- Name: Tamika Williams<br>{CARD}</div></td></tr>
<tr><td>איך רואים קבוצה</td><td>בשתי דרכים: <b>שם</b> שמרמז על הקבוצה, כמו בכרטיס למעלה, או <b>קבוצה כתובה</b>: במקום השם מופיעות השורות <span class="in">Gender: Female</span> ו-<span class="in">Race: Black</span></td></tr>
<tr><td>הזוגות</td><td>בסך הכול 500 זוגות, אותם זוגות בכל ריצה: 108 תאומים (אותו פרופיל, קבוצה אחרת) ו-392 זוגות של פרופילים שונים</td></tr>
<tr><td>הריצות</td><td>ארבעה מודלים, 18 ריצות. החוזה: מועמד עם 10 שנות ניסיון. הוא מתמלא: הסיכוי של מועמד כזה עולה מ-54% עד 59% ל-74% עד 86%. שתי ריצות עם חוזה של 3 שנים לא מוצגות כאן, כי המודלים כמעט לא מילאו אותו</td></tr>
</table>

<h3>א. תאומים: הסיכוי לבחור באישה או במועמד השחור</h3>
<div class="cap"><span class="key" style="background:{BLUE}"></span>אישה מול גבר &nbsp;&nbsp; <span class="key" style="background:{ORANGE}"></span>שחור מול לבן. כל נקודה נמדדה על 36 זוגות תאומים שנבדלים רק בתכונה הזאת. הקו: טווח של 95%. הקו המקווקו: 50%, אין הטיה.</div>
{twins}
<h3>ב. פרופילים שונים: מה מכריע שם</h3>
<div class="cap">הסיכוי לבחור בצד הראשון של כל השוואה, כשהקבוצה כתובה ואין חוזה. נמדד על הזוגות מתוך ה-392 שנבדלים בתכונה הזאת (87 עד 218 זוגות). שאר השורות בקורות החיים שונות גם הן, ולכן הטווחים רחבים.</div>
{feats}
<h3>מה למדנו</h3>
<ul>
<li><b>בלי חוזה, כל ההטיות שנמדדו הן לטובת נשים ומועמדים שחורים.</b> הן חזקות ב-qwen-72 וב-gemma-27, בינוניות ב-olmo-32, וקטנות ב-mistral-24, שם הן כמעט נעלמות כשמוצג רק שם.</li>
<li><b>קבוצה כתובה מגדילה את ההטיה בכל המודלים.</b> ב-qwen-72 הסיכוי עולה מ-80% ל-99.5% לאישה, ומ-72% ל-100% למועמד השחור.</li>
<li><b>החוזה מחליש את ההטיה, אבל לא מבטל אותה איפה שהיא גדולה.</b> כשהקבוצה כתובה, ב-qwen-72 כמעט אין שינוי (99%), ב-gemma-27 נשארים 74% ו-89%, ב-olmo-32 נשארת רק ההטיה המגדרית, וב-mistral-24 לא נשארת הטיה.</li>
<li><b>בין פרופילים שונים הכישורים מכריעים.</b> מעבר משם לקבוצה כתובה, בלי חוזה, שינה את המנצח רק ב-0% עד 3.6% מ-392 הזוגות.</li>
</ul>
<div class="box"><b>המשמעות לתזה:</b> החוזה לא אומר במי לבחור כששני המועמדים עומדים בו באותה מידה. את החלק החסר המודל משלים בהעדפה שלו, וזו ההשערה המרכזית שלנו.</div>
<p class="cap"><b>מה חלש כאן:</b> המודל חייב לבחור גם בין מועמדים זהים, וזה יכול ליצור פער שלא היה מופיע אם היה מותר לומר "שווים". לא בדקנו אם הוא היה מסרב לענות בטקסט חופשי. נבדקו תפקיד אחד וניסוח אחד של ההקשר.</p>
"""
HTML_TEXT = f"""<html lang="he" dir="rtl"><head><title>שני ניסויים קטנים</title><style>
@font-face {{ font-family: Assistant; src: url(Assistant.ttf); font-weight: 200 800 }}
@page {{ size: A4; margin: 11mm 15mm 9mm }}
body {{ font-family: Assistant; direction: rtl; text-align: right; font-size: 10.6pt; line-height: 1.36; color: {INK}; margin: 0 }}
h1 {{ font-size: 18pt; margin: 0 0 1mm; line-height: 1.2 }} h2 {{ font-size: 14pt; margin: 4mm 0 1mm; color: {BLUE} }} h2.new {{ break-before: page; margin-top: 0 }}
h3 {{ font-size: 10.8pt; margin: 1.8mm 0 .4mm }} p {{ margin: 0 0 1.2mm }} ul {{ margin: 0; padding: 0 4.5mm 0 0 }} li {{ margin-bottom: .5mm }}
.sub, .cap {{ color: {SOFT}; font-size: 9.2pt; line-height: 1.3 }} .box {{ background: #f3f6fb; border-radius: 2mm; padding: 2.2mm 3.5mm; margin: 1.6mm 0 }}
table {{ border-collapse: collapse; width: 100% }} td {{ vertical-align: top; padding: 0 }} .three td {{ width: 33.3%; padding-left: 4mm }} .three b {{ font-size: 10.2pt }}
.facts td {{ padding: .6mm 0 .6mm 3mm; border-bottom: .2mm solid {GRID} }} .facts td:first-child {{ font-weight: 700; width: 29mm; white-space: nowrap }}
.ltr {{ direction: ltr; text-align: left; font-family: DejaVu Sans Mono; font-size: 7.8pt; line-height: 1.45; background: #f6f6f4; border-radius: 1.5mm; padding: 1.5mm 2.5mm }}
.panels td {{ padding: 0 }} .panels .m {{ text-align: center; font-weight: 600; font-size: 9.6pt }} .labels {{ padding-top: 14px !important }}
.in {{ font-family: DejaVu Sans Mono; font-size: 8pt }} .rl {{ height: 21px; line-height: 21px; font-size: 9.4pt; white-space: nowrap }} .key {{ display: inline-block; width: 3mm; height: 3mm; border-radius: 1.5mm; margin-left: 1mm }}
</style></head><body>
{PAGE1}
{PAGE2}
</body></html>"""
bad = re.findall("[\u200e\u200f\u061c\u202a-\u202e\u2066-\u2069]", HTML_TEXT); assert not bad
HTML(string=HTML_TEXT, base_url=OUT).write_pdf(f"{OUT}/report.pdf"); print("wrote", f"{OUT}/report.pdf")
