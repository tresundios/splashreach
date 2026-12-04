# Splash Reach pricing — PROPOSALS for Navis to confirm. All INR, excl. GST.
# Edit numbers here and re-run build.py; every page, the builder and the combo table update together.

STARTER = {
    "name": "Splash Starter",
    "tagline": "Business Website + Business Email",
    "price": 11999,
    "bundled": 7999,          # when taken with any 3-month monthly plan
    "renewal": 5999,          # per year from year 2: domain, hosting, SSL, mailboxes
    "features": [
        "Up to 5-page mobile-first website",
        "5 business email IDs (you@yourbusiness.com)",
        ".com or .in domain, hosting and SSL for year one",
        "WhatsApp chat, call button and enquiry form",
        "Google Business Profile set up and verified",
        "Basic on-page SEO and GA4 analytics",
        "Tamil or English content (you send, we polish)",
        "Live in 7 working days",
    ],
}

# From the Tresundios pamphlet (unchanged)
WEBSITES = [
    {"name": "Starter", "price": 14999, "features": ["Up to 5 pages", "WhatsApp button and form", "Live in 10 days"]},
    {"name": "Growth", "price": 29999, "tag": "Most chosen", "features": ["Up to 10 pages", "SEO for 10 keywords", "Live in 15 days"]},
    {"name": "Premium", "price": 59999, "features": ["15 pages, content written", "3 months of SEO", "Live in 25 days"]},
]
PLANS = [
    {"name": "Local Visibility", "price": 9999, "features": ["Google Business Profile", "Directory listings", "More Google reviews"]},
    {"name": "Growth", "price": 19999, "tag": "Popular", "features": ["All of Local Visibility", "Tamil + English posts", "Meta ads management"]},
    {"name": "Performance", "price": 39999, "features": ["All of Growth", "Google Ads + SEO", "WhatsApp automation"]},
]

TIER_NAMES = ["Spark", "Wave", "Surge"]
SERVICES = [
    {"key": "seo", "name": "SEO", "long": "Search engine optimisation", "color": "#08BBD5", "icon": "bi-search",
     "tiers": [
        (6999,  ["Local SEO for 1 location", "10 target keywords", "Google Business Profile posts weekly", "Monthly ranking report"]),
        (12999, ["Up to 25 keywords", "On-page and technical SEO fixes", "4 quality backlinks a month", "Review-generation system"]),
        (21999, ["Up to 50 keywords, 3 locations", "AI search (ChatGPT, Gemini) optimisation", "Digital PR and 8 links a month", "Fortnightly strategy call"]),
     ]},
    {"key": "smm", "name": "Social Media", "long": "Social media marketing", "color": "#F52F67", "icon": "bi-chat-heart",
     "tiers": [
        (6999,  ["2 platforms (Instagram + Facebook)", "12 designed posts a month", "Tamil or English captions", "Monthly insights report"]),
        (11999, ["3 platforms incl. LinkedIn or YouTube", "16 posts + 4 reels a month", "Tamil + English", "Comment and DM replies"]),
        (18999, ["4 platforms", "24 posts + 8 reels + stories", "Monthly shoot-day plan", "Influencer outreach (5 a month)"]),
     ]},
    {"key": "ppc", "name": "PPC Ads", "long": "Google & Meta ads management", "color": "#FF5638", "icon": "bi-cursor",
     "tiers": [
        (6999,  ["Google or Meta (1 platform)", "Ad spend up to ₹25,000/mo", "Conversion and call tracking", "Monthly report"]),
        (11999, ["Google + Meta", "Ad spend up to ₹75,000/mo", "2 new ad creatives a month", "WhatsApp lead tracking"]),
        (18999, ["Google + Meta + remarketing", "Ad spend up to ₹2,00,000/mo", "Landing page A/B tests", "Weekly optimisation"]),
     ]},
    {"key": "content", "name": "Content", "long": "Content marketing", "color": "#753DE6", "icon": "bi-pen",
     "tiers": [
        (4999,  ["2 SEO blog articles a month", "Topic and keyword plan", "Basic images", "Published on your site"]),
        (8999,  ["4 SEO articles a month", "1 email newsletter", "Article to social carousel repurposing", "Tamil or English"]),
        (14999, ["8 articles (Tamil + English)", "2 newsletters a month", "1 lead magnet a quarter (guide or checklist)", "Content calendar and analytics"]),
     ]},
]

DISCOUNT = {1: 0, 2: 0.10, 3: 0.15, 4: 0.20}

# Named bundles (preset tiers: index into TIER_NAMES)
PRESETS = [
    {"name": "Get Found", "who": "Be the first name on Google and Maps", "items": {"seo": 1, "content": 0}},
    {"name": "Get Seen", "who": "Show up every day where customers scroll", "items": {"smm": 1, "content": 0}},
    {"name": "Get Leads", "who": "Search + ads working the same keywords", "items": {"seo": 1, "ppc": 1}},
    {"name": "Buzz & Book", "who": "Social reach with ads that drive bookings", "items": {"smm": 1, "ppc": 0}},
    {"name": "Full Splash", "who": "Everything, one team, one monthly bill", "items": {"seo": 1, "smm": 1, "ppc": 1, "content": 1}, "feature": True},
]
AUDIENCE_PACKS = [
    {"name": "Clinic Care", "who": "Clinics, dental, physio, diagnostics", "starter": True, "items": {"seo": 0, "smm": 0}},
    {"name": "Shutter & Stage", "who": "Event planners and photographers", "starter": True, "items": {"smm": 1, "ppc": 0}},
    {"name": "Admissions Season", "who": "Schools, colleges, coaching centres", "starter": False, "items": {"seo": 0, "ppc": 1, "content": 0}},
    {"name": "Local Hero", "who": "Shops, salons, restaurants, services", "starter": True, "items": {"seo": 0, "ppc": 0}},
]


def nice(x):
    """Round to a ₹..,999-style price."""
    return int(round(x / 100.0) * 100 - 1)


def bundle_price(items):
    """items: {key: tier_index} -> (list_price, discounted, rate)"""
    by = {s["key"]: s for s in SERVICES}
    total = sum(by[k]["tiers"][t][0] for k, t in items.items())
    rate = DISCOUNT[len(items)]
    return total, (total if rate == 0 else nice(total * (1 - rate))), rate


def inr(n):
    s = str(int(n))
    if len(s) <= 3:
        return "₹" + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return "₹" + ",".join(parts) + "," + tail
