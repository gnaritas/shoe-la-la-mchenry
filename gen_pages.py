#!/usr/bin/env python3
"""Generate Shoe La La sub-pages + sitemap from index.html head/header/footer.
Facts-only copy; every claim traceable to the card's verified lines or the cached
county press extract. Run after index.html is final: python3 gen_pages.py"""
import json, os, re, sys

PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
ORIGIN = "https://shoe-la-la-mchenry-demo.up.railway.app"
BIZ = "Shoe La La"
TITLE_STR = "Shoe La La — Men's &amp; Women's Shoes and Accessories, McHenry MD"
DESC_STR = "Shoe La La is a locally owned footwear and accessories boutique at 23789 Garrett Highway in McHenry, Maryland — men's and women's shoes from everyday comfort to rugged country styles, plus an exclusive Kazakh accessories collection."
MAP = ('<iframe class="mapframe" title="Map to Shoe La La, 23789 Garrett Highway, McHenry, Maryland" '
       'src="https://www.google.com/maps?q=Shoe%20La%20La%2C%2023789%20Garrett%20Highway%2C%20McHenry%2C%20MD%2021541&amp;output=embed" '
       'loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe>')
SRCLINE = ('<p class="srcline">Sources: Garrett County Business Development coverage of the opening (November 2026, '
           'article courtesy of the Western Maryland SBDC), Deep Creek Times (November 11, 2026), the shop\'s own '
           'shoelaladeepcreek.com page, and the shop\'s Google Business listing.</p>')

src = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
HEAD = src[src.index("<head>"):src.index("</head>") + len("</head>")]
PRE = src[src.index('<a class="skip"'):src.index('<footer class="site">')]
HEADER = PRE[:PRE.index("<main")]
FOOTER = src[src.index('<footer class="site">'):src.index("</body>")]

def crumb(last):
    return f'<p class="crumb"><a href="/">Home</a> &rsaquo; {last}</p>'

def faq(qs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)
    return f'<div class="faq">{items}</div>'

def ld_faq(qs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=1) + "\n</script>"

def ld_service(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "Service", "name": name,
            "description": desc, "url": ORIGIN + path,
            "provider": {"@type": "Store", "name": BIZ,
                         "address": {"@type": "PostalAddress", "streetAddress": "23789 Garrett Highway",
                                     "addressLocality": "McHenry", "addressRegion": "MD",
                                     "postalCode": "21541", "addressCountry": "US"}}}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=1) + "\n</script>"

def ld_crumb(last, path):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"},
        {"@type": "ListItem", "position": 2, "name": last, "item": ORIGIN + path}]}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=1) + "\n</script>"

def page(fname, title, desc, body):
    h = HEAD
    h = h.replace(TITLE_STR, title)
    h = h.replace(DESC_STR, desc)
    h = h.replace('rel="canonical" href="' + ORIGIN + '/"', 'rel="canonical" href="' + ORIGIN + fname + '"')
    h = h.replace('<meta property="og:url" content="' + ORIGIN + '/">', '<meta property="og:url" content="' + ORIGIN + fname + '">')
    h = re.sub(r'(<meta property="og:title" content=")[^"]*(">)', r"\1" + title + r"\2", h)
    h = re.sub(r'(<meta name="twitter:title" content=")[^"]*(">)', r"\1" + title + r"\2", h)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*(">)', r"\1" + desc + r"\2", h, count=1)
    out = "<!DOCTYPE html>\n<!-- BUILT-2026-12-04 -->\n<html lang=\"en\">\n" + h + "\n<body>\n" + HEADER + \
          "\n<main id=\"main\">\n" + body + "\n</main>\n" + FOOTER + "\n</body>\n</html>\n"
    open(os.path.join(PUB, fname.lstrip("/") + ("" if fname.lstrip("/").endswith(".html") else ".html")), "w", encoding="utf-8").write(out)
    return out

WHERE = ('Rear of the building at 23789 Garrett Highway, McHenry, Maryland 21541 — the lower parking lot off '
         'Garrett Highway (Suite #4 on the shop\'s Google listing). Open Monday through Saturday, 10 a.m. to 6 p.m.')
PRICE = ('With a carefully selected range of footwear at different price points, the boutique seeks to make quality '
         'shoes accessible to customers with varying needs and budgets — per Garrett County Business Development\'s '
         'coverage; the shop\'s own page says styles span every price point to fit your life.')

women_faq = [
    ("What does Shoe La La carry for women?",
     "Footwear for women selected to meet the needs of Garrett County residents whose daily activities demand comfort, "
     "durability, and style — per county coverage. The shop's own page describes versatile, all-day comfortable shoes."),
    ("Are there options for a smaller budget?", PRICE),
    ("Where is the shop?", WHERE),
]
men_faq = [
    ("What does Shoe La La carry for men?",
     "The shop's selection spans men's and women's footwear — versatile, all-day comfortable shoes or rugged, stylish "
     "footwear crafted for the country lifestyle, in the shop's own words."),
    ("Are there options for a smaller budget?", PRICE),
    ("Where is the shop?", WHERE),
]
acc_faq = [
    ("What is in the accessories collection?",
     "An exclusive collection of Kazakh accessories and one-of-a-kind statement jackets. The shop's own page says "
     "you won't find them anywhere else."),
    ("Is accessories all the shop carries?",
     "No — accessories join the core selection: men's and women's footwear from everyday comfort to rugged country styles."),
    ("Where is the shop?", WHERE),
]
visit_faq = [
    ("What are the shop's hours?", "Monday through Saturday, 10 a.m. to 6 p.m., as published on the shop's own page."),
    ("Where exactly is the shop?", WHERE),
    ("How do I reach the shop before visiting?",
     "Email nazira@shoelaladeepcreek.com — the address published on the shop's own page — or use the contact form on this site."),
]
about_faq = [
    ("Who owns Shoe La La?",
     "Nazira Mukhamejan. Per Garrett County Business Development's coverage, she spent more than five years working in "
     "retail and furniture design in Garrett County before pursuing a longtime ambition of owning her own business."),
    ("When did the shop open?",
     "The ribbon-cutting was Friday, October 30, 2026, hosted by the Garrett County Department of Business Development; "
     "county coverage says the boutique officially opened in October 2026."),
    ("What is the story behind the space?",
     "She explored numerous properties around Deep Creek Lake — rental costs, space requirements, and accessibility "
     "stood in the way — before finding a former office suite she transformed into a boutique, drawing on her interior "
     "design experience, per county coverage."),
]

pages = {}

pages["women.html"] = page("/women", "Women's Shoes — Shoe La La, McHenry MD",
    "Women's footwear at Shoe La La in McHenry, Maryland: versatile, all-day comfortable shoes to rugged country styles, selected for Garrett County and gathered across every price point.",
    crumb("Women's Shoes") + "\n<h1>Women's shoes, gathered for the county.</h1>\n"
    '<p class="lede">The shop describes footwear for women selected to meet the needs of Garrett County residents '
    'whose daily activities demand comfort, durability, and style — versatile, all-day comfortable shoes through '
    'rugged, stylish footwear made for the country lifestyle.</p>\n'
    '<p class="ctarow"><a class="btn fill" href="/contact">Send a note</a> <a class="btn ghost" href="/visit">Visit the shop</a></p>\n'
    + faq(women_faq) + "\n" + SRCLINE + "\n" + ld_faq(women_faq) + "\n" + ld_service(
        "Women's shoes", "Women's footwear from everyday comfort to rugged country styles.", "/women") + "\n" + ld_crumb("Women's Shoes", "/women"))

pages["men.html"] = page("/men", "Men's Shoes — Shoe La La, McHenry MD",
    "Men's footwear at Shoe La La in McHenry, Maryland: everyday comfort to rugged country styles, selected for Garrett County and gathered across every price point.",
    crumb("Men's Shoes") + "\n<h1>Men's shoes, from town to trailhead.</h1>\n"
    '<p class="lede">Versatile, all-day comfortable shoes or rugged, stylish footwear crafted for the country '
    'lifestyle — the shop\'s own words — selected with Garrett County in mind.</p>\n'
    '<p class="ctarow"><a class="btn fill" href="/contact">Send a note</a> <a class="btn ghost" href="/visit">Visit the shop</a></p>\n'
    + faq(men_faq) + "\n" + SRCLINE + "\n" + ld_faq(men_faq) + "\n" + ld_service(
        "Men's shoes", "Men's footwear from everyday comfort to rugged country styles.", "/men") + "\n" + ld_crumb("Men's Shoes", "/men"))

pages["accessories.html"] = page("/accessories", "Accessories — Kazakh Collection &amp; Statement Jackets | Shoe La La, McHenry MD",
    "An exclusive collection of Kazakh accessories and one-of-a-kind statement jackets at Shoe La La in McHenry, Maryland — the shop says you won't find them anywhere else.",
    crumb("Accessories") + "\n<h1>Exclusive accessories. One-of-a-kind jackets.</h1>\n"
    '<p class="lede">An exclusive collection of Kazakh accessories and one-of-a-kind statement jackets — the shop\'s '
    'own page says you won\'t find them anywhere else — joining the men\'s and women\'s footwear selection.</p>\n'
    '<p class="ctarow"><a class="btn fill" href="/visit">See them in person</a> <a class="btn ghost" href="/contact">Ask about a piece</a></p>\n'
    + faq(acc_faq) + "\n" + SRCLINE + "\n" + ld_faq(acc_faq) + "\n" + ld_service(
        "Accessories", "Exclusive Kazakh accessories collection and one-of-a-kind statement jackets.", "/accessories") + "\n" + ld_crumb("Accessories", "/accessories"))

pages["about.html"] = page("/about", "About Shoe La La — Nazira's Boutique in Garrett County, Maryland",
    "The story of Shoe La La: Nazira Mukhamejan's footwear boutique in McHenry, Maryland — five years in county retail and furniture design, a former office suite transformed, and a ribbon-cutting on October 30, 2026.",
    crumb("About") + "\n<h1>From office suite to boutique.</h1>\n"
    '<div class="story"><div class="body">\n'
    '<p>Shoe La La is owned by Nazira Mukhamejan. Per Garrett County Business Development\'s coverage of the boutique, '
    'she spent more than five years working in retail and furniture design in Garrett County and was ready to pursue '
    'a longtime ambition: owning her own business.</p>\n'
    '<p>Inspired by the success of neighboring entrepreneurs and recognizing a need for a dedicated footwear retailer, '
    'she envisioned a boutique offering comfortable, functional, and stylish shoes selected specifically for local residents.</p>\n'
    '<p>Finding the right location was one of the biggest challenges — numerous properties around Deep Creek Lake, '
    'with obstacles involving rental costs, space requirements, and accessibility. Her persistence eventually led to '
    'a former office suite that she transformed into a welcoming retail boutique, drawing upon her interior design '
    'experience and support from local colleagues.</p>\n'
    '<p>Local economic development resources backed the plan: Chris Funk of the Tri-County Council and Mark Malec of '
    'the Maryland Small Business Development Center worked on the financial projections, and in July 2026 Nazira '
    'received startup funding through the Tri-County Council. By October 2026, Shoe La La had officially opened its '
    'doors.</p>\n'
    '<p class="pull">&ldquo;I want to serve my community.&rdquo;<cite>— Nazira, October 26, 2026 interview, per Garrett County Business Development</cite></p>\n'
    '<p>Today the boutique offers footwear for women and men, selected to meet the needs of Garrett County residents '
    'whose daily activities demand comfort, durability, and style — with an exclusive Kazakh accessories collection '
    'and statement jackets joining the shelves.</p>\n'
    '</div></div>\n'
    + faq(about_faq) + "\n" + SRCLINE + "\n" + ld_faq(about_faq) + "\n" + ld_crumb("About", "/about"))

pages["visit.html"] = page("/visit", "Visit — Hours &amp; Directions | Shoe La La, McHenry MD",
    "Visit Shoe La La at 23789 Garrett Highway (rear of the building), McHenry, Maryland 21541. Open Monday through Saturday, 10 a.m. to 6 p.m.",
    crumb("Visit") + "\n<h1>Come see the shop.</h1>\n"
    '<div class="visitgrid"><div>\n'
    '<p class="addr">23789 Garrett Highway <span class="sub">Rear of the building</span><br>McHenry, Maryland 21541<br>'
    '<span class="sub">Lower parking lot &middot; Suite #4 (per the shop\'s Google listing)</span></p>\n'
    '<div class="info-hours"><strong>Monday – Saturday</strong><span>10 a.m. – 6 p.m.</span></div>\n'
    '<p class="visitnote">Questions before you come? Email <a class="dlink" href="mailto:nazira@shoelaladeepcreek.com">nazira@shoelaladeepcreek.com</a> '
    'or <a class="dlink" href="/contact">send a note</a>.</p>\n'
    '<p class="srcline">Hours from the shop\'s own shoelaladeepcreek.com page; parking and suite detail from the shop\'s Google Business listing.</p>\n'
    '</div><div class="mapcell">\n' + MAP + '\n</div></div>\n'
    + faq(visit_faq) + "\n" + ld_faq(visit_faq) + "\n" + ld_crumb("Visit", "/visit"))

pages["contact.html"] = page("/contact", "Contact — Shoe La La, McHenry MD",
    "Contact Shoe La La in McHenry, Maryland: send a note through the form, email nazira@shoelaladeepcreek.com, or visit the shop at 23789 Garrett Highway, Monday through Saturday, 10 a.m. to 6 p.m.",
    crumb("Contact") + "\n<h1>Send a note.</h1>\n"
    '<div class="cformwrap"><div>\n'
    '<form class="contact-form" method="POST" action="/contact">\n'
    '<p class="frow"><label for="cf-name">Your name</label><input id="cf-name" name="name" required maxlength="120"></p>\n'
    '<p class="frow"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" maxlength="160"></p>\n'
    '<p class="frow"><label for="cf-msg">What can we help you find?</label><textarea id="cf-msg" name="message" required maxlength="4000"></textarea></p>\n'
    '<p class="frow"><button class="btn fill" type="submit">Send</button></p>\n'
    '<p class="formnote">Goes straight to the shop. No newsletters, no sharing.</p>\n'
    '</form>\n</div><div class="contactinfo">\n'
    '<h2>Or reach the shop directly</h2>\n'
    '<p class="info-mail"><a class="dlink" href="mailto:nazira@shoelaladeepcreek.com">nazira@shoelaladeepcreek.com</a></p>\n'
    '<p>23789 Garrett Highway (rear of the building)<br>McHenry, Maryland 21541</p>\n'
    '<p>Monday – Saturday<br>10 a.m. – 6 p.m.</p>\n'
    '<p class="srcline">Email and hours from the shop\'s own shoelaladeepcreek.com page.</p>\n'
    '</div></div>\n'
    + ld_crumb("Contact", "/contact"))

pages["privacy.html"] = page("/privacy", "Privacy — Shoe La La, McHenry MD",
    "How Shoe La La handles the information you send through its website contact form: name, email, and message only, used to answer your note.",
    crumb("Privacy") + "\n<h1>Privacy, plain.</h1>\n"
    '<div class="story"><div class="body">\n'
    '<p>This site collects only what the contact form asks for: your name, your email address (optional), and your '
    'message. That information is used to answer your note to the shop — nothing more. No trackers, no advertising '
    'cookies, no newsletters, and no sharing with third parties.</p>\n'
    '<p>Questions? Email <a class="dlink" href="mailto:nazira@shoelaladeepcreek.com">nazira@shoelaladeepcreek.com</a>.</p>\n'
    '</div></div>\n' + ld_crumb("Privacy", "/privacy"))

pages["thanks.html"] = page("/thanks", "Thanks — Shoe La La, McHenry MD",
    "Thanks for the note — Shoe La La will get back to you. The shop is at 23789 Garrett Highway in McHenry, Maryland, open Monday through Saturday, 10 a.m. to 6 p.m.",
    '<h1>Message sent. Thank you.</h1>\n'
    '<p class="lede">The shop reads every note and will get back to you. In the meantime, the shelves are at 23789 '
    'Garrett Highway (rear of the building), McHenry — open Monday through Saturday, 10 a.m. to 6 p.m.</p>\n'
    '<p class="ctarow"><a class="btn fill" href="/">Back to the home page</a></p>')

pages["404.html"] = page("/404", "Page Not Found — Shoe La La, McHenry MD",
    "This page could not be found at Shoe La La. Try the home page for men's and women's shoes and accessories in McHenry, Maryland.",
    '<h1>These shoes haven\'t been here before.</h1>\n'
    '<p class="lede">The page you\'re looking for doesn\'t exist. The home page has everything else — or email '
    '<a class="dlink" href="mailto:nazira@shoelaladeepcreek.com">nazira@shoelaladeepcreek.com</a> and ask.</p>\n'
    '<p class="ctarow"><a class="btn fill" href="/">Home</a> <a class="btn ghost" href="/visit">Visit</a></p>')

sitemap_urls = ["/", "/women", "/men", "/accessories", "/about", "/visit", "/contact", "/privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in sitemap_urls:
    sm.append(f"<url><loc>{ORIGIN}{p}</loc><changefreq>monthly</changefreq><priority>{'1.0' if p == '/' else '0.8'}</priority></url>")
sm.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

# --- self-checks (havis contract): every page parses, noindex present, footer identical, unique titles
def foot_text(doc):
    body = doc[doc.index('<footer class="site">'):doc.index("</footer>")]
    txt = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", txt).strip()

fails = []
titles = {}
for f, doc in list(pages.items()) + [("index.html", src)]:
    for token in ['name="robots"', "canonical", "og:image", 'class="skip"', 'href="/style.css"']:
        if token not in doc:
            fails.append(f"{f}: missing {token}")
    t = re.search(r"<title>([^<]*)</title>", doc)
    if t:
        titles.setdefault(t.group(1), []).append(f)
    if f not in ("404.html", "thanks.html") and "application/ld+json" not in doc:
        fails.append(f"{f}: no JSON-LD")
dupes = {t: fs for t, fs in titles.items() if len(fs) > 1}
if dupes:
    fails.append(f"duplicate titles: {dupes}")
foots = {foot_text(d) for d in list(pages.values()) + [src]}
if len(foots) != 1:
    fails.append(f"footer variants: {len(foots)}")
for f, doc in list(pages.items()) + [("index.html", src)]:
    if doc.count("<style") or re.search(r'<link[^>]+href="https?://[^"]*\.css', doc):
        fails.append(f"{f}: external stylesheet")
    if re.search(r'<script[^>]+src=', doc):
        fails.append(f"{f}: external JS")

print(f"generated {len(pages)} pages + sitemap.xml")
for f in sorted(pages):
    print(" ", f, os.path.getsize(os.path.join(PUB, f)), "bytes")
if fails:
    print("FAIL:"); [print(" -", x) for x in fails]; sys.exit(1)
print("self-checks OK")
