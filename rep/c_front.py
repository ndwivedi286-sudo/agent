# -*- coding: utf-8 -*-
"""Front matter: cover art, about page, executive summary."""
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, Spacer
from rep.components import *   # noqa
from rep.style import *        # noqa

TITLE = "Google Chrome"
SUB = "Ek browser ka 18 saal: 2008 se 2026 tak ka poora public release, feature aur impact record"

REPORT_DATE = "17 December 2026"
STABLE_NOW = "Chrome 159.0.8154.58 / .59"


# ------------------------------------------------------------------ cover
COVER_INDEX = [
    ("01", "Executive summary - 8 findings"),
    ("02", "Chrome kab bana: janm ki kahani"),
    ("03", "Architecture: 4 design decisions"),
    ("04", "Release timeline 2008-2026 (~95 entries)"),
    ("05", "Numbers: cadence aur volume"),
    ("06", "Web Store, MV2 se MV3 tak"),
    ("07", "Market share aur 'kyun jeeta'"),
    ("08", "Paisa, antitrust, criticism, AI era"),
]


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    cols = [BLUE, RED, YELLOW, GREEN]
    bw = PAGE_W / 4
    for i, col in enumerate(cols):
        c.setFillColor(col)
        c.rect(i * bw, PAGE_H - 7, bw, 7, stroke=0, fill=1)

    c.setFillColor(colors.HexColor("#1B2A42"))
    for x in range(40, int(PAGE_W) - 20, 26):
        for y in range(130, int(PAGE_H) - 90, 26):
            c.circle(x, y, 0.7, stroke=0, fill=1)

    c.setFillColor(colors.HexColor("#8FB6F5"))
    c.setFont("Body-Bold", 8.6)
    c.drawString(MARGIN_L, PAGE_H - 92,
                 "DEEP RESEARCH REPORT  \u00b7  BROWSER HISTORY, RELEASES & ANALYSIS")

    c.setFillColor(colors.white)
    c.setFont("Body-Bold", 44)
    c.drawString(MARGIN_L, PAGE_H - 152, "Google Chrome")
    c.setFillColor(colors.HexColor("#C7D7F5"))
    c.setFont("Body", 14.5)
    c.drawString(MARGIN_L, PAGE_H - 180,
                 "2008 - 2026: 18 saal, 159 major versions, ek duniya par raaj")

    c.setStrokeColor(colors.HexColor("#2A3B57"))
    c.setLineWidth(1)
    c.line(MARGIN_L, PAGE_H - 200, PAGE_W - MARGIN_L, PAGE_H - 200)

    body = ("Chrome kab bana, kaise bana, aur us din se aaj tak Google ne usme kya kya "
            "<b>publicly</b> release kiya - har version, har feature, Web Store par chadhi "
            "extensions, market share ka safar, aur uske peeche ka business + political "
            "analysis. Sab kuch verified public sources se, ek hi document me.")
    p = Paragraph(body, ParagraphStyle("cov", fontName="Body", fontSize=10.2, leading=16.6,
                                       textColor=colors.HexColor("#D3DDEE")))
    w, h = p.wrap(438, 200)
    p.drawOn(c, MARGIN_L, PAGE_H - 218 - h)

    # index block
    y0 = PAGE_H - 218 - h - 40
    c.setFillColor(colors.HexColor("#6E82A4"))
    c.setFont("Body-Bold", 7.2)
    c.drawString(MARGIN_L, y0, "ANDAR KYA HAI")
    c.setStrokeColor(colors.HexColor("#22314B"))
    c.line(MARGIN_L, y0 - 6, PAGE_W - MARGIN_L, y0 - 6)
    col_w = (PAGE_W - 2 * MARGIN_L) / 2
    for i, (num, txt) in enumerate(COVER_INDEX):
        col = i // 4
        row = i % 4
        x = MARGIN_L + col * col_w
        y = y0 - 24 - row * 17
        c.setFillColor(colors.HexColor("#3D5C8F"))
        c.setFont("Body-Bold", 8)
        c.drawString(x, y, num)
        c.setFillColor(colors.HexColor("#C7D2E4"))
        c.setFont("Body", 8.6)
        c.drawString(x + 20, y, txt)

    # pull quote
    q = ("\u201cThe idea was to apply search's logic to the browser: focus on the content, "
         "with little around it.\u201d")
    lines = simpleSplit(q, "Body", 11.2, 400)
    qy = y0 - 122
    c.setStrokeColor(colors.HexColor("#2E4A78"))
    c.setLineWidth(2)
    c.line(MARGIN_L, qy - len(lines) * 18 + 4, MARGIN_L, qy + 6)
    c.setFillColor(colors.HexColor("#C7D7F5"))
    c.setFont("Body", 11.2)
    yy = qy
    for ln in lines:
        c.drawString(MARGIN_L + 14, yy, ln)
        yy -= 18
    c.setFillColor(colors.HexColor("#5F7699"))
    c.setFont("Body", 7.4)
    c.drawString(MARGIN_L + 14, yy - 1, "\u2014 Chromium team, 10th anniversary post (2018), describing the 2006 brief")

    # stat strip
    stats = [("02 Sep 2008", "public beta"), ("11 Dec 2008", "pehla stable"),
             ("159", "major versions"), ("69.6%", "global share")]
    x = MARGIN_L
    for i, (big, small) in enumerate(stats):
        c.setFillColor(colors.HexColor("#16233A"))
        c.roundRect(x, 214, 112, 52, 3, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#1A73E8"))
        c.rect(x, 214, 112, 2, stroke=0, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Body-Bold", 12.5)
        c.drawString(x + 10, 244, big)
        c.setFillColor(colors.HexColor("#96A7C4"))
        c.setFont("Body", 7.4)
        c.drawString(x + 10, 229, small)
        x += 122

    # meta block
    meta = [("Report date", REPORT_DATE),
            ("Latest stable at writing", STABLE_NOW + "  (8 Dec 2026)"),
            ("Prepared by", "Arena.ai Agent Mode  \u00b7  research + analysis"),
            ("Language", "Hinglish (Roman Hindi) + English technical terms")]
    y = 176
    for k, v in meta:
        c.setFillColor(colors.HexColor("#6E82A4"))
        c.setFont("Body-Bold", 7.2)
        c.drawString(MARGIN_L, y, k.upper())
        c.setFillColor(colors.HexColor("#DCE5F3"))
        c.setFont("Body", 8.3)
        c.drawString(MARGIN_L + 132, y, v)
        y -= 15

    c.setFillColor(colors.HexColor("#2A3B57"))
    c.rect(MARGIN_L, 110, PAGE_W - 2 * MARGIN_L, 0.8, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#6E82A4"))
    c.setFont("Body", 6.6)
    note = ("Sources: Google Chromium blog & Chrome Releases, Chrome for Developers, Chrome Enterprise "
            "release notes, StatCounter Global Stats, Backlinko/Chrome-Stats, US District Court (DDC) "
            "filings, and contemporary press archives.")
    note2 = ("Note: market-share aur user-count figures estimates hain (page-view panels + ITU "
             "internet-user data), census nahi. Har number ke saath source aur mahina diya gaya hai.")
    yy = 98
    for line in simpleSplit(note, "Body", 6.6, PAGE_W - 2 * MARGIN_L):
        c.drawString(MARGIN_L, yy, line)
        yy -= 9
    yy -= 2
    c.setFillColor(colors.HexColor("#5A6C88"))
    for line in simpleSplit(note2, "Body", 6.6, PAGE_W - 2 * MARGIN_L):
        c.drawString(MARGIN_L, yy, line)
        yy -= 9
    c.restoreState()


# ------------------------------------------------------------------ about
def about_section():
    s = []
    s.append(SectionHead(0, "Is report ko kaise padhein", "Scope, method, aur ek zaroori clarification",
                         color=MUTED, kicker="INTRODUCTION"))
    s.append(Paragraph(
        "Aapne poocha: <b>Google Chrome kab bana tha</b>, aur <b>tab se aaj tak us par publicly "
        "kya kya upload/release hua</b> - uski list, deep research aur analysis ke saath. "
        "Is report me hum us sawaal ko teen layer me todte hain, kyunki 'publicly upload' ke "
        "teen matlab ho sakte hain:", S["body"]))
    s.extend(bullets([
        "<b>Layer 1 - Releases (versions):</b> Google ne 2 September 2008 se lekar 8 December 2026 "
        "tak 159 major versions aur 1,600+ stable updates publicly ship kiye. Har version ke saath "
        "naye features, security fixes aur platform APIs aaye - Section 4 me poori timeline hai.",
        "<b>Layer 2 - Chrome Web Store (extensions, themes, apps):</b> 2010 me khula store aaj "
        "~2.5 lakh listings host karta hai - 166k+ extensions, 70k themes, 14.6k apps. Section 6 "
        "me ecosystem, Manifest V2 se V3 tak ka poora kissa aur numbers hain.",
        "<b>Layer 3 - Content/standards:</b> Chrome ne web standards (HTML/CSS/JS features), "
        "Privacy Sandbox APIs, aur ab AI features (Gemini in Chrome) publicly push kiye. "
        "Ye Section 5, 9 aur 10 me analyse hua hai.",
    ]))
    s.extend(h2("Aapka sawaal, aur is report me uska jawab"))
    rows = [["Aapka sawaal", "Section", "Kya milega"],
            ["Chrome kab bana tha?", "2, 3", "2006 se 2008 tak ki timeline, exact dates, launch ke 10 facts"],
            ["Tab se aaj tak kya kya publicly aaya?", "4, 5", "5 eras me ~95 releases, cadence analysis, patch volume"],
            ["Us par kya 'upload' hua?", "6", "Web Store ke 2.5 lakh listings, MV2 se MV3, security incidents"],
            ["Kitna bada aur kitna mazboot hai?", "7", "Market share, region/India data, jeet ke 6 mechanics"],
            ["Paisa kaise banata hai?", "8", "Default placement deals, $26.3 bn, enterprise + AI subscriptions"],
            ["Vivaad aur regulation?", "9, 10", "RAM/privacy/MV3 shikayatein, antitrust chronology, AI risk"],
            ["Aage kya hoga?", "11, 12", "2027 outlook (confidence ke saath), action checklist"]]
    s.append(table(rows, [162, 52, CONTENT_W - 214]))
    s.append(caption("Table 0.1 - Reading map: seedha apne sawaal par jump karein."))
    s.append(Paragraph("Method (kaise research kiya gaya)", S["h3"]))
    s.append(Paragraph(
        "Primary sources ko preference di gayi: Chromium blog aur Chrome Releases (official release "
        "notes), Chrome for Developers documentation (Manifest V2 deprecation timeline), Chrome "
        "Enterprise release notes, aur US District Court (DDC) ke public filings. Market data ke "
        "liye StatCounter Global Stats (page views par based panel) aur Chrome-Stats/Backlinko "
        "ki extension counts use ki gayi hain. Jahan sources me conflict tha, wahan dono numbers "
        "diye gaye hain - jaise user count 3.8 se 4.4 billion ke beech estimate hota hai.", S["body"]))
    s.append(Callout(
        "<b>Ek honest disclaimer:</b> Google Chrome ka user count khud publish nahi karta. "
        "StatCounter page-views measure karta hai, logon ki ginti nahi; isliye 'users' ka number "
        "hamesha estimate hota hai. Isi tarah 'active extension' ki definition har source me alag "
        "hai (listings vs installs vs updates). Report me har number ke saath source aur mahina "
        "diya gaya hai taaki aap khud verify kar sakein.",
        color=colors.HexColor("#FFF8E6"), accent=YELLOW, label="Data hygiene"))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ exec summary
def exec_summary():
    s = []
    s.append(SectionHead(1, "Executive Summary", "10 minute me poora picture", color=BLUE))
    s.append(Paragraph(
        "Chrome ek browser nahi, ek <b>distribution machine</b> hai. 2008 me Google ne ise isliye "
        "banaya kyunki uski poori business (Search + Ads) web par chalti thi, aur web ka darwaza "
        "Microsoft ka Internet Explorer tha - jo tab ~70-95% market par tha aur naye web standards "
        "adopt karne me slow tha. 18 saal baad Chrome ke paas 69.6% global share, ~4 billion "
        "ke aas-paas users, 159 major releases aur ek 2.5 lakh listing ka extension store hai. "
        "Neeche 8 findings hain jo is poore report ka nichod hain.", S["lead"]))
    s.append(Spacer(1, 8))
    s.append(StatRow([("02 Sep 2008", "public beta (Windows, 43 languages)"),
                      ("11 Dec 2008", "pehla stable: 1.0.154.36"),
                      ("159", "major versions (Dec 2026: v159)"),
                      ("~4 bn", "estimated users, 2026")], accent=BLUE))
    s.append(Spacer(1, 10))
    s.append(StatRow([("69.63%", "global browser share (Nov 2026)"),
                      ("89.69%", "India share (Nov 2026)"),
                      ("~166k", "extensions in Web Store"),
                      ("14 din", "naya release cycle (2026 se)")], accent=GREEN))
    s.append(Spacer(1, 14))

    findings = [
        ("1. Chrome ka janm 2006 me hua, public launch 2008 me.",
         "Sundar Pichai ki team ne 2006 me kaam shuru kiya; 1 Sept 2008 ko announcement, 2 Sept 2008 "
         "ko Windows beta (0.2.149.27), aur 11 Dec 2008 ko stable 1.0.154.36. Saath hi poora code "
         "Chromium naam se BSD license par open-source ho gaya - yahi Chrome ke phailne ka sabse "
         "bada structural reason tha (Edge, Brave, Opera, Vivaldi, Samsung Internet sab usi code par hain)."),
        ("2. Jeet ka formula teen cheezon par tha: speed, stability, silence.",
         "V8 JavaScript engine (tez JS), multi-process architecture + sandbox (ek tab crash = browser "
         "safe), aur minimal UI (omnibox, koi toolbar nahi) + silent auto-update. 2010 se 6-week "
         "'release train' model apnaya gaya, jisse Chrome har 6 hafte me naya kuch dene laga - "
         "IE/Firefox ke saal-bhar ke cycles ke saamne ye marketing se bada advantage tha."),
        ("3. Market share ka safar: 1% (2008) se 32% (2012, IE ko overtake) se 69.6% (2026).",
         "StatCounter ke mutabik May 2012 pehla poora mahina tha jab Chrome ne IE ko peeche chhoda "
         "(32.43% vs 32.12%). 2016 tak desktop user-share 50% cross ho gaya. 2019 ke baad koi "
         "competitor 20% ke upar nahi gaya."),
        ("4. 'Publicly upload' ka sabse bada hissa: 1,600+ stable updates.",
         "Chrome Releases blog par 2008 se ab tak ~1,616 stable update posts hain. Sirf 2025-26 me "
         "hi Chrome 132 se 159 tak ka safar hua, aur 2026 ke aakhri mahine me ek hi update (Chrome 159) "
         "ne 273 security holes fix kiye - 6 critical. Ye scale hi Chrome ki security model hai: "
         "chhote-chhote, automatic, silent patches."),
        ("5. Extension ecosystem double-edged sword nikla.",
         "Web Store par ~251k listings, ~1.69 billion total installs, lekin 90% extensions ke paas "
         "1,000 se kam users hain aur 2024-2026 ke beech malicious extension campaigns ne ~8.8 million "
         "users ko affect kiya. Manifest V2 se V3 ka switch (2025-26 me complete) security ke naam par "
         "hua, par ad-blockers - khaas taur par uBlock Origin - uski keemat chuka rahe hain."),
        ("6. Paisa browser se nahi, default placement se aata hai.",
         "US antitrust trial me aaya ki Google ne 2021 me default search placement ke liye ~$26.3 "
         "billion pay kiya. Chrome ka asli asset uski search box hai. Isi wajah se DOJ ne 2024 me "
         "Chrome divestiture maanga - Judge Mehta ne Sept 2025 me mana kar diya, par behavioral "
         "remedies (exclusive deals ban, data sharing) lag gaye. Appeal 2026 me DC Circuit me pending hai."),
        ("7. 2025-26 ka chapter AI ka hai - aur ye browser ke definition ko badal raha hai.",
         "21 May 2025 se Gemini in Chrome (US, AI Pro/Ultra) rollout hua; Jan 2026 me Gemini 3 ke "
         "saath side panel, Nano Banana aur 'auto browse' (agentic browsing) aaya; Dec 2026 me "
         "'skills' auto-apply ho rahe hain. Browser ab passive viewer se active agent ban raha hai - "
         "aur uske saath naya risk surface (prompt injection, consent, data access) bhi aa raha hai."),
        ("8. Release cadence teen guna tez hui: 6 hafte -> 4 hafte (2021) -> 2 hafte (2026).",
         "Chrome 94 (Sept 2021) ne 4-week cycle shuru kiya; Chrome 153 (Sept 2026) se 2-week cycle "
         "live hai. Developers aur IT admins ke liye iska matlab hai: enterprise testing window "
         "aur chhota, aur 'Extended Stable' jaise escape hatches zyada important."),
    ]
    for head, body in findings:
        s.append(KeepTogether([
            Paragraph(head, S["h3"]),
            Paragraph(body, S["body"]),
        ]))
    s.append(Spacer(1, 4))
    s.append(Callout(
        "<b>Ek line me:</b> Chrome ne browser ko 'software' se 'platform + distribution channel' "
        "bana diya. Uska technical core 2008 me hi set ho gaya tha; 2013 (Blink), 2018 (Site "
        "Isolation), 2021 (4-week cycle) aur 2025-26 (Gemini) sirf us core ke upar chadhe layers hain.",
        label="Bottom line"))
    s.append(Spacer(1, 10))
    s.append(Paragraph("Ek nazar me: Chrome ka timeline", S["h3"]))
    s.append(milestone_strip([
        ("2008", "beta aur pehla stable"),
        ("2010", "extensions + Web Store"),
        ("2012", "IE ko overtake"),
        ("2013", "apna Blink engine"),
        ("2018", "Site Isolation"),
        ("2021", "4-hafte cycle"),
        ("2025", "Gemini in Chrome"),
        ("2026", "2-hafte cycle"),
    ]))
    s.append(caption("Figure 1.1 - 18 saal, 8 turning points. Detail Section 4 me."))
    s.append(PageBreak())
    return s


def glance():
    """'Chrome at a glance' reference sheet, placed after the executive summary."""
    s = []
    s.append(SectionHead("1B", "Chrome at a glance", "Ek page ka fact sheet - Dec 2026", color=BLUE, kicker="SECTION 1 \u00b7 ANNEX"))
    rows = [["Field", "Value"],
            ["Naam ka matlab", "'Chrome' = content ke aas-paas ka metal frame; open-source project ka naam 'Chromium'"],
            ["Owner", "Google LLC (Alphabet Inc.)"],
            ["Pehla public beta", "2 September 2008 - version 0.2.149.27, Windows XP/Vista, 43 languages, 100+ countries"],
            ["Pehla stable", "11 December 2008 - version 1.0.154.36"],
            ["Open-source base", "Chromium project, BSD-style licenses (2008 se aaj tak)"],
            ["Rendering engine", "Blink (2013 se; pehle WebKit). iOS par Apple ki wajah se WebKit hi rehta hai"],
            ["JS engine", "V8 (JIT compilation); yahi engine Node.js aur Electron me bhi hai"],
            ["Channels", "Canary (daily) - Dev (weekly) - Beta - Stable; plus Early Stable aur Enterprise Extended Stable"],
            ["Cadence", "2 hafte (Sep 2026 se). Isse pehle 4 hafte (2021-26), 6 hafte (2010-21)"],
            ["Latest stable (8 Dec 2026)", "Chrome 159.0.8154.58 (Linux) / .58-.59 (Windows, macOS); 273 security fixes"],
            ["Next", "Chrome 160 - Early Stable 9 Dec 2026, GA 5 Jan 2027 (Windows 10 ke purane builds ka last supported version)"],
            ["Platforms", "Windows, macOS, Linux, Android, iOS/iPadOS, ChromeOS, ChromeOS Flex, Android tablets"],
            ["Global share (Nov 2026)", "69.63% all platforms; 67.65% desktop; 71.26% mobile; 55.17% tablet"],
            ["India share (Nov 2026)", "89.69% (all platforms); 81.82% desktop (Sep 2026)"],
            ["Estimated users", "3.8 - 4.4 billion (estimate: StatCounter share x ITU internet users)"],
            ["Web Store (May 2026)", "251,488 listings: ~166,760 extensions, 70,127 themes, 14,601 apps; ~1.69 bn installs"],
            ["Revenue model", "Free browser; revenue indirect - search default, paid placement ($26.3 bn in 2021), enterprise, AI subscriptions"],
            ["Main controversies", "RAM usage, privacy/cookies, Manifest V3 ad-blocking, monopoly/default deals, malicious extensions, AI agent consent"]]
    s.append(table(rows, [124, CONTENT_W - 124]))
    s.append(caption("Table 1.1 - Chrome at a glance. Har value ke source aur detail aage ke sections me hai."))
    s.append(Spacer(1, 6))
    s.append(Callout(
        "<b>Agar aapko sirf ek page yaad rakhna hai:</b> Chrome 2 September 2008 ko public hua, "
        "11 December 2008 ko stable, 2012 me IE se aage nikla, 2021 se 4-hafte aur 2026 se 2-hafte "
        "cycle par chalta hai, aur ab Gemini ke saath browser se agent ban raha hai. Aaj ka version "
        "159 hai, global share ~69.6%, aur India me ~90%.",
        label="TL;DR", color=ICEBLUE))
    s.append(PageBreak())
    return s
