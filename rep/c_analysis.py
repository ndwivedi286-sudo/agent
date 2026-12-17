# -*- coding: utf-8 -*-
"""Sections 8-13: business model, criticism & regulation, AI era, outlook, takeaways, glossary."""
from reportlab.lib import colors
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, Spacer
from rep.components import *   # noqa
from rep.style import *        # noqa


def business():
    s = []
    s.append(SectionHead(8, "Paisa kahan se aata hai", "Chrome free hai - aur isi liye uska business model sabse important sawaal hai", color=YELLOW))
    s.append(Paragraph(
        "Chrome kabhi subscription nahi tha aur na hi usme ads bechte hain. Uska revenue indirect "
        "hai: Chrome duniya ka sabse bada <b>search entry point</b> hai. Har baar jab aap address bar "
        "me kuch type karte hain, wo Google Search par jaata hai - aur Google Search ads se kamata hai. "
        "Isi liye Google ne distribution ke liye billions kharch kiye.", S["body"]))
    rows = [["Lever", "Kaise kaam karta hai", "Number / example"],
            ["Default search", "Chrome ka omnibox Google Search par jaata hai; Chrome me default search badla ja sakta hai par zyadatar users nahi badalte", "Google ki search revenue ka core"],
            ["Paid placement deals", "Apple, Samsung, operators ko default placement ke liye payment", "~$26.3 bn (2021, US trial evidence)"],
            ["Android bundling", "Chrome Android par preinstalled + default; Google Play ecosystem ka hissa", "Android ~70%+ smartphones"],
            ["Google account sync", "Bookmarks, passwords, history, tabs, payments", "Switching cost + engagement data"],
            ["Enterprise & schools", "Chrome Browser Core/Premium + management policies", "SaaS-style per-seat revenue"],
            ["AI subscription pull", "Gemini in Chrome = Google AI Pro/Ultra ka selling point", "$19.99 / $249.99 per month plans"]]
    s.append(table(rows, [92, 250, CONTENT_W - 342]))
    s.append(caption("Table 8.1 - Chrome ka monetisation map. Browser free, monetisation search + subscription + enterprise."))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "Isi structure ki wajah se antitrust case ka centre Chrome ban gaya. Court ne paaya ki Google "
        "ne exclusive default deals se search distribution ko foreclose kiya. Judge Mehta ne Sept 2025 "
        "me Chrome divestiture <i>nahi</i> order ki - unka tark tha ki Chrome 'standalone business' "
        "ki tarah nahi chalta, Google ke infrastructure par depend karta hai, aur force-sale se product "
        "degradation ka risk hai. Unke shabdon me: \"there would be nothing 'natural' about a Chrome "
        "divestiture... it would be incredibly messy and highly risky.\"", S["body"]))
    s.append(Callout(
        "<b>Strategic insight:</b> Chrome Google ke liye do tarah ka asset hai - (1) revenue funnel "
        "(search), aur (2) <b>standards power</b> (Blink, V8, extension APIs, ab AI features). Doosra "
        "asset financial numbers me nahi dikhta, par long-term me zyada valuable hai. Isi wajah se "
        "divestiture ka threat Google ke liye itna serious tha - browser bikne se revenue funnel to "
        "jaata hi, platform control bhi jaata.",
        label="Analysis"))
    s.extend(h2("Flywheel: browser free kyun hai"))
    s.append(KeepTogether([
        flywheel(),
        caption("Figure 8.1 - Chrome ka revenue flywheel: distribution par kharch, users, search, ads, aur wapas distribution me invest."),
    ]))
    s.append(Paragraph(
        "Loop ka har hissa doosre ko feed karta hai - isliye browser 'free' hai. Antitrust case ka "
        "saar bhi yahi hai: court ne paaya ki is loop ke distribution hisse me exclusive deals se "
        "entry rok di gayi.", S["body"]))
    s.extend(h2("Browser economics: Chrome vs baaki"))
    rows = [["Browser", "Owner", "Paisa kahan se", "Default search", "Key business risk"],
            ["Chrome", "Google", "Search ads, enterprise, AI subscriptions", "Google", "Antitrust remedies, AI se search volume shift"],
            ["Edge", "Microsoft", "Bing ads, Microsoft 365/Windows bundling", "Bing", "Windows ke bahar penetration kam"],
            ["Safari", "Apple", "Hardware + Google se default-search payment (reported ~$20 bn/yr)", "Google (paid)", "Deal par restriction = direct revenue hit"],
            ["Firefox", "Mozilla", "Google default deal + donations", "Google (paid)", "Ek hi revenue source par dependence"],
            ["Brave", "Brave Software", "Ads (BAT), subscriptions, Brave Search", "Brave", "Scale chhota, awareness kam"],
            ["Opera", "Opera Ltd.", "Search deals + ads + gaming browsers", "Google (paid)", "Niche positioning"]]
    s.append(table(rows, [52, 64, 176, 66, CONTENT_W - 358]))
    s.append(caption("Table 8.2 - Browser economics ka comparison. Apple ka Google deal figure trial reporting se hai, official confirmation nahi."))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "Is table se ek baat clear hoti hai: duniya ke paanch bade browsers me se teen (Chrome, Safari, "
        "Firefox, aur kuch had tak Opera) apni revenue ka bada hissa <b>Google Search</b> se paate hain - "
        "ya to apne search se, ya Google se default placement ki payment se. Yani Chrome ka dominance "
        "sirf ek browser ka dominance nahi, poore browser market ka <b>financial arrangement</b> hai. "
        "Isi wajah se DOJ ne default payments ko case ka centre banaya, aur isi wajah se Apple ke saath "
        "deal par restriction Google ke saath-saath Apple ke liye bhi badi baat hai.", S["body"]))
    s.append(PageBreak())
    return s


def criticism():
    s = []
    s.append(SectionHead(9, "Criticism, controversies aur regulation", "RAM se lekar antitrust tak - 6 badi shikayatein aur unka status", color=RED))
    s.append(Paragraph(
        "Kisi bhi 18-saal purane product par shikayatein aayengi. Yahan wahi 6 issues hain jo baar-baar "
        "repeat hote hain, har ek ke saath 'aaj ki sthiti'.", S["body"]))
    rows = [["Issue", "Shikayat", "Aaj ki sthiti (Dec 2026)"],
            ["RAM/memory", "Chrome bahut RAM khaata hai, fan chalta hai, laptop slow", "Memory Saver (2022-23) + occluded-tab freezing + background throttling se sudhar hua; phir bhi sabse zyada tabs wale users ke liye issue rehta hai"],
            ["Privacy", "Google ka browser + Google ka ad business = conflict of interest", "Privacy Sandbox aaya, par Apr 2025 me Google ne third-party cookie deprecation rok di; topic-based targeting bacha hua hai"],
            ["Ad-blocking (MV3)", "declarativeNetRequest se ad-blockers kamzor", "MV2 Aug 2026 me poori tarah khatam; full uBlock Origin sirf Firefox/Brave par"],
            ["Monopoly", "Default deals se competition band", "Aug 2024 liability, Sep 2025 remedies (no divestiture), Dec 2025 final judgment, 2026 appeal DC Circuit me"],
            ["Extensions security", "Malicious extensions data chura rahe hain", "2024-26 me ~8.8 mn users affected; review + VirusTotal scanning + MV3 permissions tighten kiye gaye"],
            ["AI risk", "Auto browse aapke accounts me kaam kar sakta hai", "Consent prompts, enterprise policies (GeminiActOnWebSettings), buy/post jaise actions par explicit confirmation"]]
    s.append(table(rows, [72, 148, CONTENT_W - 220]))
    s.append(caption("Table 9.1 - Chrome ke 6 bade criticism aur unka current status."))
    s.append(Spacer(1, 6))
    s.extend(h2("Antitrust case: poora chronology"))
    rows = [["Tarikh", "Event", "Matlab"],
            ["5 Aug 2024", "Judge Amit Mehta ki 277-page ruling - Google ne Sherman Act Section 2 toda", "Search distribution me illegal monopoly"],
            ["Mar 2025", "DOJ ka revised remedy proposal - Chrome divestiture + default payments ban", "Sabse aggressive demand"],
            ["Apr-May 2025", "Remedies trial", "Dono sides ke expert economics"],
            ["2 Sep 2025", "230-page remedies ruling - divestiture reject, behavioral remedies", "Chrome Google ke paas raha"],
            ["5 Dec 2025", "Final judgment (6-saal enforcement; 180 din me implement)", "Data sharing + syndication + exclusive deals ban"],
            ["16 Jan 2026", "Google ne appeal file ki (DC Circuit, No. 25-05016)", "Liability challenge"],
            ["3 Feb 2026", "DOJ + 38 states ka cross-appeal (Chrome sale phir se maanga)", "Structural relief zinda raha"],
            ["May 2026", "Court ne data-sharing par stay dene se mana kiya; Google ka 111-page opening brief", "Remedies implement ho rahi hain"],
            ["Oct 2026", "Government ka final reply brief", "Briefing complete"],
            ["2027-28 (expected)", "Oral argument + DC Circuit decision (Supreme Court tak ja sakta hai)", "Chrome ka future formally open"]]
    s.append(table(rows, [72, 250, CONTENT_W - 322]))
    s.append(caption("Table 9.2 - US v. Google (search) ka Chrome-relevant chronology (court filings + press)."))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "Analysts ka consensus: appellate stage par divestiture ki probability <b>kam</b> hai, kyunki "
        "district court ne multiple grounds par reject kiya aur appellate courts remedy design me trial "
        "judge ko deference dete hain. Zyada realistic outcome: behavioral remedies thodi aur tight "
        "hona - khaas taur par non-exclusive default placement ke liye bhi payment par restrictions, "
        "aur data-sharing/syndication ke terms. Lekin ye 'low probability' zero nahi hai, aur DC Circuit "
        "Mehta ko instructions de sakta hai ki wo Chrome ke role ko phir se dekhe.", S["body"]))
    s.append(Paragraph("EU aur baaki duniya", S["h3"]))
    s.append(Paragraph(
        "Europe me Digital Markets Act (DMA) ke tehat Chrome 'gatekeeper' product hai: Android par "
        "browser choice screens, Chrome ko default se hatane ki suvidha, aur rival search engines ke "
        "liye fair access. 2025-26 me Google ne EU flows badle. India me abhi tak Chrome par koi "
        "structural action nahi hai, par CCI ke Android order (2022) ka asar Play/Chrome distribution "
        "par padta hai.", S["body"]))
    rows = [["Jurisdiction", "Kya hua", "Chrome par asar"],
            ["United States (DOJ + 38 states)", "Aug 2024 liability; Sep 2025 remedies; Dec 2025 final judgment; 2026 appeal", "Divestiture nahi, par exclusive deals ban + data sharing + 6 saal supervision"],
            ["European Union (DMA)", "Chrome 'gatekeeper' classify (2024); choice screens, uninstall defaults", "EU me onboarding flows badle; rival search ko fair access"],
            ["UK (CMA)", "Privacy Sandbox par monitoring/commitments", "Cookie plan par regulatory brake"],
            ["India (CCI)", "Android/Play order (2022), Chrome par direct case nahi", "Distribution practices par indirect pressure"]]
    s.append(table(rows, [104, 210, CONTENT_W - 314]))
    s.append(caption("Table 9.3 - Regulatory map, Dec 2026."))
    s.extend(h2("Privacy Sandbox: U-turn ki kahani"))
    s.append(Paragraph(
        "2020 me Google ne announce kiya tha ki wo third-party cookies ko 2 saal me hata dega aur "
        "unki jagah 'Privacy Sandbox' APIs (Topics, Protected Audience, Attribution Reporting) dega. "
        "Plan baar-baar slip hua - UK CMA ke commitments, ad industry ki resistance, aur publishers "
        "ki revenue concerns ki wajah se. April 2025 me Google ne formally kaha ki wo third-party "
        "cookies ko deprecate <b>nahi</b> karega; ab user ke paas choice rahegi aur Privacy Sandbox "
        "ek optional layer ban kar reh gaya. Practical matlab: Chrome me aaj bhi third-party cookies "
        "kaam karti hain - yani 5 saal ka plan, zero structural change.", S["body"]))
    s.append(Paragraph("Security: numbers ka matlab", S["h3"]))
    s.append(Paragraph(
        "Chrome ki security model ka core do cheezein hain - <b>sandbox</b> (blast radius chhota) "
        "aur <b>speed of patching</b>. Chrome ne critical bugs ke liye $10,000 tak reward rakha hai "
        "aur fuzzing + AI-assisted review se finding rate badha hai. Dec 2026 ke do releases me hi "
        "502 fixes aaye (229 + 273) - 6 critical sirf Chrome 159 me. Ye numbers darane wale lagte "
        "hain, par asal me healthy process ka signal hain: bugs mil rahe hain, patch ho rahe hain, "
        "aur 2-hafte cycle me user tak pahunch rahe hain. Khatra tab hota hai jab aap update nahi "
        "karte - kyunki exploit public ho chuke fix ka intezaar karte hain.", S["body"]))
    s.append(PageBreak())
    return s


def ai_era():
    s = []
    s.append(SectionHead(10, "AI era: 2025-2026 ka deep dive", "Browser se agent tak - sabse naya aur sabse consequential chapter", color=BLUE))
    s.append(Paragraph(
        "Agar 2008-2020 Chrome ka daur 'web ko tez aur secure karna' tha, to 2025-2026 ka daur "
        "'web ko AI se operate karana' hai. Ye sirf ek feature nahi - ye browser ke business model, "
        "security model aur user ke control ke model teeno ko badal raha hai.", S["body"]))
    rows = [["Kab", "Kya aaya", "Detail"],
            ["20-21 May 2025", "Gemini in Chrome announce + rollout", "US, AI Pro/Ultra, Windows/macOS, English; page summarise/clarify; Gemini Live voice"],
            ["Dec 2025 (v143)", "Multi-tab context", "Gemini ek saath 10 tabs dekh sakta hai; Workspace users ke liye rollout"],
            ["28 Jan 2026", "Gemini 3 base + side panel + Nano Banana", "Har tab me side panel assistant; image ko wahin edit karo"],
            ["Jan-Mar 2026 (v144-147)", "'auto browse' (agentic)", "Multi-step kaam khud kare - flights, forms, bills, tax docs; AI Pro/Ultra US se enterprise tak"],
            ["Jun 2026 (v149-150)", "Global expansion + Gemini Spark", "118 aur countries; Spark agent Chrome session me autonomous actions le sakta hai"],
            ["Jul 2026 (v151)", "UK + 14 countries; file upload/generation", "Docs/Sheets/PDF generate; AI-based scam blocking"],
            ["Sep-Nov 2026", "v154-156: try-on, quizzes, background tasks", "Shopping + study + Android par live notification se task status"],
            ["Dec 2026 (v159)", "Security + AI convergence", "LLM scam detection screenshot context ke saath; Password Manager credentials AI Mode ke saath (consent + biometric)"],
            ["10 Dec 2026", "'Skills' update", "Skills me reference files, chat se skill banao, auto-apply; save se pehle VirusTotal scan"]]
    s.append(table(rows, [86, 118, CONTENT_W - 224]))
    s.append(caption("Table 10.1 - Gemini in Chrome ka rollout timeline (Google blog + Chrome Enterprise release notes)."))
    s.append(Spacer(1, 6))
    s.extend(h2("Kya fundamentally badal raha hai"))
    s.extend(bullets([
        "<b>Input model:</b> pehle user URL type karta tha, ab user <i>intent</i> batata hai. "
        "Browser ko decide karna padta hai ki kaunsa tab/page relevant hai - yani context gathering "
        "browser ka default kaam ban gaya.",
        "<b>Trust model:</b> pehle risk tha 'galat site' - ab risk hai 'galat instruction'. "
        "Prompt injection (kisi page par chhupa hua text jo AI ko instruction de de) agentic browsing "
        "ka structural problem hai. Isliye Chrome buy/post/send jaise actions par explicit confirmation "
        "maangta hai aur 'auto browse' par alag policies deta hai.",
        "<b>Commerce:</b> Google ne Universal Commerce Protocol (UCP) announce kiya - Shopify, Etsy, "
        "Wayfair, Target jaise partners ke saath ek open standard jisme agent aapke liye cart tak "
        "bhar sakta hai. Yani browser ab transaction layer bhi ban raha hai.",
        "<b>Enterprise IT:</b> naye policies ka poora family ban gaya - GeminiSettings, "
        "GenAiDefaultSettings, GeminiActOnWebSettings (+ allowed/blocked URLs), GeminiSparkSettings, "
        "GeminiChromeFileUploadSettings, ChromeSuggestionsSettings. Compliance teams ke liye ye naya "
        "governance surface hai.",
    ]))
    s.append(Callout(
        "<b>Sabse important line:</b> Chrome ka AI push search ke liye defensive hai. Agar log answers "
        "seedhe AI se lene lage, to 'browser -> search box -> ads' wala funnel kamzor hota hai. "
        "Chrome me Gemini daal kar Google wahi funnel apne control me rakhta hai - chahe user search "
        "kare ya AI se poochhe. Ye business ka wahi hisaab hai jo 2008 me tha: apna distribution "
        "channel khud ke haath me rakho.",
        label="Strategic read"))
    s.extend(h2("AI feature inventory (Dec 2026 tak jo publicly live hai)"))
    rows = [["Feature", "Kya karta hai", "Availability (Dec 2026)"],
            ["Side panel assistant", "Kisi bhi tab me Gemini - samjhao, summarize, compare", "Desktop: US, UK + 100+ countries; Android/iOS rollout"],
            ["Gemini Live (voice)", "Page ke baare me bol kar poochho", "Desktop + iOS (real-time voice)"],
            ["Multi-tab context", "Ek saath 10 tabs padh kar jawab", "Chrome 143 se; Workspace users included"],
            ["Nano Banana image editing", "Tab ke andar image transform (prompt se)", "Gemini in Chrome users"],
            ["Auto browse (agentic)", "Multi-step kaam: flights, forms, bills, tax docs, shopping", "US preview (AI Pro/Ultra), enterprise (policies ke saath), India eligible desktop/Android"],
            ["Gemini Spark", "Autonomous agent jo active Chrome session me kaam karta hai", "Chrome 150 se (opt-in, policy-controlled)"],
            ["Skills", "Repeat tasks ke liye reusable instructions + reference files; auto-apply", "Desktop, all regions (Dec 2026 update); VirusTotal scanned"],
            ["Quizzes / study mode", "Page, PDF, slide, YouTube video se interactive quiz", "Chrome 156+, limited countries"],
            ["File upload / generation", "Gemini me file do, ya Docs/Sheets/PDF generate karo", "Chrome 151+ (admin policy se control)"],
            ["Virtual try-on", "Kapde virtually pehen kar dekho", "Chrome 154+"],
            ["AI scam detection", "LLM + screenshot context se malicious page pakadna", "Enhanced Safe Browsing users (Chrome 159)"],
            ["Password Manager x AI Mode", "Saved credentials AI Mode ke saath share (consent + biometric)", "Chrome 159+, opt-in per task"]]
    s.append(table(rows, [96, 214, CONTENT_W - 310]))
    s.append(caption("Table 10.2 - Gemini in Chrome feature set. Sources: Google blog, Chrome Enterprise release notes (Oct-Dec 2026)."))
    s.append(Spacer(1, 4))
    s.append(Callout(
        "<b>Dhyaan dene wali baat:</b> Chrome ki AI features region-by-region, plan-by-plan aur "
        "policy-by-policy roll out ho rahi hain. Same version number ka matlab same features nahi - "
        "aapke country, Google AI plan aur admin settings par depend karta hai. Isliye enterprise "
        "teams ko 'version' ke bajay 'feature flags + policies' track karni chahiye.",
        color=colors.HexColor("#FFF8E6"), accent=YELLOW, label="Enterprise note"))
    s.append(PageBreak())
    return s


def outlook():
    s = []
    s.append(SectionHead(11, "Aage kya: 2027 ka outlook", "Predictions, confidence ke saath", color=GREEN))
    s.append(Paragraph(
        "Neeche wahi cheezein hain jo already announced ya scheduled hain, plus unka realistic "
        "interpretation. Har prediction ke saath confidence diya gaya hai.", S["body"]))
    rows = [["#", "Prediction", "Basis", "Confidence"],
            ["1", "Chrome 160 (5 Jan 2027) ke baad saal me ~26 releases; Dec 2027 tak Chrome ~185-190", "2-week cadence Sep 2026 se live", "High"],
            ["2", "Agentic browsing default-on ho jayega (consent ke saath), khaas taur par shopping aur forms me", "Auto browse ka rollout trajectory", "Medium-High"],
            ["3", "Chrome divestiture nahi hoga; behavioral remedies thodi tight hongi", "Mehta ka Sept 2025 ruling + appellate deference", "High (~85%)"],
            ["4", "Third-party cookies nahi hategi; Privacy Sandbox 'optional layer' ban kar rahega", "Apr 2025 U-turn + industry pushback", "High"],
            ["5", "Firefox/Brave 'power blocker' audience ke liye niche strong rahenge", "MV2 khatam, uBO sirf un par", "High"],
            ["6", "Enterprise policy surface (Gemini*, ActOnWeb) aur badhega; compliance tooling naya market", "Chrome 143-159 me har release me naye policies", "High"],
            ["7", "Windows 10 purane builds (1809 se pehle) support Chrome 160 ke baad khatam", "Chrome 160 note", "Confirmed"],
            ["8", "Chrome ke andar AI features ka pricing split (free vs AI Pro) clear hoga", "Gemini in Chrome ka current paid gating", "Medium"]]
    s.append(table(rows, [20, 210, 170, CONTENT_W - 400]))
    s.append(caption("Table 11.1 - Outlook. 'Confirmed' = official announcement; baaki analysis-based."))
    s.extend(h2("Teen scenarios (2027-2028)"))
    rows = [["Scenario", "Kya hoga", "Chrome par asar", "Odds"],
            ["Base case - 'status quo plus'", "Cadence 2-hafte, AI features broad rollout, antitrust me behavioral remedies barqarar", "Share 65-70% band me; Chrome Google ke paas; enterprise tooling expand", "~60%"],
            ["Bull case - 'agentic default'", "Auto browse mainstream, UCP-based shopping normal, AI se naye users", "Chrome 'browser' se 'assistant platform' ban jaata hai; usage time badhta hai", "~20%"],
            ["Bear case - 'structural shock'", "DC Circuit ya Supreme Court divestiture/strong remedy order karta hai, ya AI adoption se browser relevance kam hoti hai", "Ownership ya business model par sawaal; Chromium governance par focus", "~20%"]]
    s.append(table(rows, [106, 176, 178, CONTENT_W - 460]))
    s.append(caption("Table 11.2 - Scenarios. Odds subjective analysis hain, koi guarantee nahi."))
    s.append(Spacer(1, 4))
    s.append(Paragraph(
        "Sabse zyada ignore kiya jaane wala risk technical nahi, behavioural hai: agar AI answers "
        "seedhe milne lage, to log kam tabs kholenge, kam sites visit karenge - aur browser ka "
        "'traffic gateway' role kamzor ho sakta hai. Google isi khatre ko dekh kar Gemini ko Chrome "
        "ke andar rakhta hai, taaki naya interface bhi uske control me rahe. Dusri companies "
        "(OpenAI, Perplexity, Opera Neon) isi jagah par attack kar rahi hain - ek 'AI-first browser' "
        "market banane ki koshish me.", S["body"]))
    s.append(PageBreak())
    return s


def takeaways():
    s = []
    s.append(SectionHead(12, "Key takeaways aur aapke liye checklist", "Report ka nichod, 2 minute me", color=NAVY))
    s.extend(bullets([
        "<b>Chrome ka janm:</b> idea 2006, public beta 2 September 2008, pehla stable 11 December 2008 "
        "(v1.0.154.36), aur usi din Chromium open source.",
        "<b>Public record:</b> 159 major versions + ~1,616 stable update posts + 2.5 lakh Web Store "
        "listings (Dec 2026 tak). Har hafte kuch na kuch publicly ship hota hai.",
        "<b>Jeet ke 4 technical reasons:</b> V8 (speed), multi-process + sandbox (stability/security), "
        "minimal UI + auto-update (experience), aur release train (velocity).",
        "<b>Jeet ke 3 business reasons:</b> Android distribution, paid default deals (~$26.3 bn in 2021), "
        "aur Google account ecosystem ka lock-in.",
        "<b>Sabse bada badlav (2025-26):</b> browser ab agent hai - Gemini in Chrome, auto browse, "
        "skills, UCP commerce. Isse convenience badhi hai aur risk surface bhi.",
        "<b>Sabse bada nuksan (2026):</b> Manifest V2 ka ant - full uBlock Origin jaise tools Chrome "
        "se chale gaye; 31 August 2026 ko store se bhi hataye gaye.",
        "<b>Regulation:</b> US me Chrome bach gaya (Sep 2025), par 6-saal ki court supervision aur "
        "data-sharing obligations ke saath; appeal 2026-28 tak chalega.",
    ]))
    s.append(Spacer(1, 8))
    s.extend(h2("Aapke liye action checklist"))
    rows = [["#", "Kya karein", "Kyun"],
            ["1", "Chrome update karein (chrome://settings/help) - target v159 ya newer", "Dec 2026 tak 273+ fixes sirf ek release me"],
            ["2", "Extensions audit karein (chrome://extensions) - jo use nahi hoti, hataayein", "90% extensions ke paas <1,000 users; 8.8 mn users malicious campaigns se affected"],
            ["3", "Auto browse ko sirf tab on karein jab zaroorat ho; buy/post par confirmation rakhein", "Agentic actions aapke accounts me chalte hain"],
            ["4", "Agar ad-blocking critical hai to Firefox/Brave me full uBlock Origin use karein", "MV3 ke baad Chrome par equivalent nahi hai"],
            ["5", "Enterprise: 2-week cycle ke liye testing window plan karein; Extended Stable evaluate karein", "Cadence 2026 se double ho gayi"],
            ["6", "Passwords Google Password Manager ya kisi manager me rakhein; 2FA on karein", "Chrome ka breach alert + password sharing features isi par depend karte hain"],
            ["7", "Gemini policies (enterprise) review karein - GenAiDefaultSettings se start karein", "Data governance ke liye official switch yahi hai"]]
    s.append(table(rows, [20, 250, CONTENT_W - 280]))
    s.append(caption("Table 12.1 - Practical checklist, Dec 2026 ke hisaab se."))
    s.append(PageBreak())
    return s


def glossary_sources():
    s = []
    s.append(SectionHead(13, "Glossary aur sources", "Technical terms + verification links", color=MUTED))
    s.extend(h2("Glossary (20 terms)"))
    rows = [["Term", "Matlab"],
            ["Blink", "Chrome ka rendering engine (2013 me WebKit se fork hua)"],
            ["V8", "Google ka JavaScript engine (JIT compilation)"],
            ["WebKit", "Apple/Safari ka engine; Chrome ne 2008-2013 use kiya"],
            ["Sandbox", "Process ko limited permissions me chalane ki security technique"],
            ["Site Isolation", "Har site ko alag process me chalana (2018 se default)"],
            ["Omnibox", "Address bar + search + suggestions ek hi jagah"],
            ["Multi-process", "Har tab ka alag process - crash isolation"],
            ["PWA", "Progressive Web App - site ko app ki tarah install karna"],
            ["DevTools", "Browser ke andar developer tools (inspect, network, performance)"],
            ["Manifest V2/V3", "Extensions ka specification version - V3 me permissions strict"],
            ["webRequest", "MV2 ka API: real-time network request inspection/blocking"],
            ["declarativeNetRequest", "MV3 ka API: pre-defined rules jo browser khud apply karta hai"],
            ["Extended Stable", "Enterprise ke liye 8-hafte release cycle"],
            ["Early Stable", "Chhote % users par release pehle - risk kam karne ke liye"],
            ["NPAPI / Flash", "Purana plugin model - dono 2015/2021 tak hataye gaye"],
            ["Privacy Sandbox", "Cookies ke replacement ke liye proposed APIs ka set"],
            ["Gemini in Chrome", "Chrome ke andar Gemini assistant (2025 se)"],
            ["Auto browse", "Gemini ka agentic feature - multi-step kaam khud karna"],
            ["UCP", "Universal Commerce Protocol - agentic shopping ka open standard"],
            ["Prompt injection", "Kisi page me chhupa text jo AI ko galat instruction de de"]]
    s.append(table(rows, [110, CONTENT_W - 110]))
    s.append(Spacer(1, 8))
    s.extend(h2("Sources & further reading"))
    srcs = [
        ("Google Chromium Blog - launch & 10th anniversary posts", "blog.chromium.org"),
        ("Chrome Releases (official release notes, ~1,616 stable posts)", "chromereleases.googleblog.com"),
        ("Chrome for Developers - Manifest V2 deprecation timeline", "developer.chrome.com/docs/extensions/develop/migrate/mv2-deprecation-timeline"),
        ("Chrome Enterprise & Education - release notes / previous releases", "support.google.com/chrome/a + chromeenterprise.google"),
        ("Google Blog - Gemini in Chrome / Gemini 3 auto browse / skills update", "blog.google/products-and-platforms/products/chrome"),
        ("Google I/O 2025 announcement roundup (Gemini in Chrome rollout)", "blog.google/technology/ai/google-io-2025-all-our-announcements"),
        ("StatCounter Global Stats - browser share (global, desktop, mobile, India, regions)", "gs.statcounter.com"),
        ("StatCounter press release - Chrome overtakes IE (1 June 2012)", "gs.statcounter.com/press/chrome-overtakes-ie-globally-monthly"),
        ("Wikipedia - Google Chrome (release history, share milestones)", "en.wikipedia.org/wiki/Google_Chrome"),
        ("Chromium wiki - Google Chrome version history table", "chromium.miraheze.org/wiki/Google_Chrome_version_history"),
        ("Backlinko / Chrome-Stats - Chrome user & extension statistics (2026)", "backlinko.com/chrome-users"),
        ("Congressional Research Service - Google search antitrust remedies analysis (Sep 2025)", "congress.gov/crs-product/LSB11362"),
        ("The Verge - Mehta remedies ruling: Google can keep Chrome (2 Sep 2025)", "theverge.com/policy/717087"),
        ("PPC Land / TechTimes - Google appeal & DC Circuit briefing (2026)", "ppc.land, techtimes.com"),
        ("Chrome Enterprise release notes - Chrome 143-159 feature detail (2026)", "chromeenterprise.google/intl/en_GB/resources/release-notes"),
        ("heise / cyberinsider / All About Cookies - MV2 purge & uBlock Origin (2026)", "heise.de, cyberinsider.com"),
        ("Safeguard / gd.eurisko - Chrome & Chromium release history essays (2026)", "safeguard.sh, gd.eurisko.com.br"),
    ]
    for i, (t, u) in enumerate(srcs, 1):
        s.append(Paragraph("<b>{}. {}</b><br/><font color='#667085' size='7.4'>{}</font>".format(i, t, u),
                           ParagraphStyle("src", fontName="Body", fontSize=7.9, leading=11,
                                          textColor=INK, spaceAfter=4.5)))
    s.append(Spacer(1, 6))
    s.extend(h2("Verification notes: kya solid hai, kya estimate"))
    rows = [["Claim", "Status", "Source type"],
            ["2 Sep 2008 beta, 11 Dec 2008 stable 1.0.154.36", "Confirmed", "Chromium blog + Chrome Releases"],
            ["Extensions Jan 2010 (Chrome 4), Web Store Dec 2010", "Confirmed", "Chrome Releases + Google announcements"],
            ["Blink fork April 2013, Chrome 28 me ship", "Confirmed", "Chromium blog"],
            ["4-week cycle Chrome 94 (21 Sep 2021); 2-week cycle Chrome 153 (Sep 2026)", "Confirmed", "Chrome Releases + Chrome Enterprise notes"],
            ["MV2 disabled Chrome 138 (Jul 2025), store se removal 31 Aug 2026", "Confirmed", "Chrome for Developers MV2 timeline"],
            ["Chrome 159 = 8 Dec 2026, 273 fixes (6 critical); Chrome 160 GA 5 Jan 2027", "Confirmed", "Chrome Releases + press coverage"],
            ["Global share 69.63%, India 89.69% (Nov 2026)", "Panel estimate", "StatCounter Global Stats"],
            ["~4 billion users", "Estimate (range 3.8-4.4 bn)", "Backlinko / aboutchromebooks x ITU"],
            ["~1,616 stable update posts", "Approximate count", "Chrome Releases blog labels"],
            ["251,488 Web Store listings", "Vendor-measured", "Chrome-Stats via Backlinko (May 2026)"],
            ["$26.3 bn default-placement payments (2021)", "Court evidence", "US v. Google trial record"],
            ["2027 predictions", "Analysis", "Is report ka inference"]]
    s.append(table(rows, [250, 96, CONTENT_W - 346]))
    s.append(caption("Table 13.1 - Claim-by-claim confidence. 'Estimate' wale numbers ko absolute truth ki tarah na lein."))
    s.append(Spacer(1, 4))
    s.append(Paragraph("Is report ki limits", S["h3"]))
    s.extend(bullets([
        "Chrome ke exact per-version feature lists bahut lambe hain; yahan ~95 'significant' entries "
        "chuni gayi hain - poori list chahiye to Chromium wiki ka version history table dekhein.",
        "Regional data StatCounter ke panel par based hai, jo kuch site categories ko over-represent "
        "kar sakta hai. Internal Google data isse alag ho sakta hai.",
        "2026 ke kuch AI features rolling out hain - matlab same version par sabko same feature nahi "
        "milta. Dates 'announcement' ki hain, '100% availability' ki nahi.",
        "Antitrust case live hai; 2027 me remedies badal sakti hain.",
    ]))
    s.append(Spacer(1, 4))
    s.extend(h2("Appendix - 17 landmark versions (pocket card)"))
    rows = [["Version", "Tarikh", "Landmark"],
            ["1", "11 Dec 2008", "Pehla stable, auto-update, multi-process"],
            ["4", "Jan 2010", "Extensions + bookmark sync"],
            ["8", "Dec 2010", "Built-in PDF viewer + Web Store launch era"],
            ["28", "Jul 2013", "Blink engine (WebKit se alag)"],
            ["45", "Sep 2015", "NPAPI plugins poore hataye"],
            ["49", "Mar 2016", "Windows XP/Vista ka last supported version"],
            ["55", "Dec 2016", "HTML5 by default (Flash sidelined)"],
            ["59", "Jun 2017", "Headless Chrome"],
            ["67", "May 2018", "Site Isolation by default"],
            ["69", "Sep 2018", "Naya Material UI (10th anniversary)"],
            ["87", "Nov 2020", "25% faster startup + tab throttling"],
            ["88", "Jan 2021", "Flash removed; Manifest V3 available"],
            ["94", "Sep 2021", "4-week release cycle"],
            ["110", "Feb 2023", "Memory Saver + Energy Saver"],
            ["138", "Jul 2025", "MV2 permanent disable; Gemini in Chrome era"],
            ["153", "Sep 2026", "2-week release cycle"],
            ["159", "Dec 2026", "Aaj ka stable: AI + security convergence"]]
    s.append(table(rows, [46, 64, CONTENT_W - 110], pad=3.6))
    s.append(caption("Table 13.2 - Agar sirf 17 versions yaad rakhne ho, to ye."))
    s.append(Spacer(1, 6))
    s.append(Callout(
        "<b>Report ka ant.</b> Ye document 17 December 2026 tak ke public sources par based hai. "
        "Chrome har 2 hafte me update hota hai, isliye version-specific details 2027 ke shuru me "
        "badal jayengi - structure aur analysis valid rahega. Koi bhi number verify karna ho to "
        "upar diye sources ka use karein, ya mujhse updated version banwa lein.",
        label="Closing note", accent=MUTED, color=SOFT))
    return s
