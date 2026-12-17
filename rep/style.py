# -*- coding: utf-8 -*-
"""Styles, colours and helpers for the Chrome research report PDF."""
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ---------------------------------------------------------------- fonts
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Body", FONT_DIR + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Body-Bold", FONT_DIR + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold",
                              italic="Body", boldItalic="Body-Bold")

# ---------------------------------------------------------------- palette
NAVY   = colors.HexColor("#0F1B2D")
INK    = colors.HexColor("#1F2937")
MUTED  = colors.HexColor("#667085")
RULE   = colors.HexColor("#E4E7EC")
SOFT   = colors.HexColor("#F7F9FC")
BLUE   = colors.HexColor("#1A73E8")
RED    = colors.HexColor("#D93025")
YELLOW = colors.HexColor("#F9AB00")
GREEN  = colors.HexColor("#188038")
ICEBLUE = colors.HexColor("#EAF2FE")

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 48
MARGIN_T = 64
MARGIN_B = 54
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

# ---------------------------------------------------------------- styles
def _p(name, **kw):
    base = dict(fontName="Body", fontSize=9.7, leading=15.2, textColor=INK,
                alignment=TA_JUSTIFY, spaceAfter=7)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {}
S["kicker"]  = _p("kicker", fontName="Body-Bold", fontSize=8, leading=10,
                  textColor=BLUE, alignment=TA_LEFT, spaceAfter=2)
S["h1"]      = _p("h1", fontName="Body-Bold", fontSize=20, leading=24,
                  textColor=NAVY, alignment=TA_LEFT, spaceAfter=4, spaceBefore=0)
S["h1sub"]   = _p("h1sub", fontSize=10.2, leading=15, textColor=MUTED,
                  alignment=TA_LEFT, spaceAfter=14)
S["h2"]      = _p("h2", fontName="Body-Bold", fontSize=12.6, leading=16,
                  textColor=NAVY, alignment=TA_LEFT, spaceBefore=12, spaceAfter=5)
S["h3"]      = _p("h3", fontName="Body-Bold", fontSize=10.2, leading=13,
                  textColor=BLUE, alignment=TA_LEFT, spaceBefore=9, spaceAfter=3)
S["body"]    = _p("body")
S["body_l"]  = _p("body_l", alignment=TA_LEFT)
S["lead"]    = _p("lead", fontSize=10.6, leading=17, textColor=colors.HexColor("#344054"))
S["bullet"]  = _p("bullet", leftIndent=13, bulletIndent=2, spaceAfter=4.5,
                  alignment=TA_LEFT)
S["small"]   = _p("small", fontSize=8.2, leading=11.6, textColor=MUTED,
                  alignment=TA_LEFT, spaceAfter=4)
S["caption"] = _p("caption", fontName="Body-Bold", fontSize=7.8, leading=10,
                  textColor=MUTED, alignment=TA_LEFT, spaceAfter=3)
S["tblh"]    = _p("tblh", fontName="Body-Bold", fontSize=7.9, leading=10.2,
                  textColor=colors.white, alignment=TA_LEFT, spaceAfter=0)
S["tbl"]     = _p("tbl", fontSize=7.9, leading=10.6, alignment=TA_LEFT, spaceAfter=0)
S["tbl_b"]   = _p("tbl_b", fontName="Body-Bold", fontSize=7.9, leading=10.6,
                  textColor=NAVY, alignment=TA_LEFT, spaceAfter=0)
S["callout"] = _p("callout", fontSize=9.3, leading=14.4,
                  alignment=TA_LEFT, spaceAfter=0)
S["quote"]   = _p("quote", fontSize=10, leading=16, textColor=colors.HexColor("#344054"),
                  alignment=TA_LEFT, spaceAfter=0)
S["statn"]   = _p("statn", fontName="Body-Bold", fontSize=17, leading=19,
                  textColor=NAVY, alignment=TA_LEFT, spaceAfter=1)
S["statl"]   = _p("statl", fontSize=7.4, leading=9.6, textColor=MUTED,
                  alignment=TA_LEFT, spaceAfter=0)
