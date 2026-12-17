# -*- coding: utf-8 -*-
"""Sections 2-4: origin, architecture, public release timeline."""
from reportlab.lib import colors
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, Spacer
from rep.components import *   # noqa
from rep.style import *        # noqa


def origin():
    s = []
    s.append(SectionHead(2, "Chrome kab bana? Janm ki kahani", "2001 ki stagnation se 2 September 2008 tak", color=BLUE))
    s.append(Paragraph(
        "Chrome ke janm ko samajhne ke liye do parallel kahaniyan dekhni padti hain: "
        "<b>web ki kahani</b> aur <b>Google ki business ki kahani</b>. 2001-2004 tak Internet "
        "Explorer 6 market par ~90%+ tha aur usme naye features aana band ho gaye the. "
        "Developers ko ganda, browser-specific code likhna padta tha, aur naye web apps (Gmail, "
        "Google Maps jaise) purane engines par atakte the. 2004 me Firefox ne hawa badli - usne "
        "tabs, extensions aur standards-compliance ko mainstream kiya - par Google ke andar ye "
        "ehsaas tha ki koi bhi browser unki speed aur scale ki zaroorat pura nahi kar raha.", S["body"]))
    s.append(Paragraph(
        "Timeline ke hisaab se Chrome ka internal kaam <b>2006</b> me shuru hua (Chromium blog ne "
        "2018 ke 10-saal wale post me khud likha ki team ne 2006 me kaam shuru kiya tha). "
        "Design philosophy simple thi: search ki tarah - content par focus, chrome (browser ka "
        "'frame') hatao. Isi liye naam bhi 'Chrome' pada: user ke content ke aas-paas ka metal "
        "frame. Open-source project ka naam <b>Chromium</b> rakha gaya - wahi metal jisse chrome "
        "plating hoti hai.", S["body"]))

    s.extend(h2("Launch ke 10 concrete facts"))
    rows = [["#", "Tathya", "Detail"],
            ["1", "Announcement", "1 September 2008 - official Google blog post + Scott McCloud ki 38-page comic"],
            ["2", "Public beta", "2 September 2008, version 0.2.149.27, sirf Windows XP/Vista"],
            ["3", "Coverage", "100+ countries, 43 languages, ek hi din me"],
            ["4", "Open source", "Usi din poora code Chromium project ke roop me BSD license par"],
            ["5", "Pehla stable", "11 December 2008, version 1.0.154.36 ('out of beta', ~100 din baad)"],
            ["6", "Core tech", "Apple ka WebKit rendering engine + Google ka naya V8 JavaScript engine"],
            ["7", "Architecture", "Har tab alag process + sandbox - ek tab hang/crash ho to browser zinda"],
            ["8", "UI", "Omnibox (address + search ek hi jagah), new tab page, koi toolbar nahi"],
            ["9", "Leak", "Comic Europe ke journalists ko jaldi chali gayi; German blogger ne 1 Sept ko scan karke daal di"],
            ["10", "Pehla saal", "Dec 2008 tak ~1% share; Chrome ne dawa kiya 10 million users 2008 ke aakhir tak"]]
    s.append(table(rows, [22, 92, CONTENT_W - 114]))
    s.append(caption("Table 2.1 - Chrome launch: verified facts (Chromium blog, Google press archive, Wikipedia release history)."))
    s.append(Spacer(1, 6))
    s.append(Callout(
        "<b>Interesting detail:</b> Chrome 1.0 ka Terms of Service ek clause ke saath aaya tha jo lagta tha "
        "ki Google ko browser se guzarne wale content par license de raha hai. CNET ne 11 December 2008 "
        "ko ise pakda, aur Google ne turant us clause ko hata diya. Pehle hi hafte me ye dikh gaya ki "
        "browser ka 'trust' issue sirf technical nahi, legal bhi hota hai.",
        color=colors.HexColor("#FDEDEC"), accent=RED, label="Pehla controversy"))
    s.append(Paragraph("Platform expansion (Windows se aage)", S["h3"]))
    rows = [["Kab", "Kya hua", "Matlab"],
            ["4 Jun 2009", "macOS aur Linux developer preview", "Chrome Windows-only se cross-platform project bana"],
            ["8 Dec 2009", "macOS/Linux beta", "Teen platform par testing"],
            ["25 May 2010", "Chrome 5.0 - pehla stable jo teeno platform par", "Multi-platform era shuru"],
            ["7 Jul 2009", "Chrome OS announce", "Browser hi operating system ban gaya (pehle Chromebooks 2011)"],
            ["7 Feb 2012", "Chrome for Android (beta, Android 4.0+)", "Mobile distribution ka asli engine"],
            ["28 Jun 2012", "Chrome for iPhone/iPad", "iOS par Safari ka WebKit engine use karna padta hai - isliye iOS Chrome aaj bhi WebKit par hai"]]
    s.append(table(rows, [66, 190, CONTENT_W - 256]))
    s.append(caption("Table 2.2 - Chrome ka platform expansion. iOS par Apple ki policy ki wajah se Blink use nahi ho sakta."))

    s.extend(h2("2008 ka landscape: Chrome kis ground par utra"))
    s.append(Paragraph(
        "Chrome ko samajhne ke liye 2008 ka competitive map dekhna zaroori hai. Us waqt IE market "
        "par tha, Firefox 'tech-savvy' logon ka choice tha, aur Safari sirf Mac par tha. Teen "
        "cheezein aisi thi jo kisi bhi competitor ke paas nahi thi: silent auto-update, "
        "multi-process tabs, aur ek naya fast JS engine.", S["body"]))
    rows = [["Browser (2008)", "Approx share", "Engine", "Update model", "Extensions", "Process model"],
            ["Internet Explorer 7/8", "~70%+", "Trident", "Windows Update / manual", "Toolbars & BHOs (unsafe)", "Single process (IE8 me loose tabs)"],
            ["Firefox 3", "~20%", "Gecko", "Prompt + manual restart", "Strong (XUL/XPCOM)", "Single process"],
            ["Safari 3", "~6-7%", "WebKit", "Software Update", "Koi nahi (2010 tak)", "Single process"],
            ["Chrome 0.2 (beta)", "~0%", "WebKit + V8", "Silent auto-update", "Koi nahi (Jan 2010 se)", "Multi-process + sandbox"]]
    s.append(table(rows, [90, 52, 62, 92, 96, CONTENT_W - 392]))
    s.append(caption("Table 2.3 - 2008 ka browser landscape (share approx; us waqt ke panels ke hisaab se ~70-75% IE)."))
    s.append(Paragraph(
        "Is table ka sabse important column 'Update model' hai. IE ke users saalon tak purane version "
        "par atke rehte the kyunki update IT departments ya Windows Update par depend karta tha. "
        "Chrome ne ye model hi badal diya: browser khud ko background me update karta hai, aur agla "
        "restart naya version chala deta hai. Security ke perspective se ye 2008 ka sabse bada "
        "innovation tha - aur yahi wajah hai ki aaj 273 fixes ek hafte me logon tak pahunch jaate hain.",
        S["body"]))
    s.extend(h2("Scott McCloud ki comic ke teen vaade - aur 2026 me unka roop"))
    s.append(Paragraph(
        "Chrome ka launch ek 38-page comic se hua tha jise Scott McCloud ne banaya. Usne teen vaade "
        "kiye: speed, simplicity aur security. Mazedaar baat ye hai ki 18 saal baad bhi Chrome ki "
        "engineering priorities wahi teen hain - bas unka technical roop badal gaya hai.", S["body"]))
    rows = [["Promise (2008)", "2008 me kaise", "2026 me kaise"],
            ["Speed", "V8 JIT engine, WebKit rendering", "V8 ke saath TurboFan/Maglev-class optimisations, prerendering, background tab throttling, 2-hafte feature delivery"],
            ["Simplicity", "Omnibox, koi toolbar nahi, ek-line install", "Side panel, reading mode, memory saver, settings redesign - complexity chhupayi jaati hai"],
            ["Security", "Sandbox + multi-process + auto-update", "Site Isolation, Safe Browsing (real-time), AI scam detection, MV3 extension sandboxing"]]
    s.append(KeepTogether([
        table(rows, [80, 172, CONTENT_W - 252]),
        caption("Table 2.4 - 2008 ke teen vaade aur 2026 ka unka implementation."),
    ]))
    s.append(Callout(
        "Wo 38-page comic aaj bhi Google Books par available hai - aur mazedaar baat ye hai ki 2008 "
        "ka wo technical blueprint 2026 me bhi ~90% sahi hai. Sandbox, multi-process, V8, omnibox - "
        "sab kuch wahi hai. Sirf layers badli hain: security ki (Site Isolation), speed ki "
        "(background throttling), aur ab AI ki (Gemini).",
        label="Kitab band karke", color=ICEBLUE))
    s.extend(h2("Kya 2008 ka design aaj bhi valid hai?"))
    s.extend(bullets([
        "<b>Haan, architecture level par.</b> Multi-process + sandbox aaj bhi Chrome ka security "
        "backbone hai - bas ab har site ka apna process hota hai (Site Isolation).",
        "<b>Haan, distribution level par.</b> Silent auto-update ka idea 2-hafte release cycle tak "
        "expand ho gaya hai. Browser ab bhi khud ko chupchaap update karta hai.",
        "<b>Nahi, interaction level par.</b> 2008 ka model tha 'user URL type karega'. 2026 ka model "
        "hai 'user intent batayega'. Isi liye omnibox ke saath ab side panel, auto browse aur skills "
        "aa gaye hain - input ka pattern badal gaya hai.",
    ]))
    s.append(Paragraph(
        "Yahi wajah hai ki Chrome ki criticism bhi 2008 wali hai: RAM, privacy, control. Jab "
        "architecture 18 saal tak same rahe, to uske trade-offs bhi same rehte hain - sirf unka "
        "scale badhta hai.", S["body"]))
    s.append(PageBreak())
    return s


def architecture():
    s = []
    s.append(SectionHead(3, "Andar se kaise kaam karta hai", "Wahi 4 design decisions jo aaj tak chal rahe hain", color=GREEN))
    s.append(Paragraph(
        "Chrome ko competitor browsers se alag banane wale chaar technical decisions the. Ye 2008 me "
        "liye gaye the aur 2026 tak architecture ka core waise hi hai - sirf unke upar security layers "
        "chadhi hain. Inko samajhna zaroori hai kyunki Chrome ki har badi criticism (RAM, extensions, "
        "privacy) inhi decisions se nikalti hai.", S["body"]))
    s.append(Paragraph("1. Multi-process + sandbox (sabse bada idea)", S["h3"]))
    s.append(architecture_diagram())
    s.append(caption("Figure 3.1 - Chrome ka process model: browser process 'gatekeeper' hai, har tab ka renderer sandbox me band."))
    s.append(Paragraph(
        "Chromium team ne 10 September 2008 ke apne security post me khud bataya tha ki unke review kiye "
        "gaye sabse serious browser vulnerabilities me se ~70% rendering engine me the. Isliye renderer ko "
        "<b>sandbox</b> me daala gaya: wo HTML parse kar sakta hai aur JavaScript chala sakta hai, par disk "
        "ya network ko direct touch nahi kar sakta - har cheez browser process se maangni padti hai. "
        "Aaj ka 'Site Isolation' (2018 se default) isi idea ka extreme version hai: har site ko apne "
        "process me daala jaata hai taaki ek site ka memory bug doosri site ka data na padh sake.",
        S["body"]))
    s.append(Paragraph("2. V8 - speed ko weapon banana", S["h3"]))
    s.append(Paragraph(
        "Chrome ke saath Google ne apna JavaScript engine V8 ship kiya, jo JS ko machine code me "
        "compile karta hai (JIT). 2008 me ye benchmark par IE aur Firefox se kaafi tez tha, aur isi "
        "wajah se Gmail, Maps, Docs jaise heavy apps browser me chalna possible lage. Aaj V8 hi "
        "Node.js, Electron aur Edge ka engine bhi hai - matlab Google ka engine duniya ke bahut bade "
        "hisse software ka base ban gaya.", S["body"]))
    s.append(Paragraph("3. Blink - WebKit chhod kar apna engine (2013)", S["h3"]))
    s.append(Paragraph(
        "April 2013 me Google ne WebKit se alag hokar apna rendering engine <b>Blink</b> banaya, jo "
        "Chrome 28 (July 2013) se stable me aaya. Wajah: Apple ke saath shared codebase par speed aur "
        "architecture decisions par matsar. Blink ke baad Chrome apni marzi se standards aur features "
        "tezi se ship kar sakta tha - aur yahi se Chrome 'de facto standard setter' ban gaya. "
        "Nov 2026 me Blink engine duniya ke <b>78.44%</b> tracked traffic ko render karta hai "
        "(Chrome + Edge + Samsung Internet + Opera milakar).", S["body"]))
    s.append(Paragraph("4. Auto-update + release train", S["h3"]))
    s.append(Paragraph(
        "Chrome pehla bada browser tha jo <b>silently auto-update</b> hota tha (2008 se). Isse do fayde "
        "hue: security patches hafton me nahi, ghanton me pahunchne lage, aur Google ko feature release "
        "ki speed par full control mila. July 2010 me formal 'release train' model aaya - har 6 hafte "
        "ek stable release, jo train chhoot gayi wo agla train pakdegi. 2021 me ye 4 hafte, aur "
        "September 2026 se 2 hafte ho gaya.", S["body"]))
    rows = [["Layer", "2008 me", "2026 me", "Kyun badla"],
            ["Renderer", "WebKit + V8, 1 process per tab", "Blink + V8, Site Isolation (per-site process)", "Spectre-type attacks, tab crash containment"],
            ["Plugin model", "NPAPI (Flash, Java) allowed", "NPAPI/Flash dono khatam (2015/2021)", "Security + mobile (Flash mobile par chala hi nahi)"],
            ["Extension model", "Koi nahi (2008)", "Manifest V3 + declarativeNetRequest", "Malicious extensions aur performance"],
            ["Update", "Silent auto-update", "Silent update + Early/Extended Stable channels", "Enterprise control + 2-week cadence"],
            ["AI", "Nahi", "Gemini in Chrome (side panel, auto browse, skills)", "Search/assistant distribution ka naya front"]]
    s.append(table(rows, [58, 118, 148, CONTENT_W - 324]))
    s.append(caption("Table 3.1 - Architecture ka evolution: skeleton 2008 ka, layers 2026 ki."))
    s.extend(h2("Chrome vs Chromium: farak kya hai"))
    s.append(Paragraph(
        "Log inhe same samajh lete hain, par ye do alag cheezein hain. Chromium open-source project "
        "hai; Chrome Google ka branded product hai jo Chromium + proprietary cheezein (codecs, "
        "auto-update infrastructure, crash reporting, Google services integration) hai. Isi "
        "Chromium se baaki browsers bhi bante hain.", S["body"]))
    rows = [["", "Chromium", "Google Chrome"],
            ["License", "BSD-style open source", "Proprietary binary (Chromium + Google layers)"],
            ["Auto-update", "Nahi (distro/build par depend)", "Silent, Google ke servers se"],
            ["Codecs", "Limited (open codecs)", "AAC/H.264 jaise licensed codecs included"],
            ["Google services", "Optional/default off", "Sync, Safe Browsing, Translate, Gemini integrated"],
            ["Crash reporting", "Nahi", "Yes (opt-in), plus field trials"],
            ["Kisne banaya", "Chromium community + Google engineers", "Google"],
            ["Kaun use karte hain", "Edge, Brave, Opera, Vivaldi, Samsung Internet, Arc, Electron"]]
    s.append(table(rows, [86, 168, CONTENT_W - 254]))
    s.append(caption("Table 3.2 - Chromium vs Chrome. Yahi wajah hai ki 'Chromium-based' browsers ka behaviour Chrome jaisa hota hai."))
    s.append(Spacer(1, 4))
    s.append(Callout(
        "<b>V8 ka long-term asar:</b> Chrome ke liye banaya gaya V8 engine 2009 me Node.js ka base bana, "
        "aur aaj Electron ke through VS Code, Slack, Discord, Teams jaise desktop apps ke andar chalta hai. "
        "Yani Chrome ka ek 'internal project' industry-wide infrastructure ban gaya - isi ko platform "
        "power kehte hain, aur yahi cheez antitrust regulators ke liye bhi important hai.",
        color=colors.HexColor("#EAF7EE"), accent=GREEN, label="Ek chhoti si baat, bada asar"))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ timeline
def timeline():
    s = []
    s.append(SectionHead(4, "Public release timeline: 2008 se 2026", "Har era ke major versions aur unke saath aaya public feature", color=RED))
    s.append(Paragraph(
        "Ye section aapke sawaal ka seedha jawab hai - <b>us din se aaj tak Chrome par publicly kya "
        "kya aaya</b>. Poori list me 1,600+ stable updates hain, isliye yahan wahi ~95 entries hain "
        "jo ya to naya platform capability laayi, ya security/privacy model badla, ya user-facing "
        "badlav kiya. Har era ke end me ek 'analysis' note hai jo batata hai ki us daur ka asar "
        "market par kya pada.", S["body"]))
    s.append(Callout(
        "<b>Version numbering ka matlab:</b> Chrome 159.0.8154.58 me 159 = major milestone, 8154 = "
        "build (branch point), 58 = patch. Security patch me sirf aakhri number badalta hai. "
        "Chaar channels hain: Canary (roz), Dev (hafte me), Beta (2-4 hafte), Stable (ab 2 hafte), "
        "plus Enterprise ke liye Extended Stable (8 hafte).",
        label="Padhne se pehle", color=ICEBLUE))

    # ---------------- era A
    s.extend(h2("Era A - 2008-2010: beta se stable, extensions ka beej"))
    rows = [["Tarikh", "Ver", "Kya publicly aaya", "Kyun important"],
            ["Sep 2008", "0.2", "Windows beta; multi-process tabs, V8, omnibox, incognito, new tab page", "Chrome + Chromium ka janm, ek hi din me open source"],
            ["Oct 2008", "0.3", "Plugin performance, spell-check, proxy fixes", "Beta hardening - pehle mahine ke crashes"],
            ["Nov 2008", "0.4", "Bookmark manager (import/export), privacy settings tab, popup blocker UI", "'Real browser' banne ke basics"],
            ["Dec 2008", "1.0", "Pehla stable (1.0.154.36), auto-update, crash reporting", "~100 din me beta se stable; 1% share"],
            ["Jun 2009", "Dev", "macOS + Linux developer preview; JS engine 30%+ tez", "Cross-platform shuruaat"],
            ["Jan 2010", "4.0", "Extensions + bookmark sync + DevTools improvements", "Chrome ek platform ban gaya - Web Store ki neev"],
            ["May 2010", "5.0", "Teeno platform par pehla stable; geolocation, App Cache, HTML5 basics", "Multi-platform stable"],
            ["Jul 2010", "-", "6-week release train announce; Chromium Security Reward payouts badhe", "Speed of shipping = competitive weapon"],
            ["Sep 2010", "6.0", "Naya UI (tab bar simplification), Autofill, sync extensions", "UI identity settle hui"],
            ["Dec 2010", "8.0 + Web Store", "Built-in PDF viewer, sandboxed Flash, Chrome Web Store launch", "Store = ecosystem ka official darwaza"],
            ["Feb 2011", "9.0", "WebGL on by default, Chrome Instant", "3D web (WebGL) mainstream"]]
    s.append(table(rows, [54, 50, 228, CONTENT_W - 332]))
    s.append(caption("Table 4.1 - Era A. Sources: Chrome Releases blog, Chromium wiki version history."))
    s.append(Paragraph(
        "<b>Era A ka analysis:</b> Is daur ka asli product browser nahi, <b>credibility</b> thi. "
        "Chrome ne 2 saal me Windows-only beta se teen-platform stable tak ka safar kiya aur 1% se "
        "~14% share (Dec 2010) tak pahuncha. Sabse strategic move 2010 ka Web Store tha - usne "
        "developers ko Chrome ke liye banane ki wajah di, aur browser ko ek platform me badal diya.",
        S["body"]))

    # ---------------- era B
    s.extend(h2("Era B - 2011 se 2013: speed war, mobile, aur Blink"))
    rows = [["Tarikh", "Ver", "Kya publicly aaya", "Kyun important"],
            ["2011", "10-16", "Sandboxed Flash, Crankshaft JIT, Native Client, Web Audio, speech input, multi-profile sync", "Chrome 25% share cross karke Firefox se aage (Dec 2011)"],
            ["Feb 2012", "17", "Prerendering (pages pehle se load), malware download protection", "Speed + Safe Browsing ka expansion"],
            ["Feb 2012", "Android", "Chrome for Android beta (Android 4.0+)", "Mobile distribution ka engine"],
            ["Mar 2012", "18", "GPU-accelerated Canvas 2D", "Game/graphics web apps"],
            ["May 2012", "19", "Tab sync; StatCounter: Chrome ne IE ko overtake kiya", "Pehla mahina jisme Chrome #1 (32.43% vs 32.12%)"],
            ["Jun 2012", "iOS", "Chrome for iPhone/iPad (WebKit based)", "iOS par Apple ki engine policy"],
            ["Jul 2012", "21", "getUserMedia (camera/mic), HiDPI support", "WebRTC ki neev, retina screens"],
            ["Nov 2012", "23", "GPU video decoding", "Battery life - laptops par playback"],
            ["Feb 2013", "25", "Web Speech API, sandboxed extension packing", "Voice + extension security"],
            ["Apr-Jul 2013", "28", "Blink engine (WebKit fork) stable me", "Chrome apna standard setter ban gaya"],
            ["Nov 2013", "31", "Portable Native Client (PNaCl)", "C/C++ code browser me (baad me 2021 me hataya)"]]
    s.append(table(rows, [58, 50, 226, CONTENT_W - 334]))
    s.append(caption("Table 4.2 - Era B. Blink ka fork April 2013 me announce hua, Chrome 28 se ship hua."))
    s.append(Paragraph(
        "<b>Era B ka analysis:</b> 2012-13 me do cheezein ek saath hui - Chrome ne desktop par IE ko "
        "harraya <i>aur</i> mobile par apna distribution bana liya. Blink fork ka long-term asar ye "
        "hua ki Chrome feature velocity Microsoft/Apple se alag ho gayi; aaj isi wajah se web "
        "standards par Google ka control bada hai.", S["body"]))

    # ---------------- era C
    s.extend(h2("Era C - 2014 se 2018: security-first, HTTPS, aur redesign"))
    rows = [["Tarikh", "Ver", "Kya publicly aaya", "Kyun important"],
            ["Jan 2014", "32", "Tab indicators (audio/video cast), supervised users", "Tab management ka basic layer"],
            ["Aug 2014", "37", "64-bit Windows stable + DirectWrite fonts", "Memory + font rendering"],
            ["Nov 2014", "39", "64-bit macOS", "Apple Silicon se pehle ka step"],
            ["Apr 2015", "42", "NPAPI plugins (Java, Silverlight) off by default", "Plugin-era ka ant shuru"],
            ["Sep 2015", "45", "NPAPI support poora hataya, memory improvements", "Security surface chhota hua"],
            ["Mar 2016", "49", "Windows XP/Vista ka last supported version", "Purane OS chhode"],
            ["Apr 2016", "50", "50th milestone", "Speed of shipping ka proof"],
            ["Dec 2016", "55", "HTML5 by default (Flash sirf allow-list par), V8 perf", "Flash ka de facto ant"],
            ["Jan 2017", "56", "'Not secure' warning HTTP password/CC fields par", "HTTPS adoption ka pressure"],
            ["Jun 2017", "59", "Headless Chrome (automation, testing)", "DevOps/automation industry"],
            ["Dec 2017", "63", "Site Isolation (experimental) + TLS 1.3 draft", "Spectre/Meltdown ki taiyari"],
            ["May 2018", "67", "Site Isolation desktop par by default", "Har site ka alag process - security milestone"],
            ["Jul 2018", "68", "Har HTTP site par 'Not secure' tag", "Web ko HTTPS par shift kar diya"],
            ["Sep 2018", "69", "10 saal + naya Material UI: rounded tabs, omnibox changes, password generator", "Sabse visible redesign"],
            ["Dec 2018", "71", "Abusive sites par ad filtering (Better Ads)", "Ad-blocking ka control Google ke haath me"]]
    s.append(table(rows, [56, 42, 244, CONTENT_W - 342]))
    s.append(caption("Table 4.3 - Era C. HTTPS penetration 2014 ke ~40% se 2020 me 90%+ hue - isme Chrome ki 'Not secure' UI ka bada role tha."))
    s.append(Paragraph(
        "<b>Era C ka analysis:</b> Is daur me Chrome ne 'fast browser' se 'secure platform' ki taraf "
        "identity shift ki. Site Isolation (2018) aaj bhi Chrome ki sabse badi architectural "
        "security feature hai. Doosri taraf, 2018 ke redesign aur ad-filtering ne ye bhi dikhaya ki "
        "Chrome ab sirf browser nahi, web economy ka regulator jaisa actor hai.", S["body"]))

    # ---------------- era D
    s.extend(h2("Era D - 2019 se 2022: platform, performance aur Manifest V3"))
    rows = [["Tarikh", "Ver", "Kya publicly aaya", "Kyun important"],
            ["Mar 2019", "73", "macOS Dark Mode, desktop PWA install", "Web apps native jaise"],
            ["Jul 2019", "76", "Flash default blocked; PWA 'install' UX", "Flash ka official end"],
            ["Oct 2019", "78", "DNS-over-HTTPS trial", "Privacy (DNS) ka pehla bada step"],
            ["Dec 2019", "79", "Password breach alerts, WebXR, tab freezing", "Safety + AR/VR"],
            ["Feb 2020", "80", "SameSite cookie default (Lax), mixed content block", "Developers ke liye sabse disruptive change"],
            ["2020", "(82)", "<b>Chrome 82 skip</b> - COVID-19 ke karan schedule reorganise hua", "Sirf ek major version jo kabhi ship nahi hua"],
            ["May 2020", "83", "Redesigned settings, form controls refresh, DoH rollout", "UI modernisation"],
            ["Aug 2020", "85", "Tab groups", "Power users ka favourite feature"],
            ["Nov 2020", "87", "Startup 25% faster, background tab throttling, occluded tabs", "Battery/RAM par bada sudhaar"],
            ["Jan 2021", "88", "Flash support removed; Manifest V3 available; FTP removed", "Do era ek saath band"],
            ["Sep 2021", "94", "4-week release cycle + Extended Stable (8 hafte)", "Cadence ka pehla bada shift"],
            ["Mar 2022", "100", "100th milestone", "Symbolic - aur share 65%+"],
            ["Dec 2022", "108", "Memory Saver + Energy Saver", "RAM/battery ki sabse purani shikayat ka jawab"]]
    s.append(table(rows, [56, 42, 244, CONTENT_W - 342]))
    s.append(caption("Table 4.4 - Era D. Manifest V3 ka announcement 2018-19 me hua, ship 2021 se, enforcement 2024-26 me."))
    s.append(Paragraph(
        "<b>Era D ka analysis:</b> 2019-2022 Chrome ka 'maintenance + monetisation control' ka daur "
        "tha. Platform mature ho chuka tha, isliye Google ne do cheezein ki: performance/UX par "
        "invest (Memory Saver, tab groups) aur control tighten kiya (Manifest V3, SameSite). "
        "MV3 ka faisla aaj tak Chrome ki sabse controversial decision hai - Section 6 me detail hai.",
        S["body"]))

    # ---------------- era E
    s.extend(h2("Era E - 2023 se 2026: AI browser, MV2 ka ant, 2-week cycle"))
    rows = [["Tarikh", "Ver", "Kya publicly aaya", "Kyun important"],
            ["Feb 2023", "110", "Memory Saver/Energy Saver broad rollout", "Purane laptops par Chrome usable"],
            ["2023", "112-120", "Privacy Sandbox APIs (Topics, Protected Audience) rollout shuru, passkeys", "Third-party cookie ka replacement plan"],
            ["Feb 2024", "122", "'Help me write', tab organiser, AI theme generator", "Chrome me pehle generative AI features"],
            ["Oct 2024", "130", "Manifest V2 extensions disable hona shuru (uBlock Origin pehla target)", "Ad-blocking controversy peak"],
            ["Apr 2025", "-", "Google ne third-party cookie deprecation plan rok diya (Privacy Sandbox pivot)", "Regulatory + industry pressure"],
            ["21 May 2025", "138 era", "<b>Gemini in Chrome</b> rollout shuru - US, AI Pro/Ultra, Windows/macOS, English", "Browser me AI assistant = naya chapter"],
            ["24 Jul 2025", "138", "Manifest V2 sab users ke liye permanently disabled (toggle hataya)", "MV3 enforcement ka point of no return"],
            ["Aug 2025", "139", "ExtensionManifestV2Availability policy hataya (enterprise escape khatam)", "Enterprise ko bhi migration force"],
            ["Dec 2025", "143", "Gemini multi-tab context (10 tabs), Workspace users ke liye rollout", "AI ab tabs ke across kaam karta hai"],
            ["Jan 2026", "144 + Gemini 3", "Gemini 3 base, side panel, Nano Banana image editing, 'auto browse' preview, UCP support announce", "Agentic browsing ka public preview"],
            ["Jun 2026", "149-150", "Gemini in Chrome 118 aur countries me; Gemini Spark integration; auto browse; MV2 ka aakhri flag workaround hataya", "Global expansion + legacy ka ant + agent pipeline"],
            ["Jul 2026", "151", "UK + 14 countries; file upload/generation; AI scam blocking", "AI + security ka mix"],
            ["31 Aug 2026", "Web Store", "Bache hue saare Manifest V2 extensions (incl. uBlock Origin) store se hataye", "MV2 chapter officially closed"],
            ["Sep 2026", "153", "<b>2-week release cycle live</b>", "Cadence history ka sabse tez point"],
            ["Sep-Nov 2026", "154-156", "Gemini se virtual try-on; AI quizzes (page/PDF/YouTube se); Android background auto browse + live notification; iOS par voice conversations", "AI shopping, study aur workflow"],
            ["Dec 2026", "158-159", "<b>Aaj ka stable (159):</b> 273 fixes (6 critical), LLM-based scam detection screenshot ke saath, Password Manager credentials AI Mode ke saath share; 158 me 229 fixes", "AI + security ek saath; patch volume ka naya normal"],
            ["5 Jan 2027", "160", "Next stable (9 Dec 2026 se Early Stable rollout)", "Naya 2-week rhythm"]]
    s.append(table(rows, [56, 58, 234, CONTENT_W - 348]))
    s.append(caption("Table 4.5 - Era E. Sources: Chrome Enterprise release notes, Google blog, Chrome Releases, MV2 deprecation timeline."))
    s.append(Paragraph(
        "<b>Era E ka analysis:</b> 2023-26 me Chrome teen cheezon par ek saath chala: (1) purani "
        "technical debt ka safaya (MV2, NPAPI/Flash jaise legacy), (2) performance/RAM par "
        "continuous kaam, aur (3) AI ko browser ka default layer banana. Sabse bada structural "
        "badlav ye hai ki browser ab <b>agent</b> ban raha hai - aapke tabs padh sakta hai, form "
        "bhar sakta hai, shopping kar sakta hai. Isse 'browser = viewer' wala mental model badal "
        "raha hai, aur naye risks (prompt injection, consent, data sharing) bhi aa rahe hain.",
        S["body"]))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ cadence
def cadence():
    s = []
    s.append(SectionHead(5, "Numbers: kitna, kitni tezi se", "Release cadence aur volume ka analysis", color=YELLOW))
    s.append(Paragraph(
        "Chrome ki asli insight uske numbers me hai. 2008 se 2026 ke beech Google ne 159 major "
        "versions ship kiye - average ~8.4 per saal, lekin distribution bahut uneven hai. Neeche "
        "cadence eras aur volume ka breakdown hai.", S["body"]))
    s.append(StatRow([("159", "major versions (v1 to v159)"),
                      ("~1,616", "stable update posts (Chrome Releases)"),
                      ("4 + 2", "channels + enterprise Extended Stable"),
                      ("8", "platforms - desktop, mobile, cloud (incl. ChromeOS/Flex)")],
                     accent=YELLOW))
    s.append(Spacer(1, 12))
    rows = [["Era", "Cadence", "Pehla milestone", "Effect"],
            ["2008-2010", "Irregular (2-4 per year)", "Chrome 1 - 11 Dec 2008", "Beta se stable, phir 6-week model ki taiyari"],
            ["2010-2021", "~6 hafte (stable train)", "22 Jul 2010 announcement", "Saal me ~8-9 major versions; predictable shipping"],
            ["2021-2026", "4 hafte", "Chrome 94 - 21 Sep 2021", "Saal me ~12-13 versions; Extended Stable 8 hafte"],
            ["2026+", "2 hafte", "Chrome 153 - Sep 2026", "Saal me ~26 versions; enterprise testing window chhota"]]
    s.append(table(rows, [62, 108, 132, CONTENT_W - 302]))
    s.append(caption("Table 5.1 - Chrome release cadence ka evolution (Chromium release calendar + Chrome Releases blog)."))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "2-week cycle ka matlab: agar 2027 ke aakhir tak cadence chalta raha, to Chrome ~185-190 "
        "milestone tak pahunch sakta hai. Ye developers ke liye do cheezein laata hai - naye web "
        "features jaldi (achha), aur regression/test churn zyada (bura). Isi liye Chrome ne "
        "<b>Early Stable</b> (chhote % users par pehle) aur <b>Extended Stable</b> (8-hafte cycle "
        "enterprise ke liye) jaise safeties banaye rakhe hain.", S["body"]))
    s.append(Paragraph("Security patch volume - ek reality check", S["h3"]))
    s.append(Paragraph(
        "Chrome ki har release me bade number me security fixes aate hain, aur 2026 me ye number "
        "badhta dikh raha hai: Chrome 158 (1 Dec 2026) me 229 fixes, Chrome 159 (8 Dec 2026) me "
        "273 fixes - jinme 6 critical (ANGLE, Dawn, WebAudio, ShapeDetection me memory bugs). "
        "Iska matlab ye nahi ki Chrome 'kamzor' ho gaya; iska matlab hai ki bug bounty + fuzzing + "
        "AI-assisted code review ne finding rate badha diya hai. Chrome ne critical bugs ke liye "
        "reward $10,000 tak rakha hai.", S["body"]))
    s.append(Callout(
        "<b>Practical takeaway:</b> 2-week cycle me aapka browser average 14 din purana hota hai. "
        "Agar aap 'Help > About Google Chrome' se update nahi karte, to aap actively 200+ known "
        "fixes ke bina chal rahe ho. Settings me 'Update automatically' on rakhein aur hafte me "
        "ek baar browser restart karein.",
        label="Aapke liye", color=colors.HexColor("#EAF7EE"), accent=GREEN))
    s.append(PageBreak())
    return s
