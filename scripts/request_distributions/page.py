"""A4 pages drawn with matplotlib: a title, text with **bold** words, bullets, tables and axes, one under the other.

The unit is an inch, from the top left corner. Every call moves the cursor (self.y) down; nothing starts a new page by itself, and a page
that is too full stops the program.
"""
import functools
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import text_to_path

INK, INK2, MUTED, GRID, AXIS, WASH = "#0b0b0b", "#52514e", "#898781", "#e6e5df", "#c3c2b7", "#f3f2ee"
BLUE, ORANGE = "#2a78d6", "#eb6834"                                               # the two colors of the project's reports
W, H, MARGIN = 8.27, 11.69, 0.62
plt.rcParams.update({"pdf.fonttype": 42, "font.size": 7.5, "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.6, "xtick.major.size": 0, "ytick.major.size": 0,
                     "axes.titlesize": 8, "axes.titleweight": "bold", "axes.titlelocation": "left", "legend.frameon": False})


@functools.lru_cache(None)
def width(t, size, bold=False):
    """Inches. (A space at the end counts.)"""
    w = lambda x: text_to_path.get_text_width_height_descent(x, FontProperties(size=size, weight="bold" if bold else "normal"), False)[0] / 72
    return w(t + "|") - w("|")


def wrap(text, size, room, bold=False):
    """"a **b** c" -> lines; a line is a list of (piece of text, bold)."""
    lines, x = [[]], 0
    for i, part in enumerate(re.split(r"\*\*", text)):
        for word in re.findall(r"\S+\s*|\s+", part):
            b = bold or i % 2 == 1
            if x + width(word.rstrip(), size, b) > room and lines[-1]:
                lines.append([])
                x = 0
            if lines[-1] and lines[-1][-1][1] == b:
                lines[-1][-1] = (lines[-1][-1][0] + word, b)
            else:
                lines[-1].append((word, b))
            x += width(word, size, b)
    return lines


class Report:
    def __init__(self, path, title, note, png=None):
        self.path, self.title, self.note, self.png, self.pages = path, title, note, png, []
        self.page()
        self.text(title, size=15, bold=True, gap=0.03)
        self.text(note, size=7.5, color=ORANGE, bold=True, gap=0.1)

    def page(self):
        self.fig = plt.figure(figsize=(W, H), facecolor="white")
        self.pages.append(self.fig)
        self.y = MARGIN
        self.put(MARGIN, H - 0.33, f"{self.title}  ·  {self.note.split('.')[0]}", 6.5, color=MUTED)
        self.put(W - MARGIN, H - 0.33, str(len(self.pages)), 6.5, color=MUTED, ha="right")

    def put(self, x, y, t, size, bold=False, color=INK, ha="left"):
        self.fig.text(x / W, 1 - y / H, t, fontsize=size, fontweight="bold" if bold else "normal", color=color, ha=ha, va="baseline", parse_math=False)

    def lines(self, x, lines, size, color=INK, lead=1.42, y=None):
        """Draws the lines from y down, and returns the y under them."""
        y = self.y if y is None else y
        for line in lines:
            y += size / 72 * lead
            at = x
            for t, b in line:
                self.put(at, y - size / 72 * 0.3, t, size, b, color)
                at += width(t, size, b)
        return y

    def text(self, t, size=8.3, bold=False, color=INK, gap=0.06, x=0, room=None):
        self.y = self.lines(MARGIN + x, wrap(t, size, room or W - 2 * MARGIN - x, bold), size, color) + gap

    def head(self, t):
        self.y += 0.09
        self.text(t, size=10.5, bold=True, gap=0.03)

    def bullets(self, items, size=8.3, gap=0.035):
        for t in items:
            self.put(MARGIN + 0.03, self.y + size / 72 * 1.12, "•", size, color=INK2)
            self.text(t, size, x=0.16, gap=gap)
        self.y += 0.04

    def table(self, head, rows, widths, size=7.3, color=None):
        """widths in inches; color(i, j) -> the background of a cell, or None"""
        x0 = [MARGIN + sum(widths[:j]) for j in range(len(widths))]
        for i, row in enumerate([head] + rows):
            cells = [wrap(str(c), size, w - 0.1, bold=i == 0) for c, w in zip(row, widths)]
            h = max(map(len, cells)) * size / 72 * 1.42 + 0.06
            for j, c in enumerate(cells):
                back = color(i - 1, j) if color and i else None
                if back:
                    self.box(x0[j] + 0.015, self.y + 0.012, widths[j] - 0.03, h - 0.024, back)
                self.lines(x0[j] + 0.05, c, size, INK2 if i == 0 else INK, y=self.y + 0.02)
            self.y += h
            self.fig.add_artist(plt.Line2D([MARGIN / W, (MARGIN + sum(widths)) / W], [1 - self.y / H] * 2, color=AXIS if i == 0 else GRID, lw=0.8 if i == 0 else 0.6))
        self.y += 0.1

    def box(self, x, y, w, h, color):
        self.fig.add_artist(plt.Rectangle((x / W, 1 - (y + h) / H), w / W, h / H, facecolor=color, edgecolor="none", transform=self.fig.transFigure, zorder=0))

    def axes(self, x, w, h, top=0.0):
        """Axes at x inches from the margin, top inches under the cursor. The cursor does not move: use space()."""
        return self.fig.add_axes([(MARGIN + x) / W, 1 - (self.y + top + h) / H, w / W, h / H])

    def space(self, h):
        self.y += h

    def close(self):
        assert len(self.pages) and self.y < H - 0.45, f"page {len(self.pages)} of {self.path} is too full: {self.y:.2f}"
        with PdfPages(self.path, metadata={"Title": self.title, "CreationDate": None}) as pdf:
            for i, fig in enumerate(self.pages, 1):
                pdf.savefig(fig, facecolor="white")
                if self.png:
                    fig.savefig(f"{self.png}_{i}.png", dpi=110, facecolor="white")
                plt.close(fig)
