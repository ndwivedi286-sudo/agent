# -*- coding: utf-8 -*-
"""Sections 6-7: Web Store ecosystem, market share analysis."""
from reportlab.lib import colors
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, Spacer
from rep.components import *   # noqa
from rep.style import *        # noqa


def webstore():
    s = []
    s.append(SectionHead(6, "Chrome Web Store: kya kya 'upload' hua", "2.5 lakh listings, Manifest V2 ka ant, aur security ka bill", color=BLUE))
    s.append(Paragraph(
        "Agar 'publicly upload' ka matlab extension ecosystem hai, to jawab ye hai: Web Store "
        "December 2010 me khula aur aaj (May 2026 data) usme <b>251,488 listings</b> hain - "
        "jinme ~166,760 extensions, 70,127 themes aur 14,601 apps hain. Total installs ~1.69 billion, "
        "aur Google ke apne 15 official extensions me se sirf Google Translate ke paas ~39 million "
        "users hain. Yani store ka size badalon jaisa bada hai, par asli power kuch hi extensions "
        "ke paas hai.", S["body"]))
    s.append(hbar_chart([("Extensions", 166760), ("Themes", 70127), ("Apps", 14601)],
                        maxv=180000, color=BLUE, value_fmt="{:.0f}", label_w=90))
    s.append(caption("Figure 6.1 - Web Store composition (Chrome-Stats / Backlinko, May 2026). Kuch sources 'active' extensions ~111k batate hain - definition par depend karta hai."))
    s.append(Spacer(1, 6))
    s.append(Paragraph("Long tail: 90% extensions ke paas 1,000 se kam users", S["h3"]))
    s.append(hbar_chart([("0 / hidden", 13.44), ("1-9 users", 34.23), ("10-99", 26.97),
                         ("100-1k", 15.47), ("1k-10k", 6.78), ("10k-100k", 2.40),
                         ("100k-1M", 0.58), ("1M+", 0.12)],
                        maxv=36, color=GREEN, label_w=90))
    s.append(caption("Figure 6.2 - Web Store items ka user-count distribution (%, Chrome-Stats). 0.7% se bhi kam items ke paas 100k+ users hain."))
    s.append(Paragraph(
        "Ye long tail hi security ka structural problem hai: chhoti, abandoned extensions update "
        "nahi hoti, unka ownership bik jaata hai, aur attacker unke through data chura sakte hain. "
        "Public reporting ke mutabik 2024-2026 ke beech malicious extension campaigns ne ~8.8 million "
        "users ko affect kiya. Isi liye Chrome ab extension pages par 'verified publisher' signals, "
        "limited permissions aur review queues par zyada zor deta hai.", S["body"]))

    s.extend(h2("Manifest V2 se V3: poora kissa"))
    s.append(Paragraph(
        "Ye Chrome ki sabse disputed technical decision hai aur ise samajhna zaroori hai. Manifest "
        "V2 (purana model) me extensions ko <b>webRequest</b> API milta tha - wo har network request "
        "ko real-time par dekh kar decide kar sakte the ki block karna hai ya nahi. Manifest V3 me "
        "uski jagah <b>declarativeNetRequest</b> aaya: extension pehle se rules bana kar deta hai, "
        "browser unhe apply karta hai. Google ka kehna hai ki isse security, privacy aur performance "
        "behtar hoti hai; critics ka kehna hai ki isse ad-blockers (khaas taur par uBlock Origin) "
        "structurally kamzor ho jaate hain.", S["body"]))
    rows = [["Kab", "Kya hua", "Asar"],
            ["Jan 2022", "Naye public/unlisted MV2 extensions accept karna band", "Naya MV2 ecosystem ruk gaya"],
            ["Oct 2024", "Chrome stable me MV2 extensions disable hona shuru (uBlock Origin pehla target)", "Users ko warning + toggle mila"],
            ["31 Mar 2025", "Saare channels par MV2 default disabled", "Purane extensions band"],
            ["24 Jul 2025 (Chrome 138)", "MV2 permanently disabled - re-enable toggle hataya", "Point of no return"],
            ["Aug 2025 (Chrome 139)", "Enterprise policy ExtensionManifestV2Availability hataya", "Corporate escape hatch bhi band"],
            ["Jun 2026 (Chrome 149-150)", "Aakhri command-line workarounds hataye", "Power users ke tricks fail"],
            ["Jul 2026 (Chrome 151)", "Bache hue MV2 flags (Unsupported/Availability/Legacy) removed", "Code paths hi delete"],
            ["31 Aug 2026", "Saare MV2 extensions Web Store se removed (incl. uBlock Origin 1.74)", "MV2 officially khatam"],
            ["Aug 2026", "Microsoft Edge bhi MV2 phase-out announce karta hai (end-2026 tak)", "Chromium family me ripple effect"]]
    s.append(table(rows, [78, 240, CONTENT_W - 318]))
    s.append(caption("Table 6.1 - Manifest V2 deprecation timeline (Chrome for Developers + press reporting)."))
    s.append(Spacer(1, 4))
    s.append(Callout(
        "<b>Nuksan kya hua:</b> uBlock Origin Lite (MV3 version) ~17,000-30,000 pre-compiled rules ke saath "
        "chalti hai, par dynamic filtering, CNAME uncloaking, response-body HTML filtering aur "
        "per-request decisions nahi kar sakti - yani wahi cheezein jo full uBO ko powerful banati thi. "
        "Isliye full uBlock Origin ab sirf Firefox (aur Brave ke self-hosted build) par chalta hai. "
        "Chrome par 'same protection' ka koi exact replacement nahi hai.",
        color=colors.HexColor("#FDEDEC"), accent=RED, label="Kya khoya"))
    s.append(Paragraph("Store par aur kya badla (2010-2026)", S["h3"]))
    rows = [["Saal", "Badlav", "Analysis"],
            ["2010", "Store launch - extensions, themes, apps ek jagah", "Developer distribution ka official darwaza"],
            ["2011-2015", "Chrome Apps (packaged apps) ka daur", "Web apps native feel dene ki koshish"],
            ["2018-2020", "Chrome Apps phase-out; payments API band (2020)", "Google ne apps strategy chhodi, extensions par focus"],
            ["2020-2022", "Malware/spyware purge (500+ extensions ek baar me hataye gaye)", "Trust & safety team ka size badha"],
            ["2023-2024", "MV3 enforcement + privacy policy (limited use) strict", "Data collection par restrictions"],
            ["2025-2026", "AI extensions ka boom (~$2.3 bn segment ka estimate), VirusTotal scanning for skills", "Naya risk: prompt injection wale extensions"]]
    s.append(table(rows, [60, 250, CONTENT_W - 310]))
    s.append(caption("Table 6.2 - Web Store ka policy evolution. Sources: Chrome Web Store announcements, press reporting."))
    s.append(PageBreak())
    return s


def market():
    s = []
    s.append(SectionHead(7, "Market share: 1% se 69.6% tak", "Data, kyun jeeta, aur kitna mazboot hai", color=GREEN))
    s.append(Paragraph(
        "Nov 2026 me Chrome ka global share <b>69.63%</b> hai (StatCounter, all platforms). "
        "Desktop par 67.65%, mobile par 71.26%, tablet par 55.17%. India me ye <b>89.69%</b> hai - "
        "duniya ke sabse zyada Chrome-heavy markets me se ek. Neeche numbers aur unke peeche ka "
        "mechanics.", S["body"]))
    s.append(hbar_chart([("Chrome", 69.63), ("Safari", 16.24), ("Edge", 5.00),
                         ("Firefox", 2.48), ("Others", 2.84), ("Samsung Int.", 2.01),
                         ("Opera", 1.80)], maxv=72, color=BLUE))
    s.append(caption("Figure 7.1 - Global browser share, November 2026 (StatCounter Global Stats, page views)."))
    s.append(Spacer(1, 4))
    s.append(line_chart([("Dec 08", 1.0, 75), ("Dec 09", 5.4, 75), ("Dec 10", 14.2, 75),
                         ("Dec 11", 25.1, 75), ("May 12", 32.4, 75), ("2016*", 51.0, 75),
                         ("2018", 62.3, 75), ("Nov 26", 69.63, 75)], color=BLUE))
    s.append(caption("Figure 7.2 - Chrome ka market-share safar. *2016 = desktop user share (Net Applications); baaki StatCounter global figures."))
    s.append(Spacer(1, 4))
    rows = [["Milestone", "Kab", "Number", "Source"],
            ["Public beta", "2 Sep 2008", "~0% (Dec 2008 tak ~1%)", "StatCounter"],
            ["Firefox se aage", "Dec 2011", "25.08% vs 23.25%", "StatCounter"],
            ["IE ko overtake (pehla poora mahina)", "May 2012", "32.43% vs 32.12%", "StatCounter"],
            ["Desktop majority", "Jul 2016", "51.0%", "Net Applications"],
            ["All-platform 60%+", "2018", "62.3%", "StatCounter"],
            ["All-time high (global)", "Oct 2025", "~71.8-71.9%", "StatCounter"],
            ["Latest", "Nov 2026", "69.63%", "StatCounter"]]
    s.append(table(rows, [150, 78, 130, CONTENT_W - 358]))
    s.append(caption("Table 7.1 - Share ke milestone points. Panels alag hain, isliye numbers ko seedha compare na karein."))
    s.append(Spacer(1, 6))
    s.extend(h2("Kyun jeeta: 6 mechanics"))
    s.append(Paragraph(
        "<b>(1) Product speed.</b> 2008-2012 me Chrome visibly tez tha - startup, JS, page load. "
        "Speed ek aisi cheez hai jo user bina benchmark ke feel kar leta hai. "
        "<b>(2) Silent auto-update.</b> IE ke users saalon purane version par the; Chrome har user ko "
        "hafte me naya version de raha tha - yani features aur security dono automatically. "
        "<b>(3) Developer love.</b> DevTools, extensions, fast release cadence - developers ne "
        "Chrome ko default testing browser banaya, aur 'Chrome par kaam karta hai' ek quality "
        "standard ban gaya.", S["body"]))
    s.append(Paragraph(
        "<b>(4) Mobile distribution.</b> Android par Chrome default browser hai - aur Android "
        "duniya ke ~70%+ smartphones par hai. Ye growth ka sabse bada single factor hai; "
        "Chrome ke ~4 billion users me se zyadatar mobile se aaye. "
        "<b>(5) Default placement deals.</b> Apple (Safari me Google default search), Samsung, "
        "mobile operators - sab ke saath paid deals. Trial evidence: 2021 me ~$26.3 billion. "
        "<b>(6) Ecosystem gravity.</b> Google account sync (passwords, bookmarks, history), "
        "Workspace, YouTube - ek baar andar aaye to switch karne ka cost badhta hai.", S["body"]))
    s.append(Paragraph("Regional split (Nov 2026)", S["h3"]))
    s.append(hbar_chart([("South America", 83.19), ("Asia", 78.23), ("Africa", 76.03),
                         ("Europe", 60.36), ("North America", 56.04), ("Oceania", 51.08)],
                        maxv=90, color=GREEN, label_w=110))
    s.append(caption("Figure 7.3 - Chrome share by region. North America/Oceania me iPhone penetration se Safari strong hai."))
    s.append(Spacer(1, 4))
    s.extend(h2("India: sabse Chrome-heavy bada market"))
    s.append(Paragraph(
        "India me Nov 2026 me Chrome 89.69%, Opera 3.74%, Safari 2.70%, Edge 1.14%, UC 0.93%, "
        "Firefox 0.83% (StatCounter). India desktop par bhi Chrome 81.82% (Sep 2026) ke saath sabse "
        "aage hai. Wajah: Android ka bulk (Chrome preinstalled + default), sasta data, aur UPI/DigiLocker/"
        "Railways jaise services jo mobile web par chalte hain. Iska matlab ye bhi hai ki India me "
        "web standards par Google ka asar practically sabse zyada hai - koi bhi site jo 'Chrome par "
        "theek chalti hai', wo India ke 90% users ke liye theek chalti hai.", S["body"]))
    s.append(Callout(
        "<b>Engine share, brand share se zyada important hai:</b> Nov 2026 me Blink engine "
        "(Chrome + Edge + Samsung Internet + Opera) 78.44% traffic render karta hai, WebKit 16.24%, "
        "Gecko sirf 2.48%. Yani Chrome ka brand share 69.63% hai, par uski <b>engine</b> ka control "
        "78%+ hai - isliye web standards ki decisions par Google ka pakad market share se bhi bada hai.",
        label="Asli taakat"))
    s.append(PageBreak())
    return s
