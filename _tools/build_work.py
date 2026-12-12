#!/usr/bin/env python3
"""Builds pilotorystudio.com /work pages from one project list, so cards and project pages never disagree.
Run from the repo root:  python3 _tools/build_work.py .   (needs Pillow; folders starting with _ are not published by GitHub Pages)
Writes work/index.html and work/<slug>.html. Copy is plain English; every figure carries its source."""
import html, json, os, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
SRC = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
DEFS = SRC[SRC.index('<svg width="0" height="0"'):SRC.index("</svg>", SRC.index('<svg width="0" height="0"')) + 6]
FOOTER = SRC[SRC.index("<footer>"):SRC.index("</footer>") + 9].replace('href="#main"', 'href="/"')
ORIGIN = "https://pilotorystudio.com"
e = html.escape

TYPES = [("", "All work"), ("ai", "AI products"), ("saas", "Web apps & SaaS"), ("mobile", "Mobile apps"), ("business", "Business systems")]
MARKETS = [("", "All markets"), ("ae", "UAE"), ("in", "India"), ("us", "USA"), ("global", "Global")]
MARKET_NAME = {"ae": "UAE", "in": "India", "us": "USA", "global": "Global"}

# group "built": products Pilotory built and can show figures for. group "team": more work by the Pilotory team.
P = [
  dict(slug="conch-ai", name="Conch AI", group="built", types="ai saas", markets="global", platform="Web",
       kind="AI writing and research platform", domain="getconch.ai", url="https://getconch.ai",
       img="/img/conch_editor.webp", w=1000, h=487, alt="Conch AI writing editor with an AI-detection score",
       blurb="Writing, rewriting, research and study tools in one workspace, for students and academics.",
       fig="2M+", fig_label="academics", fig_src="Figure from Conch's public homepage.", case=True, stage="enterprise"),
  dict(slug="nuvela-ai", name="Nuvela AI", group="built", types="ai saas", markets="us", platform="Web",
       kind="AI sports research platform", domain="nuvela.ai", url="https://nuvela.ai",
       img="/img/nuvela.webp", w=1000, h=471, alt="Nuvela AI comparing two NFL quarterbacks",
       blurb="NFL and NBA research for fantasy and player-prop decisions, with answers grounded in real data.",
       fig="~16,000", fig_label="users", fig_src="Figure supplied by the client.", case=True, stage="startup"),
  dict(slug="ilumiera-ai", name="Ilumiera AI", group="built", types="ai saas", markets="global", platform="Web",
       kind="AI learning platform", domain="ilumiera.ai", url="https://ilumiera.ai",
       img="/img/ilumiera.webp", w=1000, h=486, alt="Ilumiera AI learning journey and progress dashboard",
       blurb="A personal study system with an AI coach that turns PDFs, slides and lectures into a day-by-day learning path.",
       fig="1,000+", fig_label="active students", fig_src="Figure supplied by the client.", case=True, stage="idea"),
  dict(slug="dusk-angle", name="Dusk Angle", group="built", types="business", markets="in", platform="Web",
       kind="Studio website and admin system", domain="duskangle.com", url="https://duskangle.com",
       img="/img/duskangle.webp", w=1000, h=666, alt="Dusk Angle photography studio website",
       blurb="A Jaipur photography studio's website and admin system: online booking, Razorpay payments, invoices and staff roles.",
       fig="Live", fig_label="bookings and payments", fig_src="", case=True, stage="digitize"),
  dict(slug="marketplace", name="Marketplace", group="built", types="saas", markets="global", platform="Web",
       kind="Marketplace builder (SaaS)", domain="marketplace.sanjeevdev.in", url="https://marketplace.sanjeevdev.in",
       img="/img/marketplace.webp", w=1000, h=640, alt="Marketplace builder dashboard",
       blurb="A builder that lets founders launch their own multi-vendor marketplace, with storefront design, seller onboarding and custom domains."),
  dict(slug="codecollab", name="CodeCollab", group="built", types="saas", markets="global", platform="Web",
       kind="Collaborative coding classroom", domain="code.sanjeevdev.in", url="https://code.sanjeevdev.in",
       img="/img/codecollab.webp", w=1000, h=450, alt="CodeCollab collaborative code editor",
       blurb="A browser-based coding classroom: live shared editing, project chat, and JavaScript, Python and Java that run without any setup."),

  dict(slug="patanjali-order-me", name="Patanjali Order Me", group="team", types="mobile business", markets="in", platform="Android and iOS",
       kind="Shopping app", domain="patanjaliayurved.net", url="",
       play="https://play.google.com/store/apps/details?id=com.bharuwa.orderme",
       ios="https://apps.apple.com/in/app/patanjali-order-me/id1534170353",
       blurb="A shopping app for ordering Patanjali groceries, Ayurvedic medicines and personal care products for home delivery."),
  dict(slug="aqua-plus", name="Aqua Plus", group="team", types="mobile business", markets="ae", platform="Android and iOS",
       kind="Delivery ordering app", domain="myaquaplus.com", url="https://myaquaplus.com",
       play="https://play.google.com/store/apps/details?id=com.maisha.aquaplususer",
       ios="https://apps.apple.com/in/app/my-aquaplus/id1455447281",
       blurb="An app for homes and offices in Dubai to order alkaline drinking water in five-gallon bottles for delivery."),
  dict(slug="myboutiques", name="MyBoutiques", group="team", types="mobile", markets="in", platform="Android",
       kind="Local shopping app", domain="myboutiques.in", url="https://myboutiques.in/",
       play="https://play.google.com/store/apps/details?id=com.penthouse.boutiques",
       blurb="An Android app for browsing local boutiques' suits, sarees and lehengas with photos and prices, then contacting the shop on WhatsApp or by phone."),
  dict(slug="edumatica", name="Edumatica", group="team", types="saas", markets="in", platform="Web",
       kind="School and college software", domain="edumatica.io", url="https://edumatica.io/",
       blurb="Software for schools and colleges covering admissions, student records, attendance and fees, plus a learning copilot."),
  dict(slug="queue360", name="Queue360", group="team", types="saas business", markets="in", platform="Web",
       kind="Queue and booking system", domain="queue360.in", url="https://queue360.in/",
       blurb="A QR-code queue for salons, clinics and other walk-in businesses: customers scan a poster, take a ticket on their phone and get called when it's their turn."),
  dict(slug="puja-sahitya", name="Puja Sahitya", group="team", types="business", markets="in", platform="Web",
       kind="Online store", domain="pujasahitya.com", url="https://pujasahitya.com/",
       blurb="An online store for puja items, shipped from Mumbai across India, with a free library of aartis and stotras."),
  dict(slug="m5dex", name="M5DEX", group="team", types="saas", markets="global", platform="Web",
       kind="Crypto trading platform", domain="m5dex.com", url="https://m5dex.com/",
       blurb="A multi-chain crypto platform with spot and futures trading, a self-custody wallet and copy-trading signals."),
  dict(slug="mk-rent-a-car", name="Masterkey Rent a Car", group="team", types="business", markets="ae", platform="Web",
       kind="Car rental website", domain="mkrentacar.com", url="https://mkrentacar.com",
       blurb="A Dubai car rental website: daily, weekly and monthly rentals by car category, with delivery and booking requests."),
]

# "What we build": each kind of product points at the projects that prove it (card anchors on /work)
KINDS = [
  ("AI products", "AI that answers from real data and real documents, with paid plans and thousands of users.", "ai", ["conch-ai", "nuvela-ai", "ilumiera-ai"]),
  ("Web apps and SaaS", "Platforms people log into every day, with accounts, dashboards and subscriptions.", "saas", ["marketplace", "codecollab", "m5dex"]),
  ("Mobile apps", "Android and iOS apps, live on Google Play and the App Store.", "mobile", ["patanjali-order-me", "aqua-plus", "myboutiques"]),
  ("Online stores", "Catalogue, cart, online and cash-on-delivery payments, and an admin your staff can run.", "", ["puja-sahitya", "patanjali-order-me"]),
  ("Booking and business systems", "Bookings, queues, payments, invoices and staff roles, run from one admin panel.", "business", ["dusk-angle", "queue360", "mk-rent-a-car"]),
  ("School and college software", "Admissions, student records, attendance and fees in one system.", "", ["edumatica"]),
]

# Client wall: names only, no links. From the team's portfolio; Consta brands shown as one group.
# Left off until confirmed: Damstra Technology, Funded Army.
INDUSTRIES = ["Shopping and retail", "Finance and trading", "Software and technology", "Education and training", "Health and wellness",
              "Travel and mobility", "Real estate", "Food and drink", "Sports and media", "Business groups and services"]
CLIENTS = [  # (name, industry index, market: ae | in | us | global | "")
  ("Patanjali Ayurved", 0, "in"), ("Puja Sahitya", 0, "in"), ("MyBoutiques", 0, "in"), ("E-Dukan", 0, ""), ("Richmond Trading", 0, ""),
  ("M5DEX", 1, "global"), ("SatoshiFX", 1, ""),
  ("Queue360", 2, "in"), ("IOTW", 2, ""),
  ("Edumatica", 3, "in"), ("Conch AI", 3, "global"), ("Ilumiera AI", 3, "global"), ("WeLearn Training", 3, "ae"),
  ("Uturn9", 4, "ae"), ("SWAFE Wellness", 4, "ae"), ("No Gym Be Slim", 4, "ae"), ("Zcure Herbs", 4, ""),
  ("Masterkey Rent a Car", 5, "ae"), ("COOP Cab", 5, ""),
  ("MBC Realty", 6, "ae"), ("Masterkey Properties", 6, ""),
  ("Aqua Plus", 7, "ae"),
  ("Nuvela AI", 8, "us"),
  ("Consta Group", 9, "ae"), ("Align Manpower", 9, "ae"), ("Bramaas Holding Group", 9, "ae"), ("WEIF World", 9, ""), ("Dusk Angle", 9, "in"),
]
CLIENT_NOTE = {"Consta Group": "19 group brands: travel, finance, food, media and more"}
PLACE = {"ae": "UAE", "in": "India", "us": "USA", "global": "Global", "": ""}

for p in P:  # screenshots for team work are added as img/w-<slug>.webp when available
    shot = f"/img/w-{p['slug']}.webp"
    if not p.get("img") and os.path.exists(os.path.join(SITE, shot.lstrip("/"))):
        from PIL import Image
        with Image.open(os.path.join(SITE, shot.lstrip("/"))) as im: p.update(img=shot, w=im.width, h=im.height, alt=f"{p['name']} {'app screen' if p.get('play') else 'website'}")

CASES = {
 "conch-ai": dict(
   title="Conch AI: an AI writing and research platform used by 2M+ academics",
   desc="How Pilotory built Conch AI, an AI writing, research and study platform for students and academics. 2M+ academics, per Conch's homepage.",
   lede="One workspace where students and academics write, research and study, with AI that answers from their own documents.",
   snap=[("Client", "AI education company"), ("Market", "Global"), ("Platform", "Web app, Chrome extension"), ("Status", "Live")],
   what="Conch AI brings writing, rewriting, research and study tools into one place. People upload their PDFs and slides, and Conch answers questions about them, with each answer tied back to the source page.",
   built=["Chat with uploaded PDFs and slides, with answers tied to source pages", "Quizzes, flashcards, mind maps and notes generated from source material",
          "Outlines turned into polished drafts, with citation support", "AI detection and rewriting tools in the same editor"],
   shots=[("/img/conch_editor.webp", 1000, 487, "The Conch writing editor, with an AI-detection score."), ("/img/conch.webp", 1000, 864, "Conch's homepage.")],
   next="nuvela-ai"),
 "nuvela-ai": dict(
   title="Nuvela AI: a paid AI sports research product with ~16,000 users",
   desc="How Pilotory built Nuvela AI, an NFL and NBA research product where statistics are calculated in code before the AI explains them.",
   lede="Fantasy and player-prop research where you ask in plain English and get an answer grounded in real data.",
   snap=[("Client", "US sports-tech startup"), ("Market", "USA"), ("Platform", "Web app"), ("Status", "Live, with paid plans")],
   what="Nuvela AI helps fantasy players and prop bettors decide between players. You add the players you're choosing between, and it ranks them with projections and the reasoning behind each call.",
   built=["Statistics calculated in code before the AI explains them, so it never invents a number", "Says when data is missing instead of guessing",
          "Sit-or-start, player props and draft tools", "Free and paid plans, with subscriptions"],
   shots=[("/img/nuvela.webp", 1000, 471, "Nuvela comparing two NFL quarterbacks.")],
   next="ilumiera-ai"),
 "ilumiera-ai": dict(
   title="Ilumiera AI: a personal study system with an AI coach",
   desc="How Pilotory built Ilumiera AI, a study platform that turns PDFs, slides and lectures into a day-by-day learning path. 1,000+ active students.",
   lede="Learners bring their PDFs, slides, videos or lectures, and Ilumiera turns them into a day-by-day learning path with an AI coach.",
   snap=[("Client", "Education startup"), ("Market", "Global"), ("Platform", "Web app"), ("Status", "Live, with paid plans")],
   what="Ilumiera is a personal study system. It takes whatever material a learner already has and turns it into a plan they can follow, with practice built in and progress they can see.",
   built=["Quizzes, flashcards, mind maps, podcasts and simple explainers from any material", "Study planner, streaks and progress tracking",
          "An AI tutor alongside every study plan", "Handwritten-note scanning"],
   shots=[("/img/ilumiera.webp", 1000, 486, "Ilumiera's learning journey and progress dashboard.")],
   next="dusk-angle"),
 "dusk-angle": dict(
   title="Dusk Angle: online booking and payments for a photography studio",
   desc="How Pilotory built Dusk Angle's website and admin system: online booking, Razorpay payments, invoices and staff roles for a Jaipur photography studio.",
   lede="A photography studio's website and admin system, where clients book and pay online and the team runs bookings, invoices and staff from one place.",
   snap=[("Client", "Photography studio, Jaipur"), ("Market", "India"), ("Platform", "Website and admin panel"), ("Status", "Live")],
   what="Dusk Angle photographs weddings, maternity shoots and families across Rajasthan. Pilotory built the studio's website and the system behind it, so clients can book a date and pay online, and the team can run the business from one admin panel.",
   built=["Online booking of a shoot date", "Razorpay payments, confirmed by the server with verified webhooks",
          "Invoices generated from each booking", "An admin panel with staff roles"],
   shots=[("/img/duskangle.webp", 1000, 666, "The Dusk Angle website.")],
   next="conch-ai"),
}

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3.5v17a.5.5 0 0 0 .76.43l14-8.5a.5.5 0 0 0 0-.86l-14-8.5A.5.5 0 0 0 5 3.5Z"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 2h8a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm0 2v14h8V4Zm4 15.2a1 1 0 1 0 0 2 1 1 0 0 0 0-2Z"/></svg>'

def head(title, desc, path, og):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pilotory">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{ORIGIN}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@pilotory">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{ORIGIN}{og}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0A1024">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&family=Source+Sans+3:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/work/work.css">
"""

def top():
    return f"""<a class="skip" href="#main">Skip to content</a>
{DEFS}
<header class="top">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Pilotory home"><svg><use href="#logo"/></svg>Pilotory</a>
    <nav class="nav" aria-label="Main">
      <a href="/#who">Who we help</a><a href="/#what">What we do</a><a href="/#engage">Ways to work</a><a href="/work/" aria-current="page">Work</a><a href="/#compare">Compare</a><a href="/#faq">FAQ</a>
      <a class="btn btn-primary" href="/#book">Talk to Pilotory</a>
    </nav>
  </div>
</header>
"""

def bottom(book):
    return f"""{FOOTER}

<div class="mbar" id="mbar"><a class="btn btn-primary" href="{book}">Book a call with Pilotory</a></div>
<script src="/work/work.js" defer></script>
</body>
</html>
"""

def book_url(stage=""):
    return f"/?stage={stage}#book" if stage else "/#book"

def chips(items, attr):
    return "".join(f'<a class="chip" data-{attr}="{v}" href="/work/{("?" + ("type" if attr == "type" else "market") + "=" + v) if v else ""}">{e(l)}</a>' for v, l in items)

def card(p):
    tags = " · ".join([p["platform"], MARKET_NAME[p["markets"].split()[0]]])
    if p.get("img") and (p.get("play") or p.get("ios")):
        vis = f'<div class="frame frame-app"><img src="{p["img"]}" alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy" decoding="async"></div>'
    elif p.get("img"):
        vis = f'<div class="frame"><div class="frame-bar"><i></i><i></i><i></i><span>{e(p["domain"])}</span></div><img src="{p["img"]}" alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy" decoding="async"></div>'
    else:
        vis = f'<div class="cover" aria-hidden="true"><b>{e(p["name"])}</b><span>{e(p["platform"])} · {e(p["domain"])}</span></div>'
    fig = ""
    if p.get("fig"):
        fig = f'<div class="fig"><b>{e(p["fig"])}</b><span>{e(p["fig_label"])}</span></div>' + (f'<p class="src">{e(p["fig_src"])}</p>' if p["fig_src"] else '<p class="src">Live today. Open it and try it.</p>')
    links = []
    if p.get("case"): links.append(f'<a class="lnk lnk-main" href="/work/{p["slug"]}">Read the project</a>')
    if p.get("play"): links.append(f'<a class="store" href="{p["play"]}" target="_blank" rel="noopener">{PLAY}Google Play</a>')
    if p.get("ios"): links.append(f'<a class="store" href="{p["ios"]}" target="_blank" rel="noopener">{PHONE}App Store</a>')
    if p.get("url"): links.append(f'<a class="lnk" href="{p["url"]}" target="_blank" rel="noopener">{"Open the website" if p.get("play") else "Open " + e(p["name"])}</a>')
    return f"""<article class="card" data-types="{p['types']}" data-markets="{p['markets']}" id="{p['slug']}">
  {vis}
  <div class="card-body">
    <p class="meta">{e(tags)}</p>
    <h3>{e(p['name'])}</h3>
    <p>{e(p['blurb'])}</p>
    {fig}
    <div class="links">{''.join(links)}</div>
  </div>
</article>"""

PROMISES = """<ul class="promises">
        <li><svg><use href="#tick"/></svg><div><b>You own the code from day one</b><span>It lives in your GitHub, not ours. The IP is assigned to you in the contract.</span></div></li>
        <li><svg><use href="#tick"/></svg><div><b>A working demo every week</b><span>You click through real progress every week, explained in plain English.</span></div></li>
        <li><svg><use href="#tick"/></svg><div><b>NDA before you share your idea</b><span>Ask for it and we sign it before the first call.</span></div></li>
        <li><svg><use href="#tick"/></svg><div><b>Pay by milestone, not upfront</b><span>Each payment is tied to something you can see and use.</span></div></li>
        <li><svg><use href="#tick"/></svg><div><b>Walk away at week 3</b><span>If it isn't working for you, stop with no penalty and keep everything built so far.</span></div></li>
      </ul>"""

PERSON = """<div class="person">
        <div class="photo"><img src="/img/aarif.webp" alt="Aarif Mohammad" width="160" height="160" loading="lazy"></div>
        <div><h3>Aarif Mohammad</h3><p class="role">Founder, Pilotory</p>
        <a class="li" href="https://www.linkedin.com/in/aarif-mohammad23/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4v11H3v-11Zm6.5 0h3.8v1.5h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.65 4.77 6.1v5.45h-4v-4.83c0-1.15-.02-2.63-1.6-2.63-1.6 0-1.85 1.25-1.85 2.55v4.91h-4v-11Z"/></svg>LinkedIn</a></div>
        <div class="bio"><p>Aarif leads the product and engineering behind the products on this page, from Conch AI to Nuvela AI. He's on your first call, and he's accountable for your technology.</p></div>
      </div>
      <!-- TEAM: Sachin's card goes here once Aarif sends his photo (img/sachin.webp), 2-line bio and LinkedIn. Not published with placeholders. -->"""

def how_and_cta(book, heading="Want something like this?", sub="A free 30-minute call with the person who would lead your work. No pitch, and you leave with a one-page plan.", promises=True):
    return f"""<section class="w-how blueprint">
  <div class="wrap crew{'' if promises else ' crew-solo'}">
    <div>
      <h2>Who you'll talk to</h2>
      <p class="intro">When you talk to Pilotory, you talk to the people who do the work.</p>
      {PERSON}
    </div>
    {(chr(10).join(['<div>', '      <h2>How every project runs</h2>', '      ' + PROMISES, '    </div>'])) if promises else ''}
  </div>
</section>
<div class="w-cta-wrap blueprint"><div class="wrap">
  <div class="w-cta">
    <div><h2>{e(heading)}</h2><p>{e(sub)}</p></div>
    <a class="btn btn-primary" href="{book}">Talk to Pilotory</a>
  </div>
</div></div>"""

NAMES = {p["slug"]: p["name"] for p in P}

def kinds_section():
    rows = []
    for title, text, t, slugs in KINDS:
        proof = ", ".join(f'<a href="#{sl}">{e(NAMES[sl])}</a>' for sl in slugs)
        more = f'<a class="kind-all" href="/work/?type={t}">Show only these</a>' if t else ""
        rows.append(f'<li class="kind"><h3>{e(title)}</h3><p>{e(text)}</p><p class="kind-proof">See it in {proof}</p>{more}</li>')
    return f"""<section class="w-kinds" aria-labelledby="kinds-h">
  <div class="wrap">
    <div class="w-group-head"><h2 id="kinds-h">What we build, and where to see it</h2><p>Six kinds of product, each one already live. Every name below opens the project on this page.</p></div>
    <ul class="kinds">{''.join(rows)}</ul>
  </div>
</section>"""

STEPS = [
  ("A fixed quote in writing", "Before any work starts you get a one-page brief with the scope, the risks and the price. Paid by milestone, never all upfront."),
  ("A working demo every week", "You click through real progress every week, explained in plain English. Nothing is hidden until a big reveal."),
  ("You own the code from day one", "It lives in your GitHub, not ours, and the IP is assigned to you in the contract. NDA before the first call if you ask."),
  ("Walk away at week 3", "If it isn't working for you, stop with no penalty and keep everything built so far."),
  ("We stay after launch", "Hosting, monitoring and fixes, then improvements based on how real people use it."),
]

def steps_section():
    cards = "".join(f'<li class="step" style="--i:{i}"><span class="step-n" aria-hidden="true">{i + 1}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(STEPS))
    return f"""<section class="w-steps blueprint" aria-labelledby="steps-h">
  <div class="wrap">
    <div class="w-group-head"><h2 id="steps-h">How every project runs</h2><p>The same five promises on every project, whatever its size.</p></div>
    <ol class="steps">{cards}</ol>
  </div>
</section>"""

def wall_section():
    used = sorted({c[1] for c in CLIENTS})
    ichips = '<button class="chip" type="button" data-ind="" aria-pressed="true">All industries</button>' + "".join(f'<button class="chip" type="button" data-ind="{i}" aria-pressed="false">{e(INDUSTRIES[i])}</button>' for i in used)
    mchips = "".join(f'<button class="chip" type="button" data-mk="{m}" aria-pressed="{str(m == "").lower()}">{l}</button>' for m, l in [("", "All markets"), ("ae", "UAE"), ("in", "India")])
    tiles = "".join(f'<li data-ind="{i}" data-mk="{m}"><b>{e(n)}</b><span>{e(INDUSTRIES[i])}{(" · " + PLACE[m]) if m else ""}</span>{f"<small>{e(CLIENT_NOTE[n])}</small>" if n in CLIENT_NOTE else ""}</li>' for n, i, m in CLIENTS)
    return f"""<section class="w-wall" aria-labelledby="wall-h">
  <div class="wrap">
    <div class="w-group-head"><h2 id="wall-h">Companies our team has worked with</h2><p>Businesses in India, the UAE and beyond. Some are earlier projects delivered together with our partner studio, Maisha Infotech. Want to speak to one of them? Ask on your call.</p></div>
    <div class="wall-filters" role="group" aria-label="Filter the companies">{ichips}<span class="sep" aria-hidden="true"></span>{mchips}</div>
    <ul class="wall" aria-live="polite">{tiles}</ul>
    <p class="wall-empty" hidden>No companies match both filters. <button type="button" class="wall-reset">Show all</button></p>
  </div>
</section>"""

def index_page():
    built = [p for p in P if p["group"] == "built"]
    team = [p for p in P if p["group"] == "team"]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Pilotory: work and products", "url": ORIGIN + "/work/",
          "isPartOf": {"@type": "WebSite", "name": "Pilotory", "url": ORIGIN + "/"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": (ORIGIN + "/work/" + p["slug"]) if p.get("case") else (p.get("url") or p.get("play"))} for i, p in enumerate(P)]}}
    out = head("Work: products Pilotory has built | Pilotory", "AI products, web apps, mobile apps and business systems built by the Pilotory team, live and in use. Open them and try them.", "/work/", "/img/og-work.jpg")
    out += f'<script type="application/ld+json">{json.dumps(ld)}</script>\n</head>\n<body>\n' + top()
    out += f"""
<main id="main">
<section class="w-hero blueprint">
  <div class="wrap">
    <p class="crumb"><a href="/">Pilotory</a> / Work</p>
    <h1>Products we've built, live and in use.</h1>
    <p class="lede">AI products, web apps, mobile apps and business systems. Every project here is live: open it, sign up, try it. That's the best proof we can give you.</p>
    <div class="w-facts">
      <a href="/work/conch-ai"><b>2M+</b><span>academics use Conch AI</span></a>
      <a href="/work/nuvela-ai"><b>~16,000</b><span>users on Nuvela AI</span></a>
      <a href="/work/ilumiera-ai"><b>1,000+</b><span>active students on Ilumiera AI</span></a>
      <a href="/work/dusk-angle"><b>Live</b><span>bookings and payments at Dusk Angle</span></a>
    </div>
    <p class="w-foot">Conch's figure is from its public homepage. The other figures were supplied by our clients.</p>
  </div>
</section>

<div class="w-projects">
<nav class="filters" aria-label="Filter the work">
  <div class="wrap">
    <span class="lbl">Show</span>{chips(TYPES, "type")}<span class="sep" aria-hidden="true"></span>{chips(MARKETS, "market")}
  </div>
</nav>

<div class="wrap" data-filterable>
  <p class="w-count" aria-live="polite" hidden></p>
  <section class="w-group" aria-labelledby="g1">
    <div class="w-group-head"><h2 id="g1">Products built by Pilotory</h2><p>Built by us and live today. The four with a project page show what we built and what each product does.</p></div>
    <div class="cards">
{chr(10).join(card(p) for p in built)}
    </div>
  </section>
  <section class="w-group" aria-labelledby="g2">
    <div class="w-group-head"><h2 id="g2">More work by the Pilotory team</h2><p>Apps, platforms and websites our team has designed and built for businesses in India, the UAE and beyond. Some earlier projects were delivered together with our partner studio, Maisha Infotech.</p></div>
    <div class="cards">
{chr(10).join(card(p) for p in team)}
    </div>
  </section>
  <p class="empty">Nothing matches both filters yet. <a href="/work/">Show all work</a>, or <a href="/#book">tell us what you're building</a>.</p>
  <p class="w-note">Products and figures are shown as they are today. Store links go to the public App Store and Google Play listings.</p>
</div>
</div>
""" + kinds_section() + "\n" + wall_section() + "\n" + steps_section() + """
</main>
""" + how_and_cta(book_url(), "Want something like this built for you?", promises=False) + "\n" + bottom(book_url())
    return out

def case_page(p):
    c = CASES[p["slug"]]
    nxt = next(x for x in P if x["slug"] == c["next"])
    book = book_url(p["stage"])
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["name"], "headline": c["title"], "description": c["desc"], "url": f"{ORIGIN}/work/{p['slug']}",
          "image": ORIGIN + p["img"], "creator": {"@type": "Organization", "name": "Pilotory", "url": ORIGIN + "/"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Pilotory", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Work", "item": ORIGIN + "/work/"},
        {"@type": "ListItem", "position": 3, "name": p["name"], "item": f"{ORIGIN}/work/{p['slug']}"}]}
    out = head(c["title"] + " | Pilotory", c["desc"], f"/work/{p['slug']}", f"/img/og-{p['slug']}.jpg")
    out += f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(crumbs)}</script>\n</head>\n<body>\n' + top()
    snap = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["snap"])
    result = f'<div class="result"><b>{e(p["fig"])}</b><span>{e(p["fig_label"])}</span>' + (f'<small>{e(p["fig_src"])}</small>' if p["fig_src"] else f'<small>Live at {e(p["domain"])}. Open it and try it.</small>') + "</div>"
    shots = "".join(f'<figure><div class="frame"><div class="frame-bar"><i></i><i></i><i></i><span>{e(p["domain"])}</span></div><img src="{s}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></div><figcaption>{e(cap)}</figcaption></figure>' for s, w, h, cap in c["shots"][1:])
    hero_img = c["shots"][0]
    out += f"""
<main id="main">
<section class="cs-hero blueprint">
  <div class="wrap">
    <div class="cs-grid">
      <div>
        <p class="crumb"><a href="/">Pilotory</a> / <a href="/work/">Work</a> / {e(p['name'])}</p>
        <p class="strip">{e(p['kind'])} · {e(p['platform'])}</p>
        <h1>{e(p['name'])}</h1>
        <p class="lede">{e(c['lede'])}</p>
        <div class="cs-ctas"><a class="btn btn-primary" href="{p['url']}" target="_blank" rel="noopener">Open {e(p['name'])}</a><a class="btn btn-quiet" href="{book}">Talk to Pilotory</a></div>
      </div>
      <div class="frame"><div class="frame-bar"><i></i><i></i><i></i><span>{e(p['domain'])}</span></div><img src="{hero_img[0]}" alt="{e(hero_img[3])}" width="{hero_img[1]}" height="{hero_img[2]}" fetchpriority="high"></div>
    </div>
  </div>
</section>
<div class="wrap">
  <dl class="snap">{snap}</dl>
  <div class="cs-body">
    <article class="cs-main">
      <section>{result}</section>
      <section><h2>What it is</h2><p>{e(c['what'])}</p></section>
      <section><h2>What we built</h2><ul class="takes">{''.join(f'<li>{e(b)}</li>' for b in c['built'])}</ul></section>
      {f'<section><h2>More screens</h2><div class="shots">{shots}</div></section>' if shots else ''}
    </article>
    <aside class="cs-side">
      <div class="side-card">
        <h3>Building something like {e(p['name'])}?</h3>
        <p>Talk to the person who would lead your work. Free, 30 minutes, no pitch.</p>
        <a class="btn btn-primary" href="{book}">Talk to Pilotory</a>
        <ul><li>Code in your GitHub from day one</li><li>A working demo every week</li><li>Fixed quote, paid by milestone</li><li>NDA on request</li></ul>
      </div>
      <a class="next" href="/work/{nxt['slug']}"><small>Next project</small><b>{e(nxt['name'])}: {e(nxt['kind'])}</b></a>
      <a class="next" href="/work/"><small>All work</small><b>See every product we've built</b></a>
    </aside>
  </div>
</div>
</main>
""" + how_and_cta(book) + "\n" + bottom(book)
    return out

os.makedirs(os.path.join(SITE, "work"), exist_ok=True)
open(os.path.join(SITE, "work", "index.html"), "w", encoding="utf-8").write(index_page())
for p in P:
    if p.get("case"):
        open(os.path.join(SITE, "work", p["slug"] + ".html"), "w", encoding="utf-8").write(case_page(p))
print("built", 1 + sum(1 for p in P if p.get("case")), "pages")
