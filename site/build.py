"""Build the Dr. Scratchy static site: src/*.html bodies -> public/*.html full pages.
Run: python build.py   (no dependencies)"""
import json, pathlib, re, shutil, time

ROOT = pathlib.Path(__file__).parent
SRC, OUT = ROOT / "src", ROOT / "public"
SITE = "https://drscratchy.com"
BUILD = str(int(time.time()))
PHONE, TEL, SMS = "(951) 933-6030", "tel:+19519336030", "sms:+19519336030"

PAGES = [  # file, nav label, <title>, meta description
    ("index.html", "Home", "Dr. Scratchy | Mobile Scratch & Dent Repair | Riverside County",
     "Mobile scratch, dent, bumper and paint repair in Riverside County and the Inland Empire. Starting-at flat rates, price in writing, we come to you. Call or text (951) 933-6030."),
    ("pricing.html", "Prices", "Flat-Rate Prices | Dr. Scratchy Mobile Repair",
     "Starting-at prices for paint scratches, key scratches, bumper scuffs, curb rash, headlights and chip fills. Exact price locked in writing before we start. Call or text (951) 933-6030."),
    ("commercial.html", "Dealers & Fleets", "Dealers, Collision Centers & Fleets | Dr. Scratchy",
     "Mobile scratch, bumper, wheel and spot paint repair for dealerships, collision centers, fleets, property managers and high-line owners in the Inland Empire."),
    ("about.html", "About", "About | Dr. Scratchy",
     "Dr. Scratchy is owner-operated and Inland Empire local. Mobile, starting-at flat rates, price in writing before work starts."),
    ("downloads.html", "Downloads", "Downloads: Brochure, Cards & Rate Card | Dr. Scratchy",
     "Download the Dr. Scratchy brochure, business cards, flyer and flat-rate card."),
]
NAV = ["index.html", "pricing.html", "commercial.html", "about.html", "downloads.html"]

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
ICON_TEXT = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2zm3 6v2h10V9zm0 4v2h7v-2z"/></svg>'

SCHEMA = {
    "@context": "https://schema.org", "@type": "AutoBodyShop",
    "name": "Dr. Scratchy", "url": SITE + "/",
    "telephone": "+1-951-933-6030", "image": SITE + "/assets/og.jpg", "logo": SITE + "/assets/logo.svg",
    "priceRange": "$$", "areaServed": [{"@type": "AdministrativeArea", "name": "Riverside County, CA"}, {"@type": "Place", "name": "Inland Empire, CA"}],
    "knowsLanguage": ["en", "es"],
    "slogan": "Tired of the eyesore? The Doctor comes to your door.",
    "makesOffer": [
                {"@type": "Offer", "name": "Bumper scuff repair (starting at)", "price": "300", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Paint scratch repair per panel (starting at)", "price": "300", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Wheel curb rash repair (starting at)", "price": "350", "priceCurrency": "USD"},
    ],
}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0d0d0f">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;600;700&family=Big+Shoulders+Display:wght@800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css?v=10">
{schema}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="top-in">
    <a class="brand" href="/" aria-label="Dr. Scratchy home"><img src="/assets/logo.svg" alt="" width="44" height="44"><span><b>DR. SCRATCHY</b><small>Mobile Scratch &amp; Dent Repair</small></span></a>
    <nav class="nav" id="nav" aria-label="Main">{nav}</nav>
    <a class="btn btn-red btn-sm" href="{tel}">{iphone}{phone}</a>
    <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu">&#9776;</button>
  </div>
</header>
<main id="main">
"""

FOOT = """</main>
<footer class="foot band">
  <div class="wrap foot-in">
    <div>
      <a class="brand" href="/"><img src="/assets/logo.svg" alt="" width="44" height="44"><span><b>DR. SCRATCHY</b><small>Mobile Scratch &amp; Dent Repair</small></span></a>
      <p style="margin-top:14px;max-width:30em">Tired of the eyesore? The Doctor comes to your door. Owner-operated. Serving Riverside County and the Inland Empire.</p>
    </div>
    <div><h4>Call or text</h4><ul><li><a href="{tel}">{phone}</a></li><li><a href="{sms}">Text a photo</a></li><li>Se habla español</li></ul></div>
    <div><h4>Services</h4><ul><li><a href="/pricing.html">Flat-rate prices</a></li><li><a href="/pricing.html#packages">Packages</a></li><li><a href="/commercial.html">Dealers &amp; fleets</a></li><li><a href="/commercial.html#collision">Collision centers</a></li></ul></div>
    <div><h4>Company</h4><ul><li><a href="/about.html">About Dr. Scratchy</a></li><li><a href="/downloads.html">Brochure &amp; cards</a></li><li><a href="/#faq">FAQ</a></li></ul></div>
    <div class="fine"><span>&copy; {year} Dr. Scratchy. All prices are starting-at rates. Exact price confirmed in writing before work begins. $300 minimum service call.</span><span>Cash &middot; Card &middot; Zelle &middot; Venmo &middot; Photos: Pexels stock, real job photos coming</span></div>
  </div>
</footer>
<div class="callbar"><a class="btn btn-red" href="{tel}">{iphone}Call</a><a class="btn btn-white" href="{sms}">{itext}Text a photo</a></div>
<script src="/assets/site.js?v=3" defer></script>
</body>
</html>
"""


def nav_html(cur):
    out = []
    for f in NAV:
        label = next(p[1] for p in PAGES if p[0] == f)
        href = "/" if f == "index.html" else "/" + f
        cur_attr = ' aria-current="page"' if f == cur else ""
        out.append(f'<a href="{href}"{cur_attr}>{label}</a>')
    return "".join(out)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    shutil.copy(ROOT / "favicon.svg", OUT / "favicon.svg")
    for extra in ("_headers", "robots.txt", "404.html"):
        p = SRC / extra
        if p.exists():
            shutil.copy(p, OUT / extra)
    dl = ROOT.parent / "print"
    (OUT / "downloads").mkdir()
    for f in sorted(dl.glob("*.pdf")) + sorted(dl.glob("*.png")):
        shutil.copy(f, OUT / "downloads" / f.name)
    car = (SRC / "_car.svg").read_text(encoding="utf-8")
    common = dict(tel=TEL, sms=SMS, phone=PHONE, iphone=ICON_PHONE, itext=ICON_TEXT)
    urls = []
    for f, _, title, desc in PAGES:
        body = (SRC / f).read_text(encoding="utf-8")
        for k, v in dict(common, car=car).items():
            body = body.replace("{{" + k + "}}", v)
        body = re.sub(r'(/assets/thumbs/[\w-]+\.jpg|/downloads/[\w-]+\.(?:pdf|png))(?=")', lambda m: m.group(1) + "?v=" + BUILD, body)
        url = SITE + ("/" if f == "index.html" else "/" + f)
        urls.append(url)
        schema = ('<script type="application/ld+json">' + json.dumps(SCHEMA) + "</script>") if f == "index.html" else ""
        head = HEAD.format(title=title, desc=desc, url=url, site=SITE, schema=schema, nav=nav_html(f), **common)
        foot = FOOT.format(year=2026, **common)
        (OUT / f).write_text(head + body + foot, encoding="utf-8")
    sm = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    print("built", len(PAGES), "pages,", len(list((OUT / "downloads").iterdir())), "downloads")


if __name__ == "__main__":
    build()
