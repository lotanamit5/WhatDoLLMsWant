"""report.pdf = report.md on A4 (Lotan, 12-27)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import text_to_path
import numpy as np

from reports.helpers.figures import MUTED


# The figures of every page; "l" = a landscape page, for the wide figures
PDF_PAGES = [("p", ["2_triads", "2_position", "2_sharpness"]), ("p", ["3_weights", "3_direct_sharpness"]), ("p", ["4_triads", "4_position", "4_sharpness"]),
             ("p", ["5_direct_sharpness", "4_learned_models"]), ("l", ["4_grum"]), ("p", ["6_fit_curve", "6_small_to_large"]), ("p", ["7_compliance", "8_consistency", "8_external"])]


def text_width(t, size, weight="normal"):
    """Inches. (A space at the end counts.)"""
    w = lambda x: text_to_path.get_text_width_height_descent(x, FontProperties(size=size, weight=weight), False)[0] / 72
    return w(t + "|") - w("|")


def write_pdf(rpt):
    """All in inches from the top left corner of the page. A figure is never larger than it was drawn; when the figures of a page do
    not fit, the tallest shrink first."""
    assert set(rpt.FIGS) <= {n for _, names in PDF_PAGES for n in names}, rpt.FIGS
    margin, sizes = 0.6, {"#": 14, "##": 11.5}
    title, page = f"{rpt.DOMAIN} × {rpt.MODEL}", 0
    top = {f: [] for f in rpt.FIGS}                  # the headings right before every figure, from report.md
    heads = []
    for line in rpt.M[1:]:
        if line.startswith("#"):
            heads.append(line.split(" ", 1))
        elif line.startswith("!["):
            top[line[2:line.index("]")]], heads = heads, []
    with PdfPages(f"{rpt.OUT}/report.pdf", metadata={"Title": title, "CreationDate": None}) as pdf:
        for side, names in PDF_PAGES:
            names = [n for n in names if n in rpt.FIGS]
            if not names:
                continue
            page += 1
            W, H = (11.69, 8.27) if side == "l" else (8.27, 11.69)
            fig = plt.figure(figsize=(W, H))
            put = lambda x, y, t, **k: fig.text(x / W, 1 - y / H, t, va="baseline", parse_math=False, **k)
            put(margin, H - 0.32, title, fontsize=7.5, color=MUTED)
            put(W - margin, H - 0.32, str(page), fontsize=7.5, color=MUTED, ha="right")
            y = margin
            if page == 1:
                put(margin, y + 0.2, title, fontsize=17, fontweight="bold")
                y += 0.45
                for line in rpt.DATASET:             # "- **Items:** ...", wrapped by hand: matplotlib does not mix weights in a line
                    label, text = line[2:].replace("**", "", 1).split("**", 1)
                    put(margin, y + 0.12, "•", fontsize=9)
                    put(margin + 0.15, y + 0.12, label, fontsize=9, fontweight="bold")
                    x, row = margin + 0.15 + text_width(label + " ", 9, "bold"), ""
                    for word in text.split() + [None]:
                        if word is None or x + text_width(row + word, 9) > W - margin:
                            put(x, y + 0.12, row, fontsize=9)
                            x, row, y = margin + 0.15, "", y + 0.175
                        row += f"{word} "
                    y += 0.03
            text_h = sum(sizes[h] / 72 * 2.2 for n in names for h, _ in top[n])
            img = {n: plt.imread(f"{rpt.OUT}/figs/{n}.png") for n in names}
            size = {n: np.array(a.shape[1::-1]) / 150 for n, a in img.items()}       # save() draws at 150 dpi
            size = {n: z * min(1, (W - 2 * margin) / z[0]) for n, z in size.items()}
            room, cap = H - margin - y - text_h - 0.12 * len(names), max(z[1] for z in size.values())
            while sum(min(z[1], cap) for z in size.values()) > room:
                cap *= 0.995
            for n in names:
                for h, t in top[n]:
                    put(margin, y + sizes[h] / 72 * 1.5, t, fontsize=sizes[h], fontweight="bold")
                    y += sizes[h] / 72 * 2.2
                w, h = size[n] * min(1, cap / size[n][1])
                ax = fig.add_axes([margin / W, 1 - (y + h) / H, w / W, h / H])
                ax.imshow(img[n], interpolation="none", aspect="auto")
                ax.axis("off")
                y += h + 0.12
            pdf.savefig(fig, facecolor="white")
            plt.close(fig)
