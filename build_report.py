# -*- coding: utf-8 -*-
"""Builds the Google Chrome research report PDF."""
import sys
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, Frame, NextPageTemplate, PageBreak,
                                PageTemplate, Paragraph, Spacer)
from reportlab.platypus.tableofcontents import TableOfContents

from rep.style import *                      # noqa
from rep.components import SectionHead, HRule, table, caption
from rep import c_front, c_history, c_market, c_analysis

OUT = "Google_Chrome_Deep_Research_Report_2008-2026.pdf"


class ChromeDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, SectionHead) and flowable.title != "Contents":
            key = "sec%s" % flowable.number
            self.canv.bookmarkPage(key)
            label = flowable.title if not flowable.number else "%s.  %s" % (
                flowable.number, flowable.title)
            self.notify("TOCEntry", (0, label, self.page, key))


def on_cover(canv, doc):
    c_front.draw_cover(canv, doc)


def on_body(canv, doc):
    canv.saveState()
    # running header
    canv.setFillColor(MUTED)
    canv.setFont("Body", 6.9)
    canv.drawString(MARGIN_L, PAGE_H - 40, "GOOGLE CHROME  \u00b7  DEEP RESEARCH REPORT  \u00b7  2008-2026")
    canv.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 40, "17 December 2026")
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.6)
    canv.line(MARGIN_L, PAGE_H - 47, PAGE_W - MARGIN_R, PAGE_H - 47)
    # footer
    canv.line(MARGIN_L, MARGIN_B - 16, PAGE_W - MARGIN_R, MARGIN_B - 16)
    canv.setFont("Body", 6.9)
    canv.setFillColor(MUTED)
    canv.drawString(MARGIN_L, MARGIN_B - 27,
                    "Arena.ai Agent Mode  \u00b7  Sources: Chromium blog, Chrome Releases, "
                    "Chrome for Developers, StatCounter, court filings")
    canv.setFillColor(NAVY)
    canv.setFont("Body-Bold", 7.6)
    canv.drawRightString(PAGE_W - MARGIN_R, MARGIN_B - 27, "%d" % canv.getPageNumber())
    canv.restoreState()


def build():
    doc = ChromeDoc(OUT, pagesize=A4, leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                    topMargin=MARGIN_T, bottomMargin=MARGIN_B,
                    title="Google Chrome: Deep Research Report (2008-2026)",
                    author="Arena.ai Agent Mode",
                    subject="History, public releases, ecosystem and analysis of Google Chrome",
                    creator="reportlab")
    full = Frame(0, 0, PAGE_W, PAGE_H, id="full", leftPadding=0, rightPadding=0,
                 topPadding=0, bottomPadding=0)
    body = Frame(MARGIN_L, MARGIN_B, CONTENT_W, PAGE_H - MARGIN_T - MARGIN_B,
                 id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[full], onPage=on_cover),
        PageTemplate(id="body", frames=[body], onPage=on_body),
    ])

    story = [NextPageTemplate("body"), Spacer(1, 1), PageBreak()]

    # about + contents
    story += c_front.about_section()

    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("toc1", fontName="Body", fontSize=9.4, leading=17.5,
                       textColor=INK, spaceBefore=0.5),
    ]
    toc.dotsMinLevel = 0
    story.append(SectionHead(0, "Contents", "13 numbered sections + annex  -  30+ tables and figures", color=BLUE, kicker="CONTENTS"))
    story.append(Spacer(1, 8))
    story.append(toc)
    story.append(Spacer(1, 26))
    story.append(Paragraph("Teen reading paths", S["h2"]))
    story.append(table([
        ["Samay", "Kya padhein"],
        ["5 minute", "Section 1 (executive summary) + Section 1B (at a glance) - poora picture mil jayega"],
        ["20 minute", "Section 2, 5 aur 8: janm ki kahani, release timeline, market share aur paisa"],
        ["Poora (45+ min)", "Sab kuch. Section 6-7 ecosystem ke liye, 9-10 vivaad aur AI ke liye, 11-12 outlook ke liye"],
    ], [110, CONTENT_W - 110]))
    story.append(caption("Figure 0.1 - Reading paths. Har section independent bhi padha ja sakta hai."))
    story.append(PageBreak())

    story += c_front.exec_summary()
    story += c_front.glance()
    story += c_history.origin()
    story += c_history.architecture()
    story += c_history.timeline()
    story += c_history.cadence()
    story += c_market.webstore()
    story += c_market.market()
    story += c_analysis.business()
    story += c_analysis.criticism()
    story += c_analysis.ai_era()
    story += c_analysis.outlook()
    story += c_analysis.takeaways()
    story += c_analysis.glossary_sources()

    doc.multiBuild(story)
    print("wrote", OUT)


if __name__ == "__main__":
    build()
