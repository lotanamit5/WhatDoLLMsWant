"""The short report on text sampling -> report.html and the PDF.  python build.py <folder> <pdf>"""
import sys, json, re; from weasyprint import HTML
F, PDF = sys.argv[1:3]; n = json.load(open(f"{F}/numbers.json")); t = n["table"]; o = n["one question"]; rr = next(r for r in n["run rule"] if r["at"] == .05)
A = lambda k: t[k]["acc"]; R = lambda k: t[k]["r2"]; svg = lambda k: f'<img src="{F}/{k}.svg" class="{k}">'
ROWS = [("logits|0", "הלוג'יטים המדויקים", "הרף: כל השאלות, בלי טקסט", "ref"), ("classic x1|1000", "תשובה אחת לכל שאלה", "1,000 שאלות, Bradley-Terry קלאסי", "best"), ("logit x1|1000", "תשובה אחת, דרך לוג'יט", "אותן שאלות, הופכים כל תשובה ללוג'יט", ""),
        ("classic x10|1000", "עשר תשובות לכל שאלה", "100 שאלות", ""), ("classic, stop per question|1000", "עצירה לכל שאלה", "שואלים עד שהמנצח ברור, כ-100 שאלות", ""), ("classic x100|1000", "מאה תשובות לכל שאלה", "10 שאלות", "")]
def bar(v, lo, hi, txt): return f'<div class="cell"><span class="val">{txt}</span><span class="track"><span class="fill" style="width:{max(0, 100 * (v - lo) / (hi - lo)):.1f}%"></span></span></div>'
table = "".join(f'<tr class="{c}"><td class="name"><b>{a}</b><br><small>{b}</small></td><td>{bar(A(k), 50, 100, f"{A(k):.1f}%")}</td><td>{bar(R(k), 0, 1, f"{R(k):.2f}" if R(k) > 0 else "שלילי")}</td></tr>' for k, a, b, c in ROWS)
html = f"""<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>איך לדגום העדפות ממודל שפה סגור</title><style>
@page {{ size: A4; margin: 13mm 16mm 11mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: "Noto Sans Hebrew", "Liberation Sans"; font-size: 11pt; line-height: 1.5; color: #191919; margin: 0; }}
h1 {{ font-size: 23pt; line-height: 1.2; margin: 0 0 1mm; }} .sub {{ color: #666; margin: 0 0 5mm; }}
h2 {{ font-size: 14.5pt; line-height: 1.25; margin: 7mm 0 1.4mm; }} h3 {{ font-size: 11.6pt; line-height: 1.3; margin: 0 0 .6mm; }} p {{ margin: 0 0 1.6mm; }} .note {{ color: #555; font-size: 9.8pt; line-height: 1.45; margin: 0; }}
.box {{ background: #eaf3fd; border-radius: 2.5mm; padding: 3.6mm 5mm 3mm; }} .box .big {{ font-size: 15.5pt; font-weight: bold; line-height: 1.35; margin: 0 0 1.2mm; }} .box p {{ margin: 0 0 .8mm; }}
table {{ border-collapse: collapse; width: 100%; }} td {{ vertical-align: top; padding: 0; }}
.steps td {{ width: 33.33%; padding: 0 0 0 5mm; }} .steps td:last-child {{ padding-left: 0; }} .steps .n {{ color: #257de0; font-weight: bold; }}
.res td {{ width: 25%; padding: 1.6mm 0 0 4mm; border-top: .3mm solid #ccc; font-size: 9.8pt; line-height: 1.4; color: #555; }} .res b {{ display: block; font-size: 14pt; color: #191919; line-height: 1.3; }}
.l {{ display: block; direction: ltr; text-align: right; }} .bars {{ margin-top: 1.5mm; }} .bars th {{ text-align: right; font-size: 10pt; padding: 0 0 1mm; border-bottom: .3mm solid #ccc; }} .bars th small {{ font-weight: normal; color: #666; font-size: 8.8pt; }}
.bars td {{ padding: 1.6mm 0; vertical-align: middle; border-bottom: .2mm solid #ececec; }} .bars .name {{ width: 40%; padding-right: 2mm; line-height: 1.25; }} .bars small {{ color: #666; font-size: 8.8pt; }}
.cell {{ display: flex; align-items: center; }} .val {{ width: 13mm; font-weight: bold; }} .track {{ width: 35mm; height: 4mm; display: block; background: #efefef; border-radius: 1mm; }} .fill {{ display: block; height: 4mm; background: #a6a6a6; border-radius: 1mm 0 0 1mm; }}
.ref .fill {{ background: #333; }} .best .fill {{ background: #257de0; }} .best td {{ background: #eaf3fd; }} .best .track {{ background: #d3e2f4; }} .best .val {{ color: #1c66bb; }}
.budget {{ width: 100%; display: block; }} .two td {{ width: 50%; }} .two td:first-child {{ padding-left: 4mm; }} .two td:last-child {{ padding-right: 4mm; }} .question, .run {{ width: 100%; display: block; }}
ul {{ margin: 0; padding: 0 4.5mm 0 0; }} li {{ margin: 0 0 .9mm; }} .foot {{ color: #777; font-size: 8.4pt; line-height: 1.4; margin: 2mm 0 0; border-top: .2mm solid #ddd; padding-top: 1.2mm; }}
</style></head><body>
<h1>איך לדגום העדפות ממודל שפה סגור?</h1><p class="sub">סיכום ניסוי, דצמבר 2026</p>
<div class="box"><p class="big">הכי משתלם לשאול הרבה שאלות שונות, כל אחת פעם אחת.</p>
<p>כך 3,000 תשובות טקסט נותנות דיוק של {A("classic x1|3000"):.1f}%, לעומת {A("logits|0"):.1f}% עם הלוג'יטים המדויקים.</p>
<p>חזרות על אותה שאלה פגעו בדיוק, ועצירה אוטומטית של הריצה לא חסכה תשובות.</p></div>
<h2>מה בדקנו</h2>
<p>מודל סגור נותן רק טקסט, בלי לוג'יטים. לכן שאלנו מודלים פתוחים <b>כאילו הם סגורים</b>, והשווינו ללוג'יטים האמיתיים שלהם. כשהמודל בחר, הטקסט והלוג'יטים הסכימו על המנצח ב-{n["same winner, text and logits"]:.0f}% מהשאלות.</p>
<table class="steps"><tr><td><span class="n">1. שואלים</span><br>איזו אפשרות עדיפה, 1 או 2? המודל עונה בטקסט.</td><td><span class="n">2. לומדים</span><br>מהתשובות על 80% מהזוגות לומדים מודל העדפות, <span style="white-space:nowrap">Bradley-Terry</span>.</td><td><span class="n">3. בודקים</span><br>על שאר הזוגות: האם חזינו את מה שהלוג'יטים אומרים?</td></tr></table>
<h2>על מה הסתמכנו</h2>
<table class="res"><tr><td><b>4 מודלים</b><span class="l">OLMo-2 32B</span><span class="l">Gemma-3 27B</span><span class="l">Qwen2.5 32B, 72B</span></td><td><b>6 דומיינים</b>שני סוגי לפטופים, מכוניות, כיסאות, שטיחים, ספרים</td><td><b>{n["questions"] / 1000:.0f} אלף שאלות</b>לכל אחת 1,000 תשובות אמיתיות וגם הלוג'יטים המדויקים</td><td><b>48 ריצות</b>כל מודל בכל דומיין, עם חוזה ובלי. המספרים בדוח הם הממוצע שלהן</td></tr></table>
<h2>אותו מספר תשובות (1,000), תוצאות שונות מאוד</h2>
<table class="bars"><tr><th></th><th>דיוק <small>בכמה זוגות חזינו מי מנצח</small></th><th>עוצמה, R² <small>האם חזינו גם בכמה</small></th></tr>{table}</table>
<p class="note" style="margin-top:1.5mm">גרף 1. פסי הדיוק מתחילים ב-50%, שזה ניחוש. עוצמה מושלמת היא 1. גם הלוג'יטים לא מגיעים למקסימום, כי מודל ההעדפות עצמו הוא קירוב.</p>
<div style="break-before: page"></div>
<h2 style="margin-top:0">תשובה אחת לשאלה מנצחת בכל תקציב</h2>
<p>תשובה חוזרת מלמדת רק על אותה שאלה. שאלה חדשה מלמדת על זוג חדש.</p>
{svg("budget")}
<p class="note">גרף 2. דיוק מול הלוג'יטים. עם 1,000 תשובות, תשובה אחת לשאלה ניצחה עשר תשובות ב-{n["one beats ten at 1000, runs"]} מתוך 48 הריצות.</p>
<table class="two" style="margin-top:4.5mm"><tr><td><h3>לשאלה בודדת: תלוי כמה היא צמודה</h3><p class="note">תשובות עד 95% ביטחון במנצח</p>{svg("question")}
<p class="note">גרף 3. בממוצע מספיקות {o["n"]:.0f} תשובות. מספר קבוע צריך כ-{o["fixed_same"]:.0f} כדי לטעות באותה מידה. בשאלות הכי צמודות עדיין טועים ב-{o["close_wrong"]:.0f}%.</p></td>
<td><h3>לריצה שלמה: עצירה אוטומטית לא חוסכת</h3><p class="note">דיוק מול הלוג'יטים</p>{svg("run")}
<p class="note">גרף 4. עוצרים כשהריצה מעריכה שמעט מנצחים שגויים. בסף של 5%: כ-{round(rr["answers"], -2):,.0f} תשובות ודיוק {rr["acc"]:.1f}%. מספר קבוע באותו מחיר: {rr["fixed_same"]:.1f}%.</p></td></tr></table>
<table class="two" style="margin-top:4mm"><tr><td><h2 style="margin-top:0">מה כדאי לעשות</h2><ul>
<li><b>ברירת מחדל:</b> בין 1,000 ל-3,000 שאלות אקראיות, תשובה אחת לכל אחת, ו-Bradley-Terry קלאסי.</li>
<li><b>כשחשוב זוג מסוים:</b> חוזרים על השאלה ועוצרים כשהמנצח ברור.</li>
<li><b>כשחשוב בכמה מעדיפים:</b> הטקסט חלש יותר. גם עם כל התשובות העוצמה היא {n["all answers, r2"]:.2f}, לעומת {R("logits|0"):.2f}.</li></ul></td>
<td><h2 style="margin-top:0">ממה להיזהר</h2><ul>
<li><b>מודל סגור אמיתי</b> עוד לא נבדק.</li>
<li><b>סירובים:</b> עם חוזה, {n["no choice, with a contract"]:.0f}% מהתשובות לא בחרו אף אפשרות. שם הפער מהלוג'יטים הוא {-n["gap at 1000"]["contract"]:.1f} נקודות, לעומת {-n["gap at 1000"]["none"]:.1f} בלי חוזה.</li>
<li><b>מודלים קטנים</b> לא נכללו. אצל OLMo 1B ו-Qwen 0.5B הטקסט לא התאים ללוג'יטים.</li></ul></td></tr></table>
<p class="foot">גרף 3 מבוסס על הריצות בלי חוזה, עד 200 תשובות לשאלה. נוסחה: כדי לדעת מי מנצח ב-95% ביטחון צריך בערך <span dir="ltr">2.7·p(1−p)/(p−½)²</span> תשובות, כאשר p הוא הסיכוי של האפשרות המועדפת. רעיון העצירה: Aggarwal et al. 2023, arXiv 2305.11860. הפערים עם חוזה ובלי חוזה נמדדו עם 1,000 תשובות, אחת לשאלה.</p>
</body></html>"""
assert not re.search("[\u200e\u200f\u061c\u202a-\u202e\u2066-\u2069]", html); open(f"{F}/report.html", "w").write(html)
d = HTML(string=html, base_url=F).render(); print(len(d.pages), "pages"); d.write_pdf(PDF)
