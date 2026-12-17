# -*- coding: utf-8 -*-
"""Reusable flowables and charts for the report."""
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (CondPageBreak, Flowable, KeepTogether, Paragraph,
                                Spacer, Table, TableStyle)
from rep.style import *   # noqa

# ------------------------------------------------------------------ basics
class HRule(Flowable):
    def __init__(self, width=CONTENT_W, thickness=0.9, color=RULE, space=6):
        Flowable.__init__(self)
        self.width, self.thickness, self.color, self.space = width, thickness, color, space
        self.height = thickness + space

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, self.space, self.width, self.space)


class SectionHead(Flowable):
    """Big numbered section header with coloured bar."""
    def __init__(self, number, title, subtitle=None, color=BLUE, kicker=None):
        Flowable.__init__(self)
        self.number, self.title, self.subtitle, self.color = number, title, subtitle, color
        self.kicker = kicker
        self.width = CONTENT_W
        self.height = 54 if subtitle else 40

    def draw(self):
        c = self.canv
        c.setFillColor(self.color)
        c.rect(0, self.height - 30, 3.2, 30, stroke=0, fill=1)
        c.setFillColor(self.color)
        c.setFont("Body-Bold", 8)
        k = self.kicker if self.kicker is not None else "SECTION " + str(self.number)
        if k:
            c.drawString(12, self.height - 9, k)
        c.setFillColor(NAVY)
        c.setFont("Body-Bold", 17)
        c.drawString(12, self.height - 27, self.title)
        if self.subtitle:
            c.setFillColor(MUTED)
            c.setFont("Body", 9.2)
            c.drawString(12, self.height - 43, self.subtitle)


class Callout(Flowable):
    """Tinted box with a left accent bar, wrapped paragraph."""
    def __init__(self, text, color=ICEBLUE, accent=BLUE, width=CONTENT_W,
                 pad=9, label=None, label_color=None):
        Flowable.__init__(self)
        self.para = Paragraph(text, S["callout"])
        self.color, self.accent, self.pad, self.label = color, accent, pad, label
        self.label_color = label_color or accent
        self.width = width
        self._w = width

    def wrap(self, aw, ah):
        self.width = min(self.width, aw)
        inner = self.width - 2 * self.pad - 8
        lh = 0
        if self.label:
            lh = 13
        w, h = self.para.wrap(inner, ah)
        self.height = h + 2 * self.pad + lh + 2
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.setFillColor(self.color)
        c.roundRect(0, 0, self.width, self.height, 3, stroke=0, fill=1)
        c.setFillColor(self.accent)
        c.rect(0, 0, 3, self.height, stroke=0, fill=1)
        y = self.height - self.pad
        if self.label:
            c.setFillColor(self.label_color)
            c.setFont("Body-Bold", 7.4)
            c.drawString(self.pad + 8, y - 8, self.label.upper())
            y -= 13
        self.para.drawOn(c, self.pad + 8, y - self.para.height)


class StatRow(Flowable):
    """Row of stat cards: list of (big, label) tuples."""
    def __init__(self, items, width=CONTENT_W, cols=None, accent=BLUE):
        Flowable.__init__(self)
        self.items = items
        self.width = width
        self.cols = cols or len(items)
        self.height = 54
        self.accent = accent

    def wrap(self, aw, ah):
        self.width = min(self.width, aw)
        return self.width, self.height

    def draw(self):
        c = self.canv
        n = self.cols
        gap = 7
        cw = (self.width - gap * (n - 1)) / n
        for i, (big, label) in enumerate(self.items):
            x = i * (cw + gap)
            c.setFillColor(SOFT)
            c.roundRect(x, 0, cw, self.height, 2.5, stroke=0, fill=1)
            c.setFillColor(self.accent)
            c.rect(x, 0, cw, 2, stroke=0, fill=1)
            c.setFillColor(NAVY)
            c.setFont("Body-Bold", 14.5 if len(big) < 9 else 11.5)
            c.drawString(x + 8, self.height - 22, big)
            p = Paragraph(label, S["statl"])
            p.wrap(cw - 14, 30)
            p.drawOn(c, x + 8, self.height - 26 - p.height)


def table(rows, widths, header=True, zebra=True, align_left=True, font_size=7.9,
          head_bg=NAVY, pad=5.5, first_bold=True):
    """rows: list of lists of str (may contain <b> markup)."""
    data = []
    for ri, row in enumerate(rows):
        cells = []
        for ci, cell in enumerate(row):
            if header and ri == 0:
                st = S["tblh"]
            elif first_bold and ci == 0 and not header:
                st = S["tbl_b"]
            else:
                st = S["tbl"]
            cells.append(Paragraph(str(cell), st))
        data.append(cells)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
    ]
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if (i % 2) == (0 if header else 1):
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#FAFBFD")))
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), head_bg),
                  ("LINEBELOW", (0, 0), (-1, 0), 0, head_bg)]
    t.setStyle(TableStyle(style))
    return t


def h2(text):
    """Section sub-heading that never sits alone at the bottom of a page."""
    return [CondPageBreak(120), Paragraph(text, S["h2"])]


def caption(text):
    return Paragraph(text, S["caption"])


def bullets(items, style=None):
    out = []
    for it in items:
        out.append(Paragraph(it, style or S["bullet"], bulletText="\u2022"))
    return out


# ------------------------------------------------------------------ charts
def _axis_label(d, x, y, txt, size=6.6, color=MUTED, anchor="middle", bold=False):
    s = String(x, y, txt, fontName="Body-Bold" if bold else "Body",
               fontSize=size, fillColor=color)
    if anchor == "middle":
        s.textAnchor = "middle"
    elif anchor == "end":
        s.textAnchor = "end"
    d.add(s)


def hbar_chart(pairs, width=CONTENT_W, bar_h=15, gap=7, maxv=None,
               color=BLUE, unit="%", label_w=118, value_fmt="{:.2f}%"):
    """pairs: [(label, value)] descending."""
    maxv = maxv or max(v for _, v in pairs)
    h = len(pairs) * (bar_h + gap) + 8
    d = Drawing(width, h)
    track = width - label_w - 62
    for i, (lab, val) in enumerate(pairs):
        y = h - 8 - (i + 1) * (bar_h + gap) + gap
        _axis_label(d, label_w - 8, y + bar_h / 2 - 2.4, lab, size=7.2,
                    color=INK, anchor="end")
        d.add(Rect(label_w, y, track, bar_h, strokeWidth=0,
                   strokeColor=colors.HexColor("#F0F2F6"),
                   fillColor=colors.HexColor("#F0F2F6")))
        bw = track * val / maxv
        d.add(Rect(label_w, y, bw, bar_h, strokeWidth=0, strokeColor=color,
                   fillColor=color))
        if label_w + bw > width - 46:
            _axis_label(d, label_w + bw - 7, y + bar_h / 2 - 2.4, value_fmt.format(val),
                        size=6.9, color=colors.white, anchor="end", bold=True)
        else:
            _axis_label(d, label_w + bw + 5, y + bar_h / 2 - 2.4, value_fmt.format(val),
                        size=6.9, color=NAVY, anchor="start", bold=True)
    return d


def column_chart(pairs, width=CONTENT_W, height=155, color=BLUE, unit="",
                 value_fmt="{:.1f}"):
    """Vertical columns with value labels; x labels rotated-free."""
    d = Drawing(width, height)
    left, bottom, top = 26, 26, 14
    plot_w = width - left - 6
    plot_h = height - bottom - top
    n = len(pairs)
    slot = plot_w / n
    base_y = bottom
    # grid
    for i in range(4):
        y = base_y + plot_h * i / 3
        d.add(Line(left, y, left + plot_w, y, strokeColor=colors.HexColor("#EDEFF3"),
                   strokeWidth=0.5))
    for i, (lab, val, maxv) in enumerate(pairs):
        bh = plot_h * val / maxv
        x = left + i * slot + slot * 0.18
        bw = slot * 0.64
        d.add(Rect(x, base_y, bw, bh, strokeWidth=0, strokeColor=color, fillColor=color))
        _axis_label(d, x + bw / 2, base_y + bh + 3, value_fmt.format(val), size=6.6,
                    color=NAVY, bold=True)
        _axis_label(d, x + bw / 2, base_y - 9, lab, size=6.5, color=MUTED)
    return d


def line_chart(points, width=CONTENT_W, height=170, color=BLUE):
    """points: [(label, value, maxv)] - smooth-ish polyline with dots."""
    d = Drawing(width, height)
    left, bottom, top = 26, 26, 16
    plot_w = width - left - 8
    plot_h = height - bottom - top
    n = len(points)
    maxv = max(p[2] for p in points)
    for i in range(4):
        y = bottom + plot_h * i / 3
        d.add(Line(left, y, left + plot_w, y, strokeColor=colors.HexColor("#EDEFF3"),
                   strokeWidth=0.5))
        _axis_label(d, left - 5, y - 2, "{:.0f}".format(maxv * i / 3), size=5.8,
                    color=MUTED, anchor="end")
    coords = []
    for i, (lab, val, _m) in enumerate(points):
        x = left + (plot_w * i / (n - 1) if n > 1 else 0)
        y = bottom + plot_h * val / maxv
        coords.append((x, y))
        _axis_label(d, x, bottom - 9, lab, size=6.2, color=MUTED)
    for i in range(len(coords) - 1):
        d.add(Line(coords[i][0], coords[i][1], coords[i + 1][0], coords[i + 1][1],
                   strokeColor=color, strokeWidth=1.8))
    for (x, y), (lab, val, _m) in zip(coords, points):
        d.add(Line(x, bottom, x, y, strokeColor=colors.HexColor("#DCE6F6"),
                   strokeWidth=0.6))
        d.add(Polygon([x - 2.4, y, x, y + 2.6, x + 2.4, y, x, y - 2.6],
                      strokeColor=colors.white, fillColor=color, strokeWidth=0.8))
        _axis_label(d, x, y + 5, "{:.1f}".format(val), size=6.2, color=NAVY, bold=True)
    return d


def architecture_diagram(width=CONTENT_W, height=178):
    """Simple multi-process / sandbox diagram."""
    d = Drawing(width, height)
    box = colors.HexColor("#F7F9FC")
    # browser process
    d.add(Rect(0, height - 62, width, 62, strokeWidth=0, strokeColor=colors.HexColor("#0F1B2D"), fillColor=colors.HexColor("#0F1B2D")))
    _axis_label(d, 12, height - 22, "BROWSER PROCESS  (full user rights)", size=7.4,
                color=colors.white, anchor="start", bold=True)
    _axis_label(d, 12, height - 38, "UI, tabs, history, network, disk I/O - parses no HTML, "
                "runs no page JavaScript", size=6.8,
                color=colors.HexColor("#C7D2E4"), anchor="start")
    _axis_label(d, 12, height - 51, "Isi process ke paas sandbox ka 'gatekeeper' role hai.",
                size=6.8, color=colors.HexColor("#C7D2E4"), anchor="start")
    # arrow
    d.add(Line(width / 2, height - 62, width / 2, height - 84,
               strokeColor=MUTED, strokeWidth=1.1))
    d.add(Polygon([width / 2 - 3, height - 84, width / 2 + 3, height - 84,
                   width / 2, height - 78], strokeColor=MUTED, fillColor=MUTED))
    tabs = ["Tab 1\nrenderer", "Tab 2\nrenderer", "Tab 3\nrenderer", "GPU\nprocess"]
    bw = (width - 3 * 10) / 4
    for i, t in enumerate(tabs):
        x = i * (bw + 10)
        d.add(Rect(x, 30, bw, height - 118, strokeColor=colors.HexColor("#C9D6EA"),
                   fillColor=box, strokeWidth=0.8, rx=3, ry=3))
        col = BLUE if i < 3 else GREEN
        d.add(Rect(x, 30, bw, 3, strokeWidth=0, strokeColor=col, fillColor=col))
        for j, line in enumerate(t.split("\n")):
            _axis_label(d, x + bw / 2, height - 128 - j * 9, line, size=6.8,
                        color=NAVY, bold=(j == 0))
        _axis_label(d, x + bw / 2, 38, "SANDBOX", size=6.0, color=MUTED, bold=True)
    _axis_label(d, 0, 8, "Renderer ko disk ya network ka direct access nahi - har request "
                "browser process se maangni padti hai.", size=6.6, color=MUTED,
                anchor="start")
    return d


def milestone_strip(items, width=CONTENT_W, height=132):
    """items: [(year, label)] - alternating labels above/below a horizontal timeline."""
    d = Drawing(width, height)
    mid = height / 2 - 10
    n = len(items)
    x0, x1 = 46, width - 46
    d.add(Line(x0, mid, x1, mid, strokeColor=colors.HexColor("#C9D6EA"), strokeWidth=1.4))
    palette = [BLUE, RED, YELLOW, GREEN, BLUE, RED, GREEN, YELLOW]
    for i, (year, label) in enumerate(items):
        x = x0 + (x1 - x0) * i / (n - 1)
        col = palette[i % len(palette)]
        above = (i % 2 == 0)
        # connector
        yy = mid + (16 if above else -16)
        d.add(Line(x, mid, x, yy, strokeColor=col, strokeWidth=0.9))
        d.add(Polygon([x - 3.6, mid, x, mid + 3.6, x + 3.6, mid, x, mid - 3.6],
                      strokeColor=colors.white, fillColor=col, strokeWidth=0.9))
        if above:
            _axis_label(d, x, mid + 17, year, size=7.4, color=col, bold=True)
            words = label.split(" ")
            lines, cur = [], ""
            for w in words:
                if len(cur) + len(w) > 17 and cur:
                    lines.append(cur); cur = w
                else:
                    cur = (cur + " " + w).strip()
            if cur:
                lines.append(cur)
            for j, ln in enumerate(lines[:3]):
                _axis_label(d, x, mid + 28 + (len(lines[:3]) - 1 - j) * 8.6, ln,
                            size=6.2, color=MUTED)
        else:
            _axis_label(d, x, mid - 24, year, size=7.4, color=col, bold=True)
            words = label.split(" ")
            lines, cur = [], ""
            for w in words:
                if len(cur) + len(w) > 17 and cur:
                    lines.append(cur); cur = w
                else:
                    cur = (cur + " " + w).strip()
            if cur:
                lines.append(cur)
            for j, ln in enumerate(lines[:3]):
                _axis_label(d, x, mid - 35 - j * 8.6, ln, size=6.2, color=MUTED)
    return d


def flywheel(width=CONTENT_W, height=142):
    """5-step revenue flywheel for the business model section."""
    d = Drawing(width, height)
    steps = [("Users", "Android +\nfree download"),
             ("Chrome", "default\nsearch box"),
             ("Google\nSearch", "ads +\nAI Mode"),
             ("Ad revenue", "search\nmonetisation"),
             ("Paid\ndistribution", "deals +\nmarketing")]
    n = len(steps)
    gap = 16
    bw = (width - gap * (n - 1)) / n
    bh = 46
    y = height - bh - 30
    for i, (head, sub) in enumerate(steps):
        x = i * (bw + gap)
        col = [BLUE, GREEN, YELLOW, RED, BLUE][i]
        d.add(Rect(x, y, bw, bh, strokeColor=colors.HexColor("#D5DDEC"),
                   fillColor=colors.HexColor("#F7F9FC"), strokeWidth=0.8, rx=3, ry=3))
        d.add(Rect(x, y + bh - 3, bw, 3, strokeWidth=0, strokeColor=col, fillColor=col))
        for j, line in enumerate(head.split("\n")):
            _axis_label(d, x + bw / 2, y + bh - 16 - j * 10, line, size=7.6,
                        color=NAVY, bold=True)
        for j, line in enumerate(sub.split("\n")):
            _axis_label(d, x + bw / 2, y + 12 - j * 8, line, size=5.9, color=MUTED)
        if i < n - 1:
            ax = x + bw + 3
            d.add(Line(ax, y + bh / 2, ax + gap - 6, y + bh / 2, strokeColor=MUTED,
                       strokeWidth=1))
            d.add(Polygon([ax + gap - 6, y + bh / 2 - 2.6, ax + gap - 6, y + bh / 2 + 2.6,
                           ax + gap - 1, y + bh / 2], strokeColor=MUTED, fillColor=MUTED))
    # return loop
    ly = y - 22
    d.add(Line(width - bw / 2, y, width - bw / 2, ly, strokeColor=BLUE, strokeWidth=1))
    d.add(Line(width - bw / 2, ly, bw / 2, ly, strokeColor=BLUE, strokeWidth=1))
    d.add(Line(bw / 2, ly, bw / 2, y - 1, strokeColor=BLUE, strokeWidth=1))
    d.add(Polygon([bw / 2 - 2.6, y - 4, bw / 2 + 2.6, y - 4, bw / 2, y + 2],
                  strokeColor=BLUE, fillColor=BLUE))
    _axis_label(d, width / 2, ly + 5,
                "distribution me wapas invest  \u2192  zyada users  \u2192  flywheel tez",
                size=6.6, color=BLUE, bold=True)
    return d
