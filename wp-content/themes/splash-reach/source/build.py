#!/usr/bin/env python3
"""Builds the static Splash Reach site into ./site from shared partials + data.py.
Run:  python3 build.py   (then open site/index.html)"""
import json, math, random, os, itertools, html
from data import *

_HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(_HERE) if os.path.basename(_HERE) == "source" else os.path.join(_HERE, "site")
ICON_INNER = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon_inner.svg")).read()
PHONE = "+91 98408 55590"
WA = "https://wa.me/919840855590"
EMAIL = "hello@splashreach.com"  # GUESS — confirm the real mailbox
ADDRESS = "4/5 (Old 9/5), School VII Street, Jafferkhanpet, Chennai 600 083"
PARENT = "https://tresundios.in"


def icon(cls="sr-icon", fx=False, label="Splash Reach"):
    extra = '<g class="fx" transform="matrix(0.93,0,0,0.93,18.38,32.17)"></g>' if fx else ""
    return (f'<svg class="{cls}" viewBox="8 14 232 210" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'{extra}{ICON_INNER}</svg>')


# ---------- organic paint splats ----------
def paint(color, seed, cls="paint", extra=""):
    rnd = random.Random(seed)
    n = 9
    pts = []
    for i in range(n):
        a = (i + rnd.uniform(-.25, .25)) / n * math.tau
        r = rnd.uniform(52, 74) * (1.35 if rnd.random() < .3 else 1)
        pts.append((100 + r * math.cos(a), 100 + r * math.sin(a)))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    dots = ""
    for _ in range(5):
        a = rnd.uniform(0, math.tau); r = rnd.uniform(92, 118); s = rnd.uniform(3, 9)
        dots += f'<circle cx="{100 + r * math.cos(a):.1f}" cy="{100 + r * math.sin(a):.1f}" r="{s:.1f}"/>'
    return f'<svg class="{cls}" {extra} viewBox="-30 -30 260 260" aria-hidden="true" fill="{color}"><path d="{d}Z"/>{dots}</svg>'


STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 0c.6 6.4 5.6 11.4 12 12-6.4.6-11.4 5.6-12 12-.6-6.4-5.6-11.4-12-12C6.4 11.4 11.4 6.4 12 0z"/></svg>'

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services", [
        ("services.html#starter", "Website + Business Email", "The starter pack"),
        ("services.html#seo", "SEO", "Google, Maps and AI search"),
        ("services.html#smm", "Social media", "Tamil + English content"),
        ("services.html#ppc", "PPC ads", "Google and Meta ads"),
        ("services.html#content", "Content marketing", "Blogs, newsletters, guides"),
    ]),
    ("pricing.html", "Pricing"),
    ("industries.html", "Who we help"),
    ("case-studies.html", "Work"),
    ("blog.html", "Insights", [
        ("blog.html", "Blog", "Ideas for growing businesses"),
        ("resources.html", "Resources", "Guides, checklists, templates"),
        ("case-studies.html", "Case studies", "Results from real projects"),
    ]),
    ("about.html", "About"),
]


def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#101827">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/brand/og-image.png">
<link rel="icon" type="image/png" sizes="32x32" href="assets/brand/favicon-32.png">
<link rel="icon" type="image/svg+xml" href="assets/brand/splash-reach-icon.svg">
<link rel="apple-touch-icon" href="assets/brand/favicon-180.png">
<link href="assets/vendor/fonts/fonts.css" rel="stylesheet">
<link href="assets/vendor/bootstrap.min.css" rel="stylesheet">
<link href="assets/vendor/bootstrap-icons/bootstrap-icons.min.css" rel="stylesheet">
<link href="assets/css/splash.css" rel="stylesheet">
<script>
(function(d){{d.classList.add('js');
if(window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
try{{if(!sessionStorage.getItem('sr-seen')||sessionStorage.getItem('sr-trans')){{d.classList.add('is-loading');}}
sessionStorage.setItem('sr-seen','1');sessionStorage.removeItem('sr-trans');}}catch(e){{}}}})(document.documentElement);
</script>
</head>
<body data-page="{page}">
<a class="visually-hidden-focusable position-absolute top-0 start-0 m-2 btn btn-dark" href="#main">Skip to content</a>
<div class="wipe" aria-hidden="true"><i></i><i></i><i></i>{icon("sr-icon wipe-icon", label="")}</div>
<div class="scroll-progress" aria-hidden="true"></div>
<div class="cursor-dot" aria-hidden="true"></div><div class="cursor-ring" aria-hidden="true"></div>
{navbar(page)}
<main id="main">
"""


def navbar(page):
    items = ""
    for entry in NAV:
        href, label = entry[0], entry[1]
        active = " active" if href == page else ""
        if len(entry) == 3:
            sub = "".join(f'<li><a class="dropdown-item" href="{h}">{l}<small>{s}</small></a></li>' for h, l, s in entry[2])
            items += (f'<li class="nav-item dropdown"><a class="nav-link dropdown-toggle{active}" href="{href}" role="button" '
                      f'data-bs-toggle="dropdown" aria-expanded="false">{label}</a><ul class="dropdown-menu">{sub}</ul></li>')
        else:
            items += f'<li class="nav-item"><a class="nav-link{active}" href="{href}">{label}</a></li>'
    return f"""<nav class="sr-nav navbar navbar-expand-lg" aria-label="Main">
  <div class="container">
    <a class="brand navbar-brand" href="index.html" aria-label="Splash Reach home">{icon()}
      <span><span class="brand-word">SPLASH <b>REACH</b></span><span class="brand-sub">A TRESUNDIOS COMPANY</span></span></a>
    <button class="nav-toggle d-lg-none" type="button" data-bs-toggle="collapse" data-bs-target="#nav" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span></button>
    <div class="collapse navbar-collapse" id="nav">
      <ul class="navbar-nav mx-auto">{items}</ul>
      <a class="btn-splash pink" href="contact.html#check" data-magnetic>Free Google check <i class="bi bi-arrow-right"></i></a>
    </div>
  </div>
</nav>"""


def cta_block():
    return f"""
<section class="section-sm">
  <div class="container">
    <div class="cta-splash grain" data-reveal="clip">
      {paint("#F52F67", 7, "paint a", 'data-speed="1.2" data-rot="40"')}{paint("#08BBD5", 3, "paint b", 'data-speed="-0.8" data-rot="-30"')}
      <div class="ripples" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="row g-5 align-items-end position-relative">
        <div class="col-lg-7">
          <span class="eyebrow on-dark" style="color:rgba(255,255,255,.6)">Free, no obligation</span>
          <h2 class="mt-3 mb-4" data-split>Ready to make <span class="serif t-cyan">a splash?</span></h2>
          <p class="lead-lg" style="color:rgba(255,255,255,.7)">Share your website, store or Instagram page. Within 24 hours we send a short, practical review with three priority fixes, and which plan (if any) fits.</p>
        </div>
        <div class="col-lg-5 on-dark" style="background:transparent">
          <div class="free-check">
            <h3 class="h4 mb-3">Free Google check</h3>
            <p class="small mb-4" style="color:rgba(255,255,255,.7)">We check how your business shows up on Google and send you 3 specific fixes.</p>
            <div class="d-flex flex-wrap gap-2">
              <a class="btn-splash" href="{WA}?text=Hi%20Splash%20Reach%2C%20I%27d%20like%20a%20free%20Google%20check" target="_blank" rel="noopener" data-magnetic><i class="bi bi-whatsapp"></i> WhatsApp us</a>
              <a class="btn-ghost" href="contact.html">Send details <i class="bi bi-arrow-right"></i></a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>"""


def footer(extra_js=""):
    return f"""</main>
<footer class="sr-footer on-dark">
  <div class="container position-relative">
    <div class="row g-5">
      <div class="col-lg-4">
        <a class="brand" href="index.html">{icon()}<span><span class="brand-word">SPLASH <b>REACH</b></span><span class="brand-sub" style="color:rgba(255,255,255,.55)">SPLASH MARKETING</span></span></a>
        <p class="mt-4 small" style="max-width:22rem">Websites, business email, SEO, social media, ads and content for clinics, studios, schools and small businesses in Chennai and across Tamil Nadu.</p>
        <div class="social mt-3">
          <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="bi bi-whatsapp"></i></a>
          <a href="#" aria-label="Instagram (link to add)"><i class="bi bi-instagram"></i></a>
          <a href="#" aria-label="LinkedIn (link to add)"><i class="bi bi-linkedin"></i></a>
          <a href="#" aria-label="YouTube (link to add)"><i class="bi bi-youtube"></i></a>
        </div>
      </div>
      <div class="col-6 col-lg-2"><h6>Services</h6><ul>
        <li><a class="link-u" href="services.html#starter">Website + Email</a></li><li><a class="link-u" href="services.html#seo">SEO</a></li>
        <li><a class="link-u" href="services.html#smm">Social media</a></li><li><a class="link-u" href="services.html#ppc">PPC ads</a></li>
        <li><a class="link-u" href="services.html#content">Content marketing</a></li></ul></div>
      <div class="col-6 col-lg-2"><h6>Company</h6><ul>
        <li><a class="link-u" href="about.html">About</a></li><li><a class="link-u" href="pricing.html">Pricing</a></li>
        <li><a class="link-u" href="industries.html">Who we help</a></li><li><a class="link-u" href="case-studies.html">Case studies</a></li>
        <li><a class="link-u" href="blog.html">Blog</a></li><li><a class="link-u" href="resources.html">Resources</a></li></ul></div>
      <div class="col-lg-4"><h6>Talk to us</h6><ul>
        <li><a class="link-u" href="{WA}" target="_blank" rel="noopener"><i class="bi bi-whatsapp me-2"></i>{PHONE}</a></li>
        <li><a class="link-u" href="mailto:{EMAIL}"><i class="bi bi-envelope me-2"></i>{EMAIL}</a></li>
        <li><i class="bi bi-geo-alt me-2"></i>{ADDRESS}</li></ul></div>
    </div>
    <a class="parent-band" href="{PARENT}" target="_blank" rel="noopener"><span>A digital marketing vertical of</span><img src="assets/brand/tresundios-logo-white.png" alt="Tresundios" width="200" height="38"><i class="bi bi-arrow-up-right"></i></a>
    <div class="footer-giant" aria-hidden="true">Make a <b>splash.</b></div>
    <div class="legal d-flex flex-wrap justify-content-between gap-3">
      <span>© <span class="year">2026</span> Splash Reach, a digital marketing vertical of <a href="{PARENT}" target="_blank" rel="noopener">Tresundios Software Products and Services Pvt. Ltd.</a></span>
      <span>DPIIT-recognised · GST-registered · All prices excl. GST</span>
    </div>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><i class="bi bi-whatsapp"></i></a>
<script src="assets/vendor/bootstrap.bundle.min.js" defer></script>
<script src="assets/vendor/gsap.min.js" defer></script>
<script src="assets/vendor/ScrollTrigger.min.js" defer></script>
{extra_js}
<script src="assets/js/splash.js" defer></script>
</body>
</html>"""


def page_hero(eyebrow, title, lead, crumb, art_color="#08BBD5", seed=1):
    return f"""
<header class="page-hero">
  {paint(art_color, seed, "paint", 'data-speed="1" data-rot="60"')}
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb" data-reveal><a href="index.html">Home</a> / {crumb}</nav>
    <span class="eyebrow mt-4" data-reveal>{eyebrow}</span>
    <h1 data-split>{title}</h1>
    <p class="lead-lg" data-reveal data-delay=".15">{lead}</p>
  </div>
</header>"""


def marquee(words, cls="tilt"):
    item = "".join(f'<span class="marquee-item">{w}{STAR}</span>' for w in words)
    return f'<div class="marquee {cls}" aria-hidden="true"><div class="marquee-track">{item}{item}</div></div>'


def check(t):
    return f'<li><i class="bi bi-check2-circle"></i><span>{t}</span></li>'


def price_card(name, price, feats, unit, tag=None, feature=False, cta="Get started", href="contact.html", note=None):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    btn = "btn-splash pink" if feature else "btn-ghost"
    n = f'<p class="small t-slate mb-0">{note}</p>' if note else ""
    return f"""<div class="col-md-6 col-lg-4"><div class="price-card{' feature' if feature else ''}" data-tilt>{t}
      <h3>{name}</h3>{n}<div class="price">{inr(price)}<small> {unit}</small></div>
      <ul>{''.join(check(f) for f in feats)}</ul>
      <a class="{btn}" href="{href}">{cta} <i class="bi bi-arrow-right"></i></a></div></div>"""


# ---------- shared content ----------
AUDIENCES = [
    {"key": "health", "title": "Healthcare clinics", "color": "#08BBD5", "dark": False,
     "big": "Patients search before they call.",
     "body": "Dental, physio, skin, diagnostics and multi-speciality clinics. We make sure you show up for “near me” searches, look trustworthy on Google, and make booking an appointment one tap away.",
     "tags": ["Google Business Profile", "Reviews", "Appointment booking", "Local SEO", "WhatsApp reminders", "Policy-safe ads"]},
    {"key": "events", "title": "Event & photography", "color": "#F52F67", "dark": False,
     "big": "Your portfolio is your pitch.",
     "body": "Wedding photographers, event planners, studios and decorators. Reels that stop the scroll, a portfolio site that loads fast, and Meta lead ads timed for the wedding and festival seasons.",
     "tags": ["Instagram reels", "Portfolio website", "Meta lead ads", "Seasonal campaigns", "Influencer collabs"]},
    {"key": "edu", "title": "Education", "color": "#753DE6", "dark": False,
     "big": "Win parents' trust before admissions open.",
     "body": "Schools, colleges, coaching centres and study-abroad consultants. Admission-season campaigns, course landing pages and content that answers parents' and students' questions in Tamil and English.",
     "tags": ["Admissions campaigns", "Course landing pages", "Google Ads", "YouTube", "Parent newsletters"]},
    {"key": "smb", "title": "Small business owners", "color": "#FFB52E", "dark": True,
     "big": "Small business. Big-brand presence.",
     "body": "Restaurants, salons, retailers, builders and local services. A proper website with your own business email, a Google profile that gets found, and ads that bring enquiries, not just clicks.",
     "tags": ["Website + email", "Google Maps", "WhatsApp catalogue", "Local ads", "Festival offers"]},
]

STEPS = [
    ("Discover", "A free consultation to understand your business, customers, competitors and budget. You leave with clear next steps, whether or not you hire us."),
    ("Plan & design", "A clear proposal with fixed pricing. Then brand, content and page designs for your approval before anything is built."),
    ("Build & launch", "We build the site, set up tracking, write the content and launch the campaigns. Weekly updates and one point of contact throughout."),
    ("Measure & grow", "We track reach, enquiries and bookings, and keep improving every month with a plain-English report and a review call."),
]

WORK = [
    {"t": "Maria Beauty Care", "d": "Salon website with online appointment booking and a portfolio gallery. Nagercoil.", "tags": ["web", "branding"], "c": "#F52F67", "m": "MB", "k": "Web · Branding"},
    {"t": "The Delightful Pantry", "d": "Logo, brochure, merch and a WooCommerce store for a botanical syrup brand. Australia.", "tags": ["ecommerce", "branding"], "c": "#FFB52E", "m": "DP", "k": "E-commerce · Brand"},
    {"t": "St. Anne's Church", "d": "Bilingual Tamil and English parish website with live-streamed Mass, since 1910.", "tags": ["web"], "c": "#753DE6", "m": "SA", "k": "Web · Tamil + English"},
    {"t": "RoboMed Innovations", "d": "B2B medical device website redesign with device portfolio pages. Six weeks.", "tags": ["web", "health"], "c": "#08BBD5", "m": "RM", "k": "Web · Healthcare"},
    {"t": "LàmViệc360", "d": "Brand identity with a 33-page brand guideline for a Vietnamese job portal.", "tags": ["branding"], "c": "#FF5638", "m": "LV", "k": "Branding"},
    {"t": "Life Insurance NI", "d": "Lead-generation landing page for a UK insurance adviser. Ongoing.", "tags": ["leads", "web"], "c": "#101827", "m": "NI", "k": "Lead generation"},
    {"t": "Beyon Education", "d": "Study-abroad web platform for a Netherlands education consultancy. Five months.", "tags": ["web", "edu"], "c": "#753DE6", "m": "BE", "k": "Web · Education"},
    {"t": "TEF Kuwait Walkathon", "d": "Flutter app with step tracking and live leaderboards for a 30-day community challenge.", "tags": ["events", "app"], "c": "#F52F67", "m": "TW", "k": "Events · App"},
    {"t": "UptownIndia UK", "d": "Tea e-commerce store built in three months.", "tags": ["ecommerce"], "c": "#FF5638", "m": "UI", "k": "E-commerce"},
]


def work_card(w, col="col-md-6 col-lg-4", soon=False):
    s = '<span class="soon">Full story soon</span>' if soon else ""
    return f"""<div class="{col} filter-item" data-tags="{' '.join(w['tags'])}"><a class="work-card" href="{PARENT}/work/" target="_blank" rel="noopener" data-tilt>
      <div class="work-art" style="--c:{w['c']}">{s}{paint('#ffffff', hash(w['t']) % 97, 'paint')}<span class="mono">{w['m']}</span></div>
      <div class="work-body"><div class="tags"><span>{w['k']}</span><span class="by"><img src="assets/brand/tresundios-icon.png" alt="" width="14" height="13">Tresundios</span></div><h3>{w['t']}</h3><p>{w['d']}</p></div></a></div>"""


FAQ = [
    ("Are these prices final?", "They are our launch proposals for Chennai and Tamil Nadu businesses, in INR and excluding 18% GST. Every quote is confirmed in writing after a free call, and the price you sign is the price you pay."),
    ("Is ad spend included in PPC plans?", "No. Your Google or Meta ad budget is paid directly to Google or Meta from your own account, so you always see where every rupee goes. Our fee covers strategy, setup, creatives, tracking and optimisation."),
    ("What is the minimum commitment?", "Monthly plans run for a minimum of 3 months, because SEO, social and ads need time to learn and compound. After that, it's month to month."),
    ("Who owns the website, domain and ad accounts?", "You do. Domain, website, business email, Google Business Profile and ad accounts are set up in your name. We are added as managers."),
    ("Can you post in Tamil as well as English?", "Yes. Content is written by people who know local customers, in Tamil, English, or both."),
    ("How quickly do you reply?", "Within 24 hours on working days. WhatsApp is usually fastest, and you can book a free 30-minute call any time."),
]


def faq_block(items=FAQ, id_="faq"):
    rows = ""
    for i, (q, a) in enumerate(items):
        rows += f"""<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#{id_}{i}" aria-expanded="false">{q}</button></h3>
        <div id="{id_}{i}" class="accordion-collapse collapse" data-bs-parent="#{id_}"><div class="accordion-body">{a}</div></div></div>"""
    return f'<div class="accordion faq" id="{id_}">{rows}</div>'


def svc_card(num, key, title, desc, items, accent, icon_cls, frm, href):
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f"""<div class="col-md-6 col-xl-4"><a class="svc-card" href="{href}" style="--accent:{accent}">
      <span class="num">{num}</span><span class="from">from {frm}</span>
      <span class="ico"><i class="bi {icon_cls}"></i></span>
      <h3>{title}</h3><p>{desc}</p><ul>{lis}</ul>
      <span class="go">Explore <i class="bi bi-arrow-right"></i></span></a></div>"""


SVC_CARDS = [
    ("01", "starter", "Website + Business Email", "Your starter pack: a fast, mobile-first website and professional email on your own domain, live in a week.", ["5-page website", "5 email IDs @yourbusiness", "Domain, hosting, SSL"], "#FFB52E", "bi-window-stack", inr(STARTER["price"]), "services.html#starter"),
    ("02", "seo", "SEO & local search", "Be the first name customers see on Google, Maps and now AI search, for the words they actually type.", ["Google Business Profile", "Keyword and on-page SEO", "AI search optimisation"], "#08BBD5", "bi-search", inr(SERVICES[0]["tiers"][0][0]) + "/mo", "services.html#seo"),
    ("03", "smm", "Social media marketing", "Consistent, local-first content in Tamil and English that builds trust before customers call.", ["Content calendar", "Reels and carousels", "Community replies"], "#F52F67", "bi-chat-heart", inr(SERVICES[1]["tiers"][0][0]) + "/mo", "services.html#smm"),
    ("04", "ppc", "PPC: Google & Meta ads", "Tracking-first campaigns that turn ad clicks into qualified enquiries, calls and WhatsApp chats.", ["Google Search & Maps ads", "Instagram & Facebook ads", "Conversion tracking"], "#FF5638", "bi-cursor", inr(SERVICES[2]["tiers"][0][0]) + "/mo", "services.html#ppc"),
    ("05", "content", "Content marketing", "Blogs, newsletters and guides that answer your customers' questions and rank for them.", ["SEO articles", "Email newsletters", "Lead magnets"], "#753DE6", "bi-pen", inr(SERVICES[3]["tiers"][0][0]) + "/mo", "services.html#content"),
    ("06", "wa", "WhatsApp & automation", "Instant replies, reminders and follow-ups, so no enquiry goes cold while you're busy.", ["WhatsApp Business setup", "Auto-replies and broadcasts", "CRM and lead tracking"], "#101827", "bi-whatsapp", "₹9,999", "contact.html"),
]


# ======================================================================
def page_index():
    trust = "".join(f'<span><i class="bi {i}"></i>{t}</span>' for i, t in [
        ("bi-award-fill", "DPIIT-recognised"),
        ("bi-translate", "Tamil + English"), ("bi-geo-alt-fill", "Chennai")])
    aud = ""
    for i, a in enumerate(AUDIENCES):
        tags = "".join(f"<li>{t}</li>" for t in a["tags"])
        aud += f"""<article class="aud-panel{' dark-text' if a['dark'] else ''}" style="--c:{a['color']}">
          {paint('#ffffff' if not a['dark'] else '#101827', 20 + i, 'blob')}
          <span class="idx">0{i + 1} / 04 · {a['title'].upper()}</span>
          <h3 class="big">{a['big']}</h3><p>{a['body']}</p><ul>{tags}</ul>
          <a class="link-arrow mt-4" href="industries.html#{a['key']}" style="color:inherit">See how we help <i class="bi bi-arrow-up-right"></i></a></article>"""
    steps = "".join(f'<div class="step"><span class="dot">0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
    cards = "".join(svc_card(*c) for c in SVC_CARDS)
    work = "".join(work_card(w) for w in WORK[:3])
    whys = [("20 yrs", "of software engineering behind every site and campaign.", "#08BBD5"),
            ("தமிழ் + EN", "Content made for local customers, in the language they think in.", "#F52F67"),
            ("100%", "You own it all: domain, website, email and ad accounts.", "#FFB52E"),
            ("DPIIT", "A registered, DPIIT-recognised and GST-registered company.", "#753DE6")]
    why = "".join(f'<div class="col-sm-6 col-lg-3"><div class="why" style="--accent:{c}"><span class="bar"></span><div class="k">{k}</div><p>{p}</p></div></div>' for k, p, c in whys)
    s = STARTER
    body = f"""
<section class="hero">
  {paint('#FFB52E', 11, 'paint p1', 'data-speed="1.5" data-rot="90"')}{paint('#08BBD5', 5, 'paint p2', 'data-speed="-1" data-rot="-60"')}
  <div class="container">
    <div class="row align-items-center g-5">
      <div class="col-lg-7 position-relative" style="z-index:2">
        <span class="eyebrow" data-reveal>Splash Marketing · Chennai</span>
        <h1 data-split>Make a splash. <span class="t-pink">Reach</span> <span class="serif">beyond.</span></h1>
        <p class="lead-lg" data-reveal data-delay=".1">Small business, big-brand presence. Websites, business email, SEO, social media, ads and content that turn attention into enquiries for
          <span class="rotator" aria-label="clinics, photographers, schools and small businesses"><span class="t-cyan">healthcare clinics.</span><span class="t-pink">event &amp; photo studios.</span><span class="t-purple">schools &amp; colleges.</span><span class="t-orange">small business owners.</span></span></p>
        <div class="d-flex flex-wrap gap-3 mt-4" data-reveal data-delay=".2">
          <a class="btn-splash" href="pricing.html" data-magnetic>See packages <i class="bi bi-arrow-right"></i></a>
          <a class="btn-ghost" href="contact.html#check">Get a free Google check</a>
        </div>
        <div class="hero-trust" data-reveal data-delay=".3"><span><img src="assets/brand/tresundios-icon.png" alt="" width="18" height="17">A Tresundios company</span>{trust}</div>
      </div>
      <div class="col-lg-5" data-reveal="scale">
        <div class="hero-art">
          <div class="halo"></div><div class="orbit"></div>
          {icon("sr-icon", fx=True, label="Splash Reach megaphone sending colour ripples")}
          <span class="chip-float c1"><i class="dot" style="background:#08BBD5"></i>+ Google Maps calls</span>
          <span class="chip-float c2"><i class="dot" style="background:#F52F67"></i>Reels that reach</span>
          <span class="chip-float c3"><i class="dot" style="background:#FFB52E"></i>WhatsApp enquiries</span>
        </div>
      </div>
    </div>
  </div>
  <div class="scroll-cue d-none d-md-flex">Scroll<i></i></div>
</section>

{marquee(['Websites', '<span class="serif">Business email</span>', 'SEO', '<span class="serif">Social media</span>', 'Google Ads', '<span class="serif">Meta Ads</span>', 'Content', '<span class="serif">WhatsApp</span>'])}
{marquee(['Make a splash', 'Reach beyond', 'Get found', 'Get enquiries', 'Tamil + English', 'Chennai'], 'alt')}

<section class="section">
  <div class="container">
    <div class="row g-5 align-items-end mb-5">
      <div class="col-lg-7"><span class="eyebrow" data-reveal>What we do</span>
        <h2 class="h-section mt-3" data-split>Six services. <span class="serif">One</span> growth system.</h2></div>
      <div class="col-lg-5"><p class="lead-lg" data-reveal>Start with a website and business email, then add the channels that bring customers. Buy one service or combine them and save up to 20%.</p></div>
    </div>
    <div class="row g-4" data-reveal="stagger">{cards}</div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="starter-hero grain" data-reveal="clip">
      {paint('#F52F67', 9, 'paint', 'data-speed="1" data-rot="45"')}
      <div class="row g-5 align-items-center position-relative">
        <div class="col-lg-6">
          <span class="proposal-note"><i class="bi bi-stars"></i> New · Starter pack</span>
          <h2 class="h-section mt-3 mb-3" data-split>Business website <span class="serif t-yellow">+</span> business email.</h2>
          <p style="color:rgba(255,255,255,.7)">Everything a new or offline business needs to look established online, for one price and live in 7 working days.</p>
          <div class="price">{inr(s['price'])}<small style="color:rgba(255,255,255,.55)"> one-time</small></div>
          <p class="small mb-4" style="color:rgba(255,255,255,.6)">Only {inr(s['bundled'])} with any 3-month marketing plan · renews from {inr(s['renewal'])}/yr</p>
          <a class="btn-splash pink" href="pricing.html#starter" data-magnetic>Start with Splash Starter <i class="bi bi-arrow-right"></i></a>
        </div>
        <div class="col-lg-6"><ul class="m-0">{''.join(f'<li><i class="bi bi-check2-circle"></i><span>{f}</span></li>' for f in s['features'])}</ul></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container mb-5">
    <span class="eyebrow" data-reveal>Who we help</span>
    <h2 class="h-section mt-3" data-split>Built for the businesses <span class="serif">Chennai</span> runs on.</h2>
  </div>
  <div class="aud-wrap"><div class="aud-track">{aud}</div></div>
</section>

<section class="section on-dark grain">
  <div class="container position-relative">
    <div class="row g-5">
      <div class="col-lg-5">
        <span class="eyebrow">How we work</span>
        <h2 class="h-section mt-3 mb-4" data-split>From first call to <span class="serif t-cyan">launch day.</span></h2>
        <p class="lead-lg">One team, one point of contact, fixed pricing. You see designs before we build and a report every month after.</p>
        <div class="row g-4 mt-4">
          <div class="col-6 stat"><div class="stat-num"><span data-count="24">24</span><sup>h</sup></div><p>reply time on enquiries</p></div>
          <div class="col-6 stat"><div class="stat-num"><span data-count="7">7</span><sup>days</sup></div><p>to launch a Splash Starter site</p></div>
          <div class="col-6 stat"><div class="stat-num"><span data-count="17">17</span><sup>+</sup></div><p>projects shipped by Tresundios</p></div>
          <div class="col-6 stat"><div class="stat-num"><span data-count="20">20</span><sup>%</sup></div><p>max bundle saving</p></div>
        </div>
      </div>
      <div class="col-lg-6 offset-lg-1"><div class="process"><div class="process-line"><i></i></div>{steps}</div></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="row g-5 mb-5 align-items-end">
      <div class="col-lg-7"><span class="eyebrow" data-reveal>Why Splash Reach</span>
        <h2 class="h-section mt-3" data-split>Agency polish. <span class="serif">Local</span> prices.</h2></div>
      <div class="col-lg-5"><p class="lead-lg" data-reveal>We don't shrink enterprise solutions for small businesses. Every plan is designed for SME budgets and timelines from day one, so every rupee does a job.</p></div>
    </div>
    <div class="row g-4" data-reveal="stagger">{why}</div>
  </div>
</section>

<section class="section bg-paper-2">
  <div class="container">
    <div class="d-flex flex-wrap justify-content-between align-items-end gap-3 mb-5">
      <div><span class="eyebrow" data-reveal>Selected work</span><h2 class="h-section mt-3 mb-0" data-split>Work from <span class="serif">our studio.</span></h2>
        <p class="by-line mt-3 mb-0" data-reveal>Built by our parent company <a href="{PARENT}" target="_blank" rel="noopener"><img class="t-logo" src="assets/brand/tresundios-logo.png" alt="Tresundios" width="240" height="45"></a></p></div>
      <a class="link-arrow" href="case-studies.html" data-reveal>All case studies <i class="bi bi-arrow-up-right"></i></a>
    </div>
    <div class="row g-4">{work}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="row justify-content-center"><div class="col-lg-10 text-center">
      <span class="eyebrow" data-reveal>Client words</span>
      <p class="quote-big mt-4" data-split>“Really took the time to <span class="serif t-pink">understand my vision.</span>”</p>
      <p class="t-slate mt-4" data-reveal>Ronith Vijay · Business owner, digital services · Tresundios client</p>
    </div></div>
  </div>
</section>

<section class="section-sm">
  <div class="container"><div class="row g-5">
    <div class="col-lg-4"><span class="eyebrow" data-reveal>FAQ</span><h2 class="h-section mt-3" data-split>Good <span class="serif">questions.</span></h2>
      <p class="t-slate" data-reveal>Something else? <a class="link-u" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a>.</p></div>
    <div class="col-lg-8" data-reveal>{faq_block()}</div>
  </div></div>
</section>
{cta_block()}"""
    return (head("Splash Reach — Digital marketing in Chennai | Make a Splash. Reach Beyond.",
                 "Splash Reach, a Tresundios company: websites with business email, SEO, social media, Google & Meta ads and content marketing for clinics, photographers, schools and small businesses in Chennai.", "index.html")
            + body + footer())


# ======================================================================
def services_page():
    s = STARTER
    blocks = ""
    for i, sv in enumerate(SERVICES):
        tiers = ""
        for t, (p, feats) in enumerate(sv["tiers"]):
            tiers += f"""<div class="col-md-4"><div class="tier{' pop' if t == 1 else ''}"><h4><i class="bi {sv['icon']}" style="color:{sv['color']}"></i>{TIER_NAMES[t]}</h4>
              <div class="p">{inr(p)}<small> /month</small></div><ul>{''.join(f'<li>{f}</li>' for f in feats)}</ul></div></div>"""
        intro = {
            "seo": ("Get found on Google, Maps and AI search.", "Local SEO, Google Business Profile, on-page and technical fixes, quality links and, for growing brands, optimisation for ChatGPT and Gemini answers. Built around the words your customers actually type, in Tamil and English."),
            "smm": ("Build visibility and trust with local-first content.", "Planned content across Instagram, Facebook, LinkedIn and YouTube, so local customers find and trust you before they call. Calendars and designs are approved by you before anything goes live."),
            "ppc": ("Turn ad clicks into qualified enquiries.", "Google and Meta campaigns that start with tracking, so you see which ads create enquiries, calls and WhatsApp chats, not just clicks. Your ad budget is paid directly to Google or Meta."),
            "content": ("Answer customers' questions before they ask.", "SEO blog articles, newsletters and downloadable guides that rank on Google, feed your social channels and give your sales conversations something to point to."),
        }[sv["key"]]
        blocks += f"""
<section class="section-sm" id="{sv['key']}">
  <div class="container">
    <div class="row g-5">
      <div class="col-lg-4">
        <span class="eyebrow" data-reveal>0{i + 2} · {sv['long']}</span>
        <h2 class="mt-3 mb-3" style="font-size:clamp(2rem,4vw,3.2rem)" data-split>{intro[0]}</h2>
        <p class="t-slate" data-reveal>{intro[1]}</p>
        <a class="link-arrow mt-2" href="pricing.html#builder" data-reveal>Add {sv['name']} to a bundle <i class="bi bi-arrow-up-right"></i></a>
      </div>
      <div class="col-lg-8"><div class="row g-3 svc-tiers" data-reveal="stagger">{tiers}</div></div>
    </div>
  </div>
</section><hr class="container my-0 opacity-25">"""
    cards = "".join(svc_card(*c) for c in SVC_CARDS)
    body = page_hero("Services", 'Everything your business <span class="serif t-pink">needs online.</span>',
                     "Five integrated services from one accountable studio, starting with the essentials: a website and business email on your own domain.", "Services", "#FF5638", 12) + f"""
<section class="section-sm"><div class="container"><div class="row g-4" data-reveal="stagger">{cards}</div></div></section>
{marquee(['Spark', '<span class="serif">Wave</span>', 'Surge', '<span class="serif">Three tiers, every service</span>'])}
<section class="section-sm" id="starter">
  <div class="container">
    <div class="starter-hero grain" data-reveal="clip">
      {paint('#08BBD5', 14, 'paint', 'data-speed="1" data-rot="45"')}
      <div class="row g-5 align-items-center position-relative">
        <div class="col-lg-6">
          <span class="eyebrow" style="color:rgba(255,255,255,.6)">01 · Starter pack</span>
          <h2 class="h-section mt-3 mb-3" data-split>{s['name']}: <span class="serif t-yellow">{s['tagline']}.</span></h2>
          <p style="color:rgba(255,255,255,.7)">High-converting, mobile-first websites with clear calls to action, enquiry and booking flows, and tracking built in from day one, plus professional email so customers see you@yourbusiness.com instead of a Gmail address.</p>
          <div class="price">{inr(s['price'])}<small style="color:rgba(255,255,255,.55)"> one-time</small></div>
          <p class="small mb-4" style="color:rgba(255,255,255,.6)">{inr(s['bundled'])} with any 3-month plan · renews from {inr(s['renewal'])}/yr <span class="guess">proposal</span></p>
          <a class="btn-splash pink" href="pricing.html#starter">See all website options <i class="bi bi-arrow-right"></i></a>
        </div>
        <div class="col-lg-6"><ul class="m-0">{''.join(f'<li><i class="bi bi-check2-circle"></i><span>{f}</span></li>' for f in s['features'])}</ul></div>
      </div>
    </div>
  </div>
</section>
{blocks}
{cta_block()}"""
    return head("Services — Splash Reach", "Website + business email starter pack, SEO, social media marketing, PPC ads and content marketing in Chennai.", "services.html") + body + footer()


# ======================================================================
def pricing_page():
    s = STARTER
    data_js = json.dumps({"starter": s, "tierNames": TIER_NAMES, "discount": {str(k): v for k, v in DISCOUNT.items()},
                          "services": [{"key": x["key"], "name": x["name"], "color": x["color"], "icon": x["icon"], "tiers": x["tiers"]} for x in SERVICES]}, ensure_ascii=False)
    webs = "".join(price_card(w["name"], w["price"], w["features"], "one-time", w.get("tag"), w.get("tag") is not None) for w in WEBSITES)
    plans = "".join(price_card(p["name"], p["price"], p["features"], "/month", p.get("tag"), p.get("tag") is not None) for p in PLANS)
    # per-service tier panels
    seg = "".join(f'<button type="button" data-v="{x["key"]}" class="{"on" if i == 0 else ""}">{x["name"]}</button>' for i, x in enumerate(SERVICES))
    panels = ""
    for i, sv in enumerate(SERVICES):
        tiers = "".join(f"""<div class="col-md-4"><div class="tier{' pop' if t == 1 else ''}"><h4><i class="bi {sv['icon']}" style="color:{sv['color']}"></i>{TIER_NAMES[t]}{' <span class="guess" style="background:#101827;color:#fff">best value</span>' if t == 1 else ''}</h4>
            <div class="p">{inr(p)}<small> /month</small></div><ul>{''.join(f'<li>{f}</li>' for f in feats)}</ul></div></div>""" for t, (p, feats) in enumerate(sv["tiers"]))
        panels += f'<div class="row g-3 svc-tiers{"" if i == 0 else " d-none"}" data-svc-panel="{sv["key"]}">{tiers}</div>'
    # builder options
    opts = f"""<div class="opt" data-k="starter" role="checkbox" tabindex="0" style="--accent:#FFB52E"><span class="box"><i class="bi bi-check-lg"></i></span>
        <div><h5>Splash Starter · Website + Business Email</h5><div class="meta">One-time {inr(s['price'])}, or {inr(s['bundled'])} with any monthly service</div></div></div>"""
    for sv in SERVICES:
        tb = "".join(f'<button type="button" data-t="{t}">{TIER_NAMES[t]} · {inr(p)}</button>' for t, (p, _) in enumerate(sv["tiers"]))
        opts += f"""<div class="opt" data-k="{sv['key']}" role="checkbox" tabindex="0" style="--accent:{sv['color']}"><span class="box"><i class="bi bi-check-lg"></i></span>
          <div><h5>{sv['long']}</h5><div class="meta">Monthly · min. 3 months</div><div class="tiers">{tb}</div></div></div>"""
    # presets
    by = {x["key"]: x for x in SERVICES}

    def preset_card(p, feature=False):
        lst, disc, rate = bundle_price(p["items"])
        stripe = "".join(f'<i style="background:{by[k]["color"]}"></i>' for k in p["items"])
        if p.get("starter"):
            stripe = '<i style="background:#FFB52E"></i>' + stripe
        lis = "".join(f'<li>{by[k]["long"]} · {TIER_NAMES[t]}</li>' for k, t in p["items"].items())
        st = f'<li>Splash Starter website + email for {inr(s["bundled"])} one-time</li>' if p.get("starter") else ""
        load = html.escape(json.dumps({"items": p["items"], "starter": bool(p.get("starter"))}))
        cls = ' preset-dark' if feature else ""
        return f"""<div class="col-md-6 col-lg-4"><div class="preset{cls}" data-tilt><div class="stripe">{stripe}</div>
          <h4>{p['name']}</h4><div class="who">{p['who']}</div><ul>{st}{lis}</ul>
          <div class="mt-auto"><span class="guess">save {int(rate * 100)}%</span><div class="p">{inr(disc)}<small> /month</small></div>
          <p class="small t-slate mb-3"><s>{inr(lst)}</s> if bought separately</p>
          <button class="btn-{'splash pink' if feature else 'ghost'} w-100 justify-content-center" type="button" data-load="{load}">Customise this bundle <i class="bi bi-sliders"></i></button></div></div></div>"""
    presets = "".join(preset_card(p, p.get("feature")) for p in PRESETS)
    aud_packs = "".join(preset_card(p) for p in AUDIENCE_PACKS).replace('col-md-6 col-lg-4', 'col-md-6 col-lg-3')
    # all 15 combinations table
    keys = [x["key"] for x in SERVICES]
    rows = ""
    for n in range(1, 5):
        for combo in itertools.combinations(keys, n):
            pills = "".join(f'<span style="background:{by[k]["color"]}">{by[k]["name"]}</span>' for k in combo)
            cells = ""
            for t in range(3):
                lst, disc, rate = bundle_price({k: t for k in combo})
                was = f'<span class="was">{inr(lst)}</span>' if rate else ""
                cells += f"<td>{was}<strong>{inr(disc)}</strong></td>"
            d = f'<span class="disc">−{int(DISCOUNT[n] * 100)}%</span>' if DISCOUNT[n] else '<span class="t-slate small">—</span>'
            rows += f'<tr><td class="pills">{pills}</td><td>{d}</td>{cells}</tr>'
    body = page_hero("Pricing", 'Honest prices. <span class="serif t-cyan">Real</span> results.',
                     "Affordable packages built for Chennai and Tamil Nadu businesses. Start with a website and business email, add the services you need, and save up to 20% when you combine them.", "Pricing", "#FFB52E", 21) + f"""
<section class="section-sm pt-0">
  <div class="container">
    <div class="d-flex flex-wrap gap-2 mb-4" data-reveal>
      <span class="proposal-note"><i class="bi bi-info-circle"></i> All prices in INR, excluding 18% GST</span>
      <span class="proposal-note"><i class="bi bi-megaphone"></i> Ad budget is paid directly to Google or Meta</span>
      <span class="proposal-note"><i class="bi bi-calendar3"></i> Monthly plans: minimum 3 months</span>
    </div>
    <div class="starter-hero grain" id="starter" data-reveal="clip">
      {paint('#FFB52E', 31, 'paint', 'data-speed="1" data-rot="45"')}
      <div class="row g-5 align-items-center position-relative">
        <div class="col-lg-6">
          <span class="eyebrow" style="color:rgba(255,255,255,.6)">Starter pack · new</span>
          <h2 class="h-section mt-3 mb-3" data-split>{s['name']}. <span class="serif t-yellow">{s['tagline']}.</span></h2>
          <div class="price">₹<span data-count="{s['price']}">{s['price']:,}</span><small style="color:rgba(255,255,255,.55)"> one-time</small></div>
          <p class="mb-4" style="color:rgba(255,255,255,.7)"><strong class="text-white">{inr(s['bundled'])}</strong> when you add any monthly service · renews from {inr(s['renewal'])}/yr</p>
          <a class="btn-splash pink" href="#builder" data-magnetic>Build my bundle <i class="bi bi-arrow-down"></i></a>
        </div>
        <div class="col-lg-6"><ul class="m-0">{''.join(f'<li><i class="bi bi-check2-circle"></i><span>{f}</span></li>' for f in s['features'])}</ul></div>
      </div>
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="row g-4 align-items-end mb-4"><div class="col-lg-8"><span class="eyebrow" data-reveal>Website packages</span>
      <h2 class="h-section mt-3 mb-0" data-split>Need a <span class="serif">bigger</span> website?</h2></div>
      <div class="col-lg-4"><p class="t-slate mb-0" data-reveal>One-time · excl. GST. Add 5 business email IDs to any package for ₹2,999/yr.</p></div></div>
    <div class="row g-4" data-reveal="stagger">{webs}</div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="row g-4 align-items-end mb-4"><div class="col-lg-8"><span class="eyebrow" data-reveal>All-in-one growth plans</span>
      <h2 class="h-section mt-3 mb-0" data-split>One plan, <span class="serif">everything</span> handled.</h2></div>
      <div class="col-lg-4"><p class="t-slate mb-0" data-reveal>Per month · minimum 3 months. Starter website {inr(s['bundled'])} with any plan.</p></div></div>
    <div class="row g-4" data-reveal="stagger">{plans}</div>
  </div>
</section>

{marquee(['SEO', '<span class="serif">Social</span>', 'PPC', '<span class="serif">Content</span>', 'Spark', '<span class="serif">Wave</span>', 'Surge'])}

<section class="section-sm">
  <div class="container">
    <div class="row g-4 align-items-end mb-4"><div class="col-lg-7"><span class="eyebrow" data-reveal>Pick a service</span>
      <h2 class="h-section mt-3 mb-0" data-split>Every service, <span class="serif">three</span> sizes.</h2></div>
      <div class="col-lg-5 text-lg-end" data-reveal><div class="seg" id="tier-seg">{seg}</div></div></div>
    <div data-reveal>{panels}</div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="mb-4"><span class="eyebrow" data-reveal>Popular bundles</span>
      <h2 class="h-section mt-3" data-split>Combine and <span class="serif t-pink">save.</span></h2>
      <p class="t-slate" data-reveal>Any 2 services save 10%, any 3 save 15%, all 4 save 20%. Each bundle lists its tiers; switch tiers in the builder below.</p></div>
    <div class="row g-4" data-reveal="stagger">{presets}</div>
    <div class="mt-5 mb-4"><span class="eyebrow" data-reveal>Bundles by industry</span></div>
    <div class="row g-4" data-reveal="stagger">{aud_packs}</div>
  </div>
</section>

<section class="section-sm" id="builder-wrap">
  <div class="container">
    <div class="mb-4"><span class="eyebrow" data-reveal>Bundle builder</span>
      <h2 class="h-section mt-3" data-split>Build <span class="serif">your</span> splash.</h2></div>
    <div class="builder" id="builder" data-reveal style="scroll-margin-top:100px">
      <div class="row g-0">
        <div class="col-lg-7 builder-left">{opts}</div>
        <div class="col-lg-5"><div class="builder-right h-100">
          <span class="eyebrow">Your estimate</span>
          <div id="sum-lines" class="mt-3 mb-4"></div>
          <div class="d-flex justify-content-between align-items-end"><span style="color:rgba(255,255,255,.6)">Monthly</span><div class="sum-total" id="sum-monthly">₹0</div></div>
          <div class="d-flex justify-content-between mt-2" style="color:rgba(255,255,255,.7)"><span>One-time</span><strong id="sum-onetime" class="text-white">₹0</strong></div>
          <div class="d-flex justify-content-between mt-1 mb-3" style="color:rgba(255,255,255,.7)"><span>First 3 months total</span><strong id="sum-3m" class="text-white">₹0</strong></div>
          <span class="save-badge" id="sum-save"></span>
          <a class="btn-splash pink w-100 justify-content-center mt-4" id="sum-wa" href="{WA}" target="_blank" rel="noopener"><i class="bi bi-whatsapp"></i> Send this bundle on WhatsApp</a>
          <p class="small mt-3 mb-0" style="color:rgba(255,255,255,.5)">Estimate in INR excl. GST. Ad spend is separate and paid to Google/Meta.</p>
        </div></div>
      </div>
    </div>
  </div>
</section>

<section class="section-sm">
  <div class="container">
    <div class="mb-4"><span class="eyebrow" data-reveal>Every combination</span>
      <h2 class="h-section mt-3" data-split>All 15 combinations, <span class="serif">priced.</span></h2>
      <p class="t-slate" data-reveal>Monthly price for each mix of services, with every service at the same tier. Mix tiers in the builder above.</p></div>
    <div class="table-responsive" data-reveal>
      <table class="combo-table"><thead><tr><th>Services</th><th>Bundle saving</th><th>All Spark</th><th>All Wave</th><th>All Surge</th></tr></thead><tbody>{rows}</tbody></table>
    </div>
  </div>
</section>

<section class="section-sm"><div class="container"><div class="row g-5">
  <div class="col-lg-4"><span class="eyebrow" data-reveal>Pricing FAQ</span><h2 class="h-section mt-3" data-split>The <span class="serif">fine</span> print.</h2></div>
  <div class="col-lg-8" data-reveal>{faq_block(FAQ[:4], 'pfaq')}</div></div></div></section>
{cta_block()}"""
    extra = f'<script>window.SR_DATA={data_js};</script>\n<script src="assets/js/pricing.js" defer></script>'
    return head("Pricing — Splash Reach | Affordable digital marketing packages in Chennai",
                "Website + business email starter pack from ₹11,999. SEO, social media, PPC and content marketing plans with bundle savings up to 20%.", "pricing.html") + body + footer(extra)


# ======================================================================
def industries_page():
    blocks = ""
    for i, a in enumerate(AUDIENCES):
        tags = "".join(f'<span class="me-2 mb-2 d-inline-block px-3 py-2 rounded-pill" style="background:#fff;border:1px solid var(--line);font-size:.85rem;font-weight:600">{t}</span>' for t in a["tags"])
        pack = next((p for p in AUDIENCE_PACKS if p["who"].split(",")[0].lower()[:5] in a["title"].lower() or (a["key"] == "edu" and p["name"] == "Admissions Season") or (a["key"] == "smb" and p["name"] == "Local Hero") or (a["key"] == "events" and p["name"] == "Shutter & Stage") or (a["key"] == "health" and p["name"] == "Clinic Care")), None)
        lst, disc, rate = bundle_price(pack["items"])
        flip = "order-lg-2" if i % 2 else ""
        blocks += f"""
<section class="section-sm" id="{a['key']}">
  <div class="container"><div class="row g-5 align-items-center">
    <div class="col-lg-6 {flip}" data-reveal="{'right' if i % 2 else 'left'}">
      <div class="aud-panel w-100{' dark-text' if a['dark'] else ''}" style="--c:{a['color']};min-height:440px">
        {paint('#ffffff' if not a['dark'] else '#101827', 40 + i, 'blob')}
        <span class="idx">0{i + 1} · {a['title'].upper()}</span><h2 class="big">{a['big']}</h2>
        <div class="mt-auto"><span class="small" style="opacity:.8">Suggested bundle</span><div style="font-size:2.4rem;font-weight:800;letter-spacing:-.04em">{pack['name']}</div>
        <div style="opacity:.85">{inr(disc)}/month{' + Splash Starter ' + inr(STARTER['bundled']) if pack.get('starter') else ''}</div></div>
      </div>
    </div>
    <div class="col-lg-6">
      <span class="eyebrow" data-reveal>{a['title']}</span>
      <h3 class="mt-3 mb-3" style="font-size:clamp(1.8rem,3.4vw,2.8rem)" data-split>{a['big']}</h3>
      <p class="t-slate" data-reveal>{a['body']}</p>
      <div class="my-4" data-reveal>{tags}</div>
      <a class="btn-splash" href="pricing.html#builder" data-reveal>See the {pack['name']} bundle <i class="bi bi-arrow-right"></i></a>
    </div>
  </div></div>
</section>"""
    body = page_hero("Who we help", 'Made for clinics, studios, <span class="serif t-purple">schools</span> and shops.',
                     "Built for SMEs from the ground up: clinics, schools, coaching centres, photographers, event planners, salons, restaurants and local service businesses.", "Who we help", "#753DE6", 33) + blocks + cta_block()
    return head("Who we help — Splash Reach", "Digital marketing for healthcare clinics, event & photography businesses, education and small business owners in Chennai.", "industries.html") + body + footer()


# ======================================================================
def about_page():
    steps = "".join(f'<div class="step"><span class="dot">0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(STEPS))
    vals = [("Innovation", "Creative solutions, not templates.", "#08BBD5"), ("Quality", "In every project, big or small.", "#F52F67"),
            ("Partnership", "Long-term relationships over one-off jobs.", "#FFB52E"), ("Ownership", "Your domain, your accounts, your data.", "#753DE6")]
    v = "".join(f'<div class="col-sm-6 col-lg-3"><div class="why" style="--accent:{c}"><span class="bar"></span><div class="k" style="font-size:1.6rem">{k}</div><p>{p}</p></div></div>' for k, p, c in vals)
    body = page_hero("About", 'Splash Marketing, <span class="serif t-cyan">by Tresundios.</span>',
                     "Splash Reach is the digital marketing vertical of Tresundios Software Products and Services Pvt. Ltd., a DPIIT-recognised startup incorporated in Chennai in November 2024.", "About", "#08BBD5", 44) + f"""
<section class="section-sm pt-0">
  <div class="container"><div class="row g-5 align-items-center">
    <div class="col-lg-6" data-reveal="scale">
      <video class="w-100 rounded-5 shadow-sm" src="assets/video/splash-reach-logo-reveal.mp4" autoplay muted loop playsinline poster="assets/brand/splash-reach-endframe.png" style="background:#fff"></video>
    </div>
    <div class="col-lg-6">
      <span class="eyebrow" data-reveal>Built for SMEs, from the ground up</span>
      <h2 class="h-section mt-3 mb-4" data-split>We don't shrink enterprise <span class="serif">for small business.</span></h2>
      <p class="t-slate" data-reveal>We design for SME budgets, timelines and growth plans from day one, so every feature has a purpose and every rupee delivers value. Tresundios builds the websites, apps and systems; Splash Reach makes sure customers find them.</p>
      <p class="t-slate" data-reveal>Our mark is a megaphone sending ripples of colour outwards: one clear message, reaching further than you expect. That's the job. <strong>Make a splash. Reach beyond.</strong></p>
    </div>
  </div></div>
</section>
<section class="section-sm"><div class="container"><div class="parent-card" data-reveal="clip">
  <div class="row g-4 align-items-center">
    <div class="col-lg-5"><a href="{PARENT}" target="_blank" rel="noopener"><img src="assets/brand/tresundios-logo.png" alt="Tresundios" class="img-fluid" style="max-width:360px;mix-blend-mode:multiply"></a></div>
    <div class="col-lg-7"><span class="eyebrow">Our parent company</span>
      <p class="mt-3 mb-3 t-slate">Tresundios builds websites, e-commerce stores, apps and automation for SMEs in India and abroad. Splash Reach is its digital marketing vertical: same team, same standards, focused on getting you found and getting you enquiries.</p>
      <a class="link-arrow" href="{PARENT}" target="_blank" rel="noopener">Visit tresundios.in <i class="bi bi-arrow-up-right"></i></a></div>
  </div></div></div></section>
<section class="section-sm"><div class="container"><div class="row g-4" data-reveal="stagger">{v}</div></div></section>
<section class="section on-dark grain"><div class="container position-relative"><div class="row g-5">
  <div class="col-lg-5"><span class="eyebrow">How we work</span><h2 class="h-section mt-3" data-split>One team. <span class="serif t-pink">One</span> point of contact.</h2></div>
  <div class="col-lg-6 offset-lg-1"><div class="process"><div class="process-line"><i></i></div>{steps}</div></div>
</div></div></section>
<section class="section-sm"><div class="container">
  <span class="eyebrow" data-reveal>Leadership</span>
  <div class="row g-4 mt-2" data-reveal="stagger">
    <div class="col-md-6"><div class="why" style="--accent:#F52F67"><span class="bar"></span><div class="k" style="font-size:1.5rem">Navis Michael Bearly J</div><p>Founder & CEO, Tresundios · Strategy, engineering & growth</p></div></div>
    <div class="col-md-6"><div class="why" style="--accent:#08BBD5"><span class="bar"></span><div class="k" style="font-size:1.5rem">Freesie Greta L</div><p>Director · Operations & delivery</p></div></div>
  </div>
  <div class="row g-4 mt-5" data-reveal="stagger">
    <div class="col-6 col-lg-3 stat"><div class="stat-num"><span data-count="2024" data-plain>2024</span></div><p>Chennai launch</p></div>
    <div class="col-6 col-lg-3 stat"><div class="stat-num"><span data-count="2030" data-plain>2030</span></div><p>International offices, starting with Dubai</p></div>
    <div class="col-6 col-lg-3 stat"><div class="stat-num"><span data-count="20">20</span><sup>yrs</sup></div><p>of software engineering</p></div>
    <div class="col-6 col-lg-3 stat"><div class="stat-num">∞</div><p>Continuous innovation</p></div>
  </div>
</div></section>
<section class="section-sm"><div class="container"><div class="placeholder-band" data-reveal>
  <img src="assets/brand/tresundios-logo.png" alt="Tresundios" width="200" height="38" style="mix-blend-mode:multiply" class="mb-3"><strong class="d-block mb-2" style="color:var(--navy)">Registered and recognised</strong>
  DPIIT-recognised startup (DIPP197035) · CIN U62099TN2024PTC174739 · GSTIN 33AALCT3887E1Z2
</div></div></section>
{cta_block()}"""
    return head("About — Splash Reach, a Tresundios company", "Splash Reach is the digital marketing vertical of Tresundios, a DPIIT-recognised Chennai startup.", "about.html") + body + footer()


# ======================================================================
def cases_page():
    cards = "".join(work_card(w, soon=True) for w in WORK)
    chips = "".join(f'<button type="button" data-f="{k}" class="{"on" if k == "all" else ""}">{l}</button>' for k, l in
                    [("all", "All"), ("web", "Websites"), ("ecommerce", "E-commerce"), ("branding", "Branding"), ("leads", "Lead gen"), ("health", "Healthcare"), ("edu", "Education"), ("events", "Events")])
    body = page_hero("Case studies", 'Proof, <span class="serif t-orange">not promises.</span>',
                     "Splash Reach case studies are on the way. Until then, here is work from our parent studio, Tresundios: websites, stores, brands and apps for businesses in India and abroad.", "Case studies", "#FF5638", 55) + f"""
<section class="section-sm pt-0"><div class="container">
  <div class="chips mb-4" data-filter-group="#work-grid" data-reveal>{chips}</div>
  <div class="row g-4" id="work-grid">{cards}</div>
  <div class="placeholder-band mt-5" data-reveal><i class="bi bi-hourglass-split d-block fs-2 mb-2" style="color:var(--pink)"></i>
    <strong style="color:var(--navy)">Placeholder:</strong> Splash Reach marketing case studies (before/after rankings, leads, cost per enquiry) will be added here.
    Each card links to the full project on <a class="link-u" href="{PARENT}/work/" target="_blank" rel="noopener">tresundios.in</a> for now.
    <a class="d-block mt-3" href="{PARENT}/work/" target="_blank" rel="noopener"><img class="t-logo" src="assets/brand/tresundios-logo.png" alt="Tresundios" width="240" height="45"></a></div>
</div></section>
{cta_block()}"""
    return head("Case studies — Splash Reach", "Results and projects from Splash Reach and Tresundios.", "case-studies.html") + body + footer()


def blog_page():
    posts = [("SEO", "#08BBD5", "How to rank on Google Maps in Chennai: a 30-day checklist", "Profile, categories, photos, reviews and the posts that actually move rankings."),
             ("Social", "#F52F67", "Tamil or English? Choosing the language for your social posts", "What we've learned about bilingual content for local audiences."),
             ("PPC", "#FF5638", "How much should a clinic spend on Google Ads?", "Budgets, cost per enquiry and the healthcare ad policies to know first."),
             ("Websites", "#FFB52E", "Why your business needs its own email address", "Trust, deliverability and what it costs, compared with a free Gmail."),
             ("Content", "#753DE6", "10 blog ideas for coaching centres before admissions season", "Topics parents and students search for, month by month."),
             ("Events", "#101827", "Wedding season playbook for photographers", "Reels, lead ads and follow-ups from October to February.")]
    cards = ""
    for i, (tag, c, t, d) in enumerate(posts):
        cards += f"""<div class="col-md-6 col-lg-4"><div class="work-card" data-tilt><div class="work-art" style="--c:{c}"><span class="soon">Coming soon</span>{paint('#ffffff', 70 + i, 'paint')}<span class="mono" style="font-size:2.2rem">{tag}</span></div>
          <div class="work-body"><div class="tags"><span>{tag}</span><span>Draft topic</span></div><h3>{t}</h3><p>{d}</p></div></div></div>"""
    body = page_hero("Blog", 'Ideas for <span class="serif t-pink">growing</span> businesses.',
                     "Articles on marketing, websites, search and social for businesses in Chennai and Tamil Nadu. The first posts are being written now.", "Blog", "#F52F67", 66) + f"""
<section class="section-sm pt-0"><div class="container">
  <div class="row g-4" data-reveal="stagger">{cards}</div>
  <div class="placeholder-band mt-5" data-reveal><strong style="color:var(--navy)">Placeholder:</strong> these are suggested topics, not published posts. Replace each card with a real article page when it's ready.</div>
</div></section>
<section class="section-sm"><div class="container"><div class="cta-splash text-center" data-reveal="clip">
  <h2 class="mb-3" data-split>Get new posts on <span class="serif t-cyan">WhatsApp.</span></h2>
  <p class="mx-auto mb-4" style="max-width:34rem;color:rgba(255,255,255,.7)">One useful marketing tip a fortnight. No spam.</p>
  <a class="btn-splash" href="{WA}?text=Please%20add%20me%20to%20Splash%20Reach%20tips" target="_blank" rel="noopener"><i class="bi bi-whatsapp"></i> Subscribe on WhatsApp</a>
</div></div></section>"""
    return head("Blog — Splash Reach", "Marketing ideas for growing businesses in Chennai.", "blog.html") + body + footer()


def resources_page():
    res = [("Checklist", "3 min read", "Website launch checklist", "Everything to check before a new site goes live: content, SEO, speed, forms, analytics and security.", "#FFB52E", "bi-list-check"),
           ("Whitepaper", "Download", "From launch to leads: a 90-day marketing plan", "A week-by-week plan for your first three months: brand, local search, content and first paid campaigns.", "#753DE6", "bi-journal-richtext"),
           ("Guide", "6 min read", "Set up and optimise your Google Business Profile", "A step-by-step guide to claiming, completing and keeping your profile current.", "#08BBD5", "bi-geo-alt"),
           ("Guide", "5 min read", "How much does a website cost?", "What drives the price, what each type of site costs, and the running costs to plan for.", "#F52F67", "bi-currency-rupee"),
           ("Whitepaper", "Download", "Digital presence for SMEs: a practical playbook", "Building a brand, website and marketing engine on an SME budget.", "#FF5638", "bi-book"),
           ("Template", "Coming soon", "Monthly social media calendar (Tamil + English)", "A fill-in calendar with festival dates for Tamil Nadu businesses.", "#101827", "bi-calendar3")]
    cards = "".join(f"""<div class="col-md-6 col-lg-4"><a class="svc-card" href="{PARENT}/resources/" target="_blank" rel="noopener" style="--accent:{c}">
        <span class="num">{k.upper()} · {m.upper()}</span><span class="ico"><i class="bi {ic}"></i></span><h3 style="font-size:1.35rem">{t}</h3><p>{d}</p>
        <span class="go">Read on tresundios.in <i class="bi bi-arrow-up-right"></i></span></a></div>""" for k, m, t, d, c, ic in res)
    body = page_hero("Resources", 'Guides, checklists <span class="serif t-purple">&amp; templates.</span>',
                     "Free, practical resources about websites, search, social and ads for Indian SMEs.", "Resources", "#753DE6", 77) + f"""
<section class="section-sm pt-0"><div class="container">
  <div class="row g-4" data-reveal="stagger">{cards}</div>
  <div class="placeholder-band mt-5" data-reveal><a class="d-block mb-3" href="{PARENT}/resources/" target="_blank" rel="noopener"><img class="t-logo" src="assets/brand/tresundios-logo.png" alt="Tresundios" width="240" height="45"></a><strong style="color:var(--navy)">Placeholder:</strong> these link to the Tresundios resource library for now. Splash Reach versions (with downloads behind a WhatsApp or email form) can replace them later.</div>
</div></section>
{cta_block()}"""
    return head("Resources — Splash Reach", "Free marketing guides, checklists and templates for small businesses.", "resources.html") + body + footer()


def contact_page():
    tiles = [(WA, "bi-whatsapp", "#25D366", "WhatsApp (fastest)", PHONE), (f"tel:+919840855590", "bi-telephone", "#08BBD5", "Call", PHONE),
             (f"mailto:{EMAIL}", "bi-envelope", "#F52F67", "Email", EMAIL + ' <span class="guess">confirm</span>'),
             ("https://calendar.app.google/QVEPY84z4yXZEAEj6", "bi-calendar-check", "#753DE6", "Book a free 30-min call", "Google Meet")]
    t = "".join(f'<a class="contact-tile mb-3" href="{h}" {"target=_blank rel=noopener" if h.startswith("http") else ""} style="--accent:{c}"><span class="ic"><i class="bi {i}"></i></span><span><small>{l}</small><strong>{v}</strong></span></a>' for h, i, c, l, v in tiles)
    opts = "".join(f"<option>{o}</option>" for o in ["Free Google check", "Splash Starter (website + email)", "SEO", "Social media", "PPC ads", "Content marketing", "A bundle", "Not sure yet"])
    body = page_hero("Contact", 'Let\'s make <span class="serif t-pink">some noise.</span>',
                     "Book a free consultation, ask for a free Google check, or visit our Chennai office. We reply within 24 hours.", "Contact", "#08BBD5", 88) + f"""
<section class="section-sm pt-0" id="check"><div class="container"><div class="row g-5">
  <div class="col-lg-5" data-reveal="left">{t}
    <div class="contact-tile" style="--accent:#FFB52E"><span class="ic"><i class="bi bi-geo-alt"></i></span><span><small>Office</small><strong>{ADDRESS}</strong></span></div>
  </div>
  <div class="col-lg-7" data-reveal="right">
    <form class="sr-form p-4 p-md-5 bg-white rounded-5 border" id="enquiry">
      <h2 class="h3 mb-1">Free Google check</h2><p class="t-slate small mb-4">Tell us about your business. We'll send 3 specific fixes, free, no obligation.</p>
      <div class="row g-3">
        <div class="col-md-6"><label for="f-name">Your name</label><input class="form-control" id="f-name" name="Name" required></div>
        <div class="col-md-6"><label for="f-biz">Business name</label><input class="form-control" id="f-biz" name="Business" required></div>
        <div class="col-md-6"><label for="f-phone">Phone / WhatsApp</label><input class="form-control" id="f-phone" name="Phone" type="tel" required></div>
        <div class="col-md-6"><label for="f-web">Website or Instagram</label><input class="form-control" id="f-web" name="Link" placeholder="optional"></div>
        <div class="col-md-6"><label for="f-int">Interested in</label><select class="form-select" id="f-int" name="Interest">{opts}</select></div>
        <div class="col-md-6"><label for="f-bud">Monthly budget</label><select class="form-select" id="f-bud" name="Budget"><option>Not sure yet</option><option>Under ₹10,000</option><option>₹10,000–₹25,000</option><option>₹25,000–₹50,000</option><option>₹50,000+</option></select></div>
        <div class="col-12"><label for="f-msg">Anything else?</label><textarea class="form-control" id="f-msg" name="Message" rows="4"></textarea></div>
        <div class="col-12"><button class="btn-splash pink" type="submit">Send on WhatsApp <i class="bi bi-arrow-right"></i></button>
          <p class="small t-slate mt-3 mb-0">This opens WhatsApp with your details filled in. <span class="guess">swap for a form service later</span></p>
          <p class="small mt-2 d-none t-pink fw-semibold" id="enquiry-ok">Thanks! Hit send in WhatsApp and we'll reply within 24 hours.</p></div>
      </div>
    </form>
  </div>
</div></div></section>
<section class="section-sm"><div class="container"><div class="rounded-5 overflow-hidden border" data-reveal="clip">
  <iframe title="Splash Reach office map" src="https://www.google.com/maps?q=School+VII+Street,+Jafferkhanpet,+Chennai+600083&output=embed" width="100%" height="380" style="border:0;display:block" loading="lazy"></iframe>
</div></div></section>"""
    return head("Contact — Splash Reach", "Talk to Splash Reach in Chennai. WhatsApp +91 98408 55590.", "contact.html") + body + footer()


def notfound_page():
    body = f"""<section class="hero"><div class="container text-center">
      <div style="width:220px;margin:0 auto" data-reveal="scale">{icon()}</div>
      <h1 data-split>4<span class="t-pink">0</span>4. <span class="serif">Wrong wave.</span></h1>
      <p class="lead-lg mx-auto" data-reveal>This page didn't make it. Let's get you back to shore.</p>
      <a class="btn-splash mt-3" href="index.html" data-reveal>Back home <i class="bi bi-arrow-right"></i></a></div></section>"""
    return head("Page not found — Splash Reach", "Page not found.", "404.html") + body + footer()


PAGES = {"index.html": page_index, "services.html": services_page, "pricing.html": pricing_page, "industries.html": industries_page,
         "about.html": about_page, "case-studies.html": cases_page, "blog.html": blog_page, "resources.html": resources_page,
         "contact.html": contact_page, "404.html": notfound_page}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        open(os.path.join(OUT, name), "w", encoding="utf-8").write(fn())
    os.makedirs(os.path.join(OUT, "assets/brand"), exist_ok=True)
    open(os.path.join(OUT, "assets/brand/splash-reach-icon.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 14 232 210">{ICON_INNER}</svg>')
    print("built", len(PAGES), "pages")
