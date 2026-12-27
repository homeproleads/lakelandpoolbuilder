#!/usr/bin/env python3
"""Generates the static site for lakelandpoolbuilder.com. Run: python3 build.py"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://lakelandpoolbuilder.com"
NAME = "Lakeland Pool Builder"
EMAIL = "shain.codes@gmail.com"
DISCLAIMER = ("Lakeland Pool Builder is an independent referral service and is not a licensed contractor. "
              "All work is performed by independently licensed and insured Florida pool contractors.")

NAV = [("/", "Home"), ("/services.html", "Services"), ("/areas/", "Service Areas"),
       ("/faq.html", "FAQ"), ("/contact.html", "Get a Quote")]

AREAS = [
  dict(slug="lakeland", name="Lakeland", county="Polk County",
       intro="Lakeland is the largest city in Polk County and sits between Tampa and Orlando along I-4. Homes here range from older neighborhoods near Lake Hollingsworth and Lake Morton to newer subdivisions on the north and south sides of town, and each kind of yard brings different pool questions: setbacks, easements, HOA rules, and how much room is left for a screen enclosure.",
       permit="Inside Lakeland city limits, pool permits are handled by the City of Lakeland Building Inspection division. The city requires a permit for all swimming pools, in-ground or above-ground, and for non-portable spas and hot tubs. Pools are allowed in side or rear yards only and must meet setback distances from property lines, and barrier requirements apply to help prevent drowning. Some PUD-zoned areas have special setbacks.",
       permit_src=("City of Lakeland permit requirements", "https://www.lakelandgov.net/departments/community-economic-development/building-inspection/permit-requirements/"),
       notes=["Older lots near the lakes may have mature trees, slopes, or limited side-yard access for excavation equipment. Ask contractors how they plan to get equipment in.",
              "Newer subdivisions often have HOA architectural review in addition to the city permit. Build that review time into your schedule.",
              "If your address is outside city limits but still has a Lakeland mailing address, Polk County Building handles the permit instead."]),
  dict(slug="winter-haven", name="Winter Haven", county="Polk County",
       intro="Winter Haven, known for its Chain of Lakes, is east of Lakeland along US-92 and the Polk Parkway. Many homes sit near water, and lake-adjacent lots can mean a higher water table, which is one of the site conditions that can change how a pool is excavated and built.",
       permit="Permits for pools inside Winter Haven city limits go through the City of Winter Haven. Properties outside the city limits are permitted by Polk County Building, which lists in-ground swimming pools and spas as work requiring a construction permit.",
       permit_src=("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["If your lot is near a lake or canal, ask contractors whether dewatering may be needed during excavation.",
              "Check whether your property is inside city limits or in unincorporated Polk County, because that decides which office issues the permit.",
              "Screen enclosures are common in the area; plan the enclosure and the pool together so footings and decking line up."]),
  dict(slug="bartow", name="Bartow", county="Polk County",
       intro="Bartow is the Polk County seat, south of Lakeland on US-98. It is also where Polk County Building's main office is located, which serves unincorporated parts of the county.",
       permit="Pools inside Bartow city limits are permitted by the City of Bartow. For unincorporated Polk County, Polk County Building lists in-ground swimming pools and spas, and above-ground pools and spas more than 24 inches deep, as work requiring a construction permit. Pool or spa repairs, renovations, and remodels that involve structural elements, electrical, gas, solar, or additional equipment also need a permit.",
       permit_src=("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["Larger rural or semi-rural lots around Bartow can give more design freedom, but check for septic systems, wells, and utility easements before choosing a pool location.",
              "Resurfacing or remodeling an existing pool can still require a permit if it touches structure, electrical, or equipment."]),
  dict(slug="auburndale", name="Auburndale", county="Polk County",
       intro="Auburndale sits northeast of Lakeland between Lakeland and Winter Haven, close to I-4. It has a mix of established neighborhoods and newer construction, and many homeowners there look at pools together with a screened lanai.",
       permit="Pools inside Auburndale city limits are permitted by the City of Auburndale. Addresses in unincorporated Polk County are permitted by Polk County Building, which requires a construction permit for in-ground swimming pools and spas.",
       permit_src=("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["Confirm city versus county jurisdiction for your address before comparing quotes, since permit fees and review times can differ.",
              "If you want a pool and a screen enclosure, ask whether the contractor handles both or coordinates with a separate enclosure contractor."]),
  dict(slug="plant-city", name="Plant City", county="Hillsborough County",
       intro="Plant City is west of Lakeland in Hillsborough County, along I-4. Many Lakeland-area pool contractors also serve Plant City, so it is included in the area this referral service covers.",
       permit="Plant City is in Hillsborough County, not Polk County, so permits are handled by the City of Plant City or Hillsborough County depending on your address. Florida's statewide pool safety barrier rules still apply.",
       permit_src=("Polk County Building FAQ (for comparison)", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["Tell contractors your exact address so they can confirm which permitting office applies.",
              "Ask whether the contractor is familiar with Hillsborough County or City of Plant City permit submittals."]),
  dict(slug="mulberry", name="Mulberry", county="Polk County",
       intro="Mulberry is southwest of Lakeland near the Hillsborough County line, along SR-37 and SR-60. It is a smaller community with a mix of in-town lots and larger properties on the outskirts.",
       permit="Pools inside Mulberry town limits are permitted by the Town of Mulberry. Properties in unincorporated Polk County are permitted by Polk County Building, which requires a construction permit for in-ground swimming pools and spas.",
       permit_src=("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["On larger lots, check for wells, septic drain fields, and easements before settling on a pool location.",
              "Ask contractors about travel or mobilization if your property is outside town."]),
  dict(slug="lakeland-highlands", name="Lakeland Highlands", county="Polk County (unincorporated)",
       intro="Lakeland Highlands is the unincorporated area south of Lakeland, roughly along the US-98 corridor. It has many single-family subdivisions and larger lots, and it carries a Lakeland mailing address even though it is outside city limits.",
       permit="Because Lakeland Highlands is unincorporated, pool permits are handled by Polk County Building rather than the City of Lakeland. Polk County lists in-ground swimming pools and spas as work requiring a construction permit.",
       permit_src=("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"),
       notes=["Many subdivisions here have HOA architectural review. Submit your pool and enclosure plans to the HOA as well as the county.",
              "Larger lots can fit bigger pools, spas, and enclosures, so compare quotes on the same scope."]),
]

SERVICES = [
  ("Inground Concrete / Gunite Pools", "Custom shapes, depths, and features. Concrete (gunite or shotcrete) pools are built on site over a steel frame, so the design can be tailored to your yard. They take longer to build than fiberglass but offer the most design freedom."),
  ("Fiberglass Pools", "A pre-formed fiberglass shell is delivered and set into the excavation, which usually means a shorter installation. Shapes and sizes are limited to the manufacturer's models."),
  ("Vinyl Liner Pools", "Vinyl liner pools typically have the lowest upfront cost of the three main inground types. The liner is replaced periodically over the life of the pool."),
  ("Pool + Spa Combinations", "An attached or raised spa can be added to many pool designs. Spas add plumbing, equipment, and sometimes gas or electric heating, which can affect permits and cost."),
  ("Screen Enclosures / Lanais", "Screened pool enclosures, often called pool cages or lanais in Florida, keep out leaves and insects and provide shade. They are permitted separately in many cases and have their own wind-load requirements."),
  ("Pool Remodel / Resurfacing", "Resurfacing, new tile and coping, equipment upgrades, and full remodels for existing pools. Some renovation work requires a permit when it involves structure, electrical, gas, or new equipment."),
]

def head(title, desc, path, schema=None, depth=0):
    canon = SITE + path
    prefix = "../" * depth
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps(schema, indent=1) + "</script>\n"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/og-image.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b6e8a">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
{ld}<script src="{prefix}assets/config.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{prefix}index.html" aria-label="{NAME} home"><span class="brand-mark" aria-hidden="true"></span>{NAME}</a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="Menu">
    <label for="nav-toggle" class="nav-btn" aria-hidden="true">Menu</label>
    <nav class="nav" aria-label="Main">
      {"".join(f'<a href="{prefix + (h[1:] if h != "/" else "index.html")}">{t}</a>' for h, t in NAV)}
      <a class="btn btn-call" data-phone-link href="{prefix}contact.html" hidden>Call</a>
    </nav>
  </div>
</header>
<main id="main">
"""

def phone_block(depth=0):
    prefix = "../" * depth
    return f"""<div class="phone-cta" data-phone-block hidden>
  <p>Prefer to talk? Call <a data-phone-link href="{prefix}contact.html"><span data-phone-text></span></a></p>
</div>"""

def footer(depth=0):
    prefix = "../" * depth
    area_links = " · ".join(f'<a href="{prefix}areas/{a["slug"]}.html">{a["name"]}</a>' for a in AREAS)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <p class="disclaimer"><strong>Disclaimer:</strong> {DISCLAIMER}</p>
    <p class="footer-areas"><strong>Areas:</strong> {area_links}</p>
    <nav class="footer-nav" aria-label="Footer">
      <a href="{prefix}index.html">Home</a> · <a href="{prefix}services.html">Services</a> · <a href="{prefix}areas/index.html">Service Areas</a> · <a href="{prefix}faq.html">FAQ</a> · <a href="{prefix}contact.html">Get a Quote</a> · <a href="{prefix}privacy.html">Privacy Policy</a> · <a href="{prefix}terms.html">Terms of Use</a>
    </nav>
    <p class="fine">&copy; 2026 {NAME}. {NAME} does not perform construction work. Contractor licensing can be verified with the Florida Department of Business and Professional Regulation (DBPR).</p>
  </div>
</footer>
<div class="mobile-bar">
  <a class="btn" href="{prefix}contact.html">Get a Free Quote</a>
  <a class="btn btn-call" data-phone-link href="{prefix}contact.html" hidden>Call Now</a>
</div>
</body>
</html>
"""

def quote_form(depth=0, compact=False):
    prefix = "../" * depth
    return f"""<form class="quote-form" action="https://formsubmit.co/{EMAIL}" method="POST">
  <input type="hidden" name="_subject" value="New quote request from lakelandpoolbuilder.com">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_next" value="{SITE}/thank-you.html">
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <div class="grid2">
    <label>Name<input type="text" name="name" autocomplete="name" required></label>
    <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
    <label>Email<input type="email" name="email" autocomplete="email" required></label>
    <label>ZIP code<input type="text" name="zip" inputmode="numeric" pattern="[0-9]{{5}}" autocomplete="postal-code" required></label>
    <label>Project type
      <select name="project_type" required>
        <option value="">Choose one</option>
        <option>New inground concrete / gunite pool</option>
        <option>New fiberglass pool</option>
        <option>New vinyl liner pool</option>
        <option>Pool + spa</option>
        <option>Screen enclosure / lanai</option>
        <option>Pool remodel / resurfacing</option>
        <option>Not sure yet</option>
      </select>
    </label>
    <label>Budget range
      <select name="budget_range">
        <option value="">Choose one (optional)</option>
        <option>Under $40,000</option>
        <option>$40,000 - $60,000</option>
        <option>$60,000 - $80,000</option>
        <option>$80,000 - $100,000</option>
        <option>Over $100,000</option>
        <option>Not sure yet</option>
      </select>
    </label>
    <label>Timeline
      <select name="timeline">
        <option value="">Choose one (optional)</option>
        <option>As soon as possible</option>
        <option>Within 3 months</option>
        <option>3 - 6 months</option>
        <option>6 - 12 months</option>
        <option>Just researching</option>
      </select>
    </label>
  </div>
  <label>Project details (optional)<textarea name="details" rows="3" placeholder="Yard size, HOA, preferred pool type, anything else"></textarea></label>
  <label class="consent"><input type="checkbox" name="consent" value="yes" required> <span>I agree that {NAME}, an independent referral service, may share my information with an independent, licensed local pool contractor so they can contact me about my project. See the <a href="{prefix}privacy.html">Privacy Policy</a>.</span></label>
  <button class="btn btn-primary" type="submit">Request My Free Quote</button>
  <p class="fine">Free, no obligation. {NAME} is a referral service, not a contractor.</p>
</form>"""

ORG = {
  "@type": "Organization",
  "@id": SITE + "/#org",
  "name": NAME,
  "url": SITE + "/",
  "description": "Independent referral service that connects homeowners in the Lakeland, Florida area with licensed, insured local pool contractors.",
  "areaServed": [{"@type": "Place", "name": a["name"] + ", FL"} for a in AREAS],
}

def service_schema(name, desc, area="Lakeland, FL"):
    return {"@type": "Service", "name": name, "description": desc, "serviceType": "Pool contractor referral",
            "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Place", "name": area}, "url": SITE + "/"}

pages = []  # (path, priority)

def write(path, content, priority=None):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)
    if priority is not None:
        url = "/" + path
        if url.endswith("index.html"):
            url = url[: -len("index.html")]
        pages.append((url, priority))

# ---------- HOME ----------
home_schema = {"@context": "https://schema.org", "@graph": [ORG, dict(service_schema(
    "Inground pool builder referral in Lakeland, FL",
    "Referral service connecting Lakeland-area homeowners with licensed, insured local pool contractors for inground pools, spas, screen enclosures, and remodels."),
    **{})]}
svc_cards = "\n".join(f'<article class="card"><h3>{t}</h3><p>{d}</p></article>' for t, d in SERVICES)
area_cards = "\n".join(f'<li><a href="areas/{a["slug"]}.html">{a["name"]}</a><span>{a["county"]}</span></li>' for a in AREAS)
home = head("Inground Pool Builders in Lakeland, FL | Free Quotes from Local Contractors",
    "Get free quotes for inground pools in Lakeland, FL. Lakeland Pool Builder is an independent referral service connecting homeowners with licensed, insured local pool contractors.",
    "/", home_schema) + f"""
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <p class="eyebrow">Lakeland &amp; Polk County, Florida</p>
      <h1>Inground Pool Builders in Lakeland, FL</h1>
      <p class="lead">Tell us about your project and we'll connect you with licensed, insured local pool contractors who serve Lakeland and nearby communities. Free quotes, no obligation.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#quote">Get a Free Quote</a>
        <a class="btn btn-outline" href="services.html">See Pool Options</a>
      </div>
      {phone_block()}
      <p class="fine light">{DISCLAIMER}</p>
    </div>
    <div class="hero-form" id="quote">
      <h2>Request a Free Quote</h2>
      {quote_form()}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>How It Works</h2>
    <ol class="steps">
      <li><strong>Send your request.</strong> Share your project type, ZIP code, budget range, and timeline using the form.</li>
      <li><strong>We match you locally.</strong> Your request goes to a licensed, insured pool contractor who serves your area.</li>
      <li><strong>Get your quote.</strong> The contractor contacts you directly with their own quote. You choose who to hire, or no one at all.</li>
    </ol>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <h2>Pool Services We Help You Find</h2>
    <div class="cards">{svc_cards}</div>
    <p><a href="services.html">More about each pool type &rarr;</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Before You Hire a Pool Contractor</h2>
    <div class="cards">
      <article class="card"><h3>Check the license</h3><p>Florida licenses pool contractors through the Department of Business and Professional Regulation (DBPR). Ask for the license number and look it up on the DBPR website before signing.</p></article>
      <article class="card"><h3>Ask for proof of insurance</h3><p>Request a current certificate of general liability insurance, and workers' compensation coverage where it applies.</p></article>
      <article class="card"><h3>Get the scope in writing</h3><p>Compare written quotes that spell out the pool size, finish, decking, equipment, enclosure, permits, and payment schedule.</p></article>
      <article class="card"><h3>Confirm who pulls the permit</h3><p>Pool permits in the Lakeland area are issued by the city or by Polk County depending on your address. Make sure the contract says who is responsible.</p></article>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <h2>Areas We Serve</h2>
    <ul class="area-list">{area_cards}</ul>
    <p><a href="areas/index.html">See all service areas &rarr;</a></p>
  </div>
</section>

<section class="section cta-band">
  <div class="wrap">
    <h2>Ready to Plan Your Pool?</h2>
    <p>Send one request and get connected with local pool contractors serving Lakeland.</p>
    <a class="btn btn-primary" href="contact.html">Get a Free Quote</a>
  </div>
</section>
""" + footer()
write("index.html", home, "1.0")

# ---------- SERVICES ----------
svc_schema = {"@context": "https://schema.org", "@graph": [ORG] + [service_schema(t, d) for t, d in SERVICES]}
svc_sections = "\n".join(f'<section class="svc" id="{t.lower().split()[0].replace("/", "")}-{i}"><h2>{t}</h2><p>{d}</p></section>' for i, (t, d) in enumerate(SERVICES))
services = head("Pool Services in Lakeland, FL: Gunite, Fiberglass, Vinyl, Spas &amp; Enclosures".replace("&amp;", "&"),
    "Compare inground concrete (gunite), fiberglass, and vinyl pools, pool and spa combos, screen enclosures, and resurfacing in Lakeland, FL. Get connected with licensed local pool contractors.",
    "/services.html", svc_schema) + f"""
<section class="page-head"><div class="wrap">
  <h1>Pool Services in Lakeland, FL</h1>
  <p class="lead">An overview of the pool projects homeowners in the Lakeland area commonly ask about. {NAME} connects you with licensed, insured local contractors who do this work.</p>
</div></section>
<div class="wrap content">
{svc_sections}
<section class="svc"><h2>Typical Cost Ranges</h2>
<p>Costs vary widely with size, finishes, decking, site conditions, and add-ons. See the <a href="faq.html#costs">FAQ cost section</a> for published Florida price ranges with sources.</p></section>
<div class="cta-inline"><h2>Get quotes for your project</h2><a class="btn btn-primary" href="contact.html">Get a Free Quote</a></div>
</div>
""" + footer()
write("services.html", services, "0.8")

# ---------- AREAS ----------
areas_index = head("Pool Builder Service Areas: Lakeland, Winter Haven, Bartow &amp; More".replace("&amp;", "&"),
    "Pool contractor referrals for Lakeland, Winter Haven, Bartow, Auburndale, Plant City, Mulberry, and Lakeland Highlands, Florida.",
    "/areas/", {"@context": "https://schema.org", "@graph": [ORG]}, depth=1) + f"""
<section class="page-head"><div class="wrap">
  <h1>Pool Service Areas Around Lakeland, FL</h1>
  <p class="lead">We connect homeowners in these communities with licensed, insured local pool contractors.</p>
</div></section>
<div class="wrap content">
<ul class="area-list">{"".join(f'<li><a href="{a["slug"]}.html">{a["name"]}</a><span>{a["county"]}</span></li>' for a in AREAS)}</ul>
<div class="cta-inline"><h2>Request a free quote</h2><a class="btn btn-primary" href="../contact.html">Get a Free Quote</a></div>
</div>
""" + footer(1)
write("areas/index.html", areas_index, "0.7")

for a in AREAS:
    others = " · ".join(f'<a href="{o["slug"]}.html">{o["name"]}</a>' for o in AREAS if o["slug"] != a["slug"])
    sch = {"@context": "https://schema.org", "@graph": [ORG, service_schema(
        f"Pool contractor referral in {a['name']}, FL",
        f"Referral service connecting {a['name']} homeowners with licensed, insured local pool contractors.",
        f"{a['name']}, FL")]}
    notes = "".join(f"<li>{n}</li>" for n in a["notes"])
    src_t, src_u = a["permit_src"]
    page = head(f"Inground Pool Builders in {a['name']}, FL | Free Local Quotes",
        f"Looking for inground pool builders in {a['name']}, FL? Get free quotes by connecting with licensed, insured local pool contractors through an independent referral service.",
        f"/areas/{a['slug']}.html", sch, depth=1) + f"""
<section class="page-head"><div class="wrap">
  <p class="eyebrow">{a['county']}, Florida</p>
  <h1>Inground Pool Builders in {a['name']}, FL</h1>
  <p class="lead">Get connected with licensed, insured pool contractors who serve {a['name']}. Free quotes, no obligation.</p>
  <a class="btn btn-primary" href="../contact.html">Get a Free Quote</a>
</div></section>
<div class="wrap content">
<section><h2>Building a Pool in {a['name']}</h2><p>{a['intro']}</p></section>
<section><h2>Pool Permits in {a['name']}</h2><p>{a['permit']}</p><p class="fine">Source: <a href="{src_u}" rel="nofollow noopener" target="_blank">{src_t}</a>. Permit rules change; confirm with the permitting office for your address.</p></section>
<section><h2>Tips for {a['name']} Homeowners</h2><ul>{notes}</ul></section>
<section><h2>Projects We Help With in {a['name']}</h2><ul>{"".join(f"<li>{t}</li>" for t, d in SERVICES)}</ul><p><a href="../services.html">Learn about each option &rarr;</a></p></section>
<section><h2>Request Quotes in {a['name']}</h2>{quote_form(1)}</section>
<p class="other-areas"><strong>Nearby areas:</strong> {others}</p>
</div>
""" + footer(1)
    write(f"areas/{a['slug']}.html", page, "0.7")

# ---------- FAQ ----------
faqs = [
 ("Do I need a permit to build a pool in Polk County?",
  "Yes. Polk County Building lists in-ground swimming pools and spas, and above-ground pools and spas more than 24 inches deep, as work requiring a construction permit. Inside city limits, such as the City of Lakeland, the city's building department handles permits instead. The City of Lakeland requires a permit for all swimming pools and non-portable spas, allows them in side or rear yards only, and applies setback and barrier requirements.",
  [("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/"), ("City of Lakeland permit requirements", "https://www.lakelandgov.net/departments/community-economic-development/building-inspection/permit-requirements/")]),
 ("Does resurfacing or remodeling an existing pool need a permit?",
  "It can. Polk County lists pool and spa repairs, renovations, demolitions, and remodels that involve structural elements, electrical, gas, solar, geothermal work, or additional equipment as work requiring a permit. Ask the contractor whether your specific project needs one.",
  [("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/")]),
 ("Do screen enclosures need a permit?",
  "Usually, yes, when structural framing is involved. Polk County lists screening of any space that requires structural or infill framing to be added as work requiring a permit, while replacing screening with like material in an existing structure does not require one.",
  [("Polk County Building FAQ", "https://www.polkfl.gov/services/building/faqs/")]),
 ("How long does it take to build an inground pool in Florida?",
  "Published estimates vary by pool type. One Florida pool renovation company says most new inground pools take about 8 to 16 weeks from permit to first swim, with design and permitting often taking as long as the physical build. PriceAPool estimates about 12 to 22 weeks for gunite, 3 to 6 weeks for fiberglass, and 4 to 8 weeks for vinyl liner pools. Weather, inspections, HOA review, and add-ons like spas or enclosures can extend the schedule.",
  [("Pool Renovators: How long does it take to build a pool in Florida?", "https://mypoolrenovators.com/how-long-to-build-a-pool-florida/"), ("PriceAPool: Florida pool cost", "https://priceapool.com/florida")]),
 ("Is Lakeland Pool Builder a pool contractor?",
  "No. " + DISCLAIMER + " We do not design, build, or repair pools, and we do not provide quotes ourselves. Contractors you are connected with set their own prices and terms.",
  []),
 ("How do I check that a pool contractor is licensed?",
  "Florida licenses pool and spa contractors through the Department of Business and Professional Regulation (DBPR). Ask any contractor for their license number and verify it, along with any disciplinary history, on the DBPR license search at myfloridalicense.com.",
  [("Florida DBPR", "https://www.myfloridalicense.com/")]),
 ("What does it cost to use this referral service?",
  "Nothing. Requesting quotes through this site is free for homeowners.",
  []),
]
faq_html = ""
for q, ans, srcs in faqs:
    s = ""
    if srcs:
        s = '<p class="fine">Source: ' + "; ".join(f'<a href="{u}" rel="nofollow noopener" target="_blank">{t}</a>' for t, u in srcs) + "</p>"
    faq_html += f"<details><summary>{q}</summary><p>{ans}</p>{s}</details>\n"
cost_html = """
<section id="costs"><h2>Typical Pool Cost Ranges in Florida</h2>
<p>These are published third-party estimates for Florida, not quotes from this site or from any specific contractor. Your price depends on size, finishes, decking, site conditions, and add-ons.</p>
<div class="table-wrap"><table>
<thead><tr><th>Item</th><th>Published typical range or average</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Gunite / shotcrete inground pool</td><td>About $72,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Fiberglass inground pool</td><td>About $55,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Vinyl liner inground pool</td><td>About $44,000 average for a standard 500 sq ft pool (Florida)</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
<tr><td>Base installation, 400 sq ft pool (Florida)</td><td>Gunite $42,000&ndash;$56,000; fiberglass $39,000&ndash;$53,000; vinyl $29,000&ndash;$39,000, excluding decking, fencing, and heating</td><td><a href="https://ballparklab.com/reports/pool-cost-2026" rel="nofollow noopener" target="_blank">Ballpark Lab</a></td></tr>
<tr><td>New pool screen enclosure (Lakeland)</td><td>Most complete enclosures about $12,000&ndash;$30,000, roughly $12&ndash;$25 per sq ft</td><td><a href="https://truealuminum.com/blog/how-much-does-a-pool-cage-cost-in-lakeland/" rel="nofollow noopener" target="_blank">True Aluminum</a></td></tr>
<tr><td>Pool resurfacing (Florida)</td><td>Typically about $4,500&ndash;$12,500 for an average pool; standard marcite about $3,800&ndash;$5,500, pebble finishes about $7,500&ndash;$11,500</td><td><a href="https://sunstatehomecosts.com/blog/pool-resurfacing-cost-florida-marcite-pebble-tile/" rel="nofollow noopener" target="_blank">Sunstate Home Costs</a></td></tr>
<tr><td>Florida pool permit fees</td><td>Typically about $1,000&ndash;$2,500</td><td><a href="https://priceapool.com/florida" rel="nofollow noopener" target="_blank">PriceAPool</a></td></tr>
</tbody></table></div>
<p>PriceAPool also notes that rocky soil or a high water table can add roughly $10,000&ndash;$25,000 to a Florida pool build, which is why a site evaluation matters.</p>
</section>"""
faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans, s in faqs]}
faq = head("Pool Building FAQ for Lakeland &amp; Polk County, FL: Permits, Timelines, Costs".replace("&amp;", "&"),
    "Answers about pool permits in Polk County and Lakeland, how long a pool build takes, and published Florida pool cost ranges with sources.",
    "/faq.html", faq_schema) + f"""
<section class="page-head"><div class="wrap">
  <h1>Pool Building FAQ: Lakeland &amp; Polk County</h1>
  <p class="lead">Common questions about permits, timelines, and costs for inground pools in the Lakeland area.</p>
</div></section>
<div class="wrap content">
<div class="faq">{faq_html}</div>
{cost_html}
<div class="cta-inline"><h2>Get quotes from local pool contractors</h2><a class="btn btn-primary" href="contact.html">Get a Free Quote</a></div>
</div>
""" + footer()
write("faq.html", faq, "0.7")

# ---------- CONTACT ----------
contact = head("Get a Free Pool Quote in Lakeland, FL | Lakeland Pool Builder",
    "Request free inground pool quotes in Lakeland, FL. Tell us your project type, ZIP, budget range, and timeline, and we'll connect you with licensed, insured local pool contractors.",
    "/contact.html") + f"""
<section class="page-head"><div class="wrap">
  <h1>Get a Free Pool Quote</h1>
  <p class="lead">Tell us about your project. We'll pass your request to a licensed, insured local pool contractor who serves your area.</p>
  {phone_block()}
</div></section>
<div class="wrap content narrow">
{quote_form()}
</div>
""" + footer()
write("contact.html", contact, "0.8")

# ---------- THANK YOU ----------
ty = head("Thank You | Lakeland Pool Builder", "Your quote request was received.", "/thank-you.html").replace(
    '<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + """
<section class="page-head"><div class="wrap">
  <h1>Thank You</h1>
  <p class="lead">Your request was received. If a local pool contractor is available for your project, they may contact you using the details you provided.</p>
  <a class="btn btn-primary" href="index.html">Back to Home</a>
</div></section>
""" + footer()
write("thank-you.html", ty)

# ---------- PRIVACY ----------
privacy = head("Privacy Policy | Lakeland Pool Builder", "How Lakeland Pool Builder collects and uses information submitted through quote requests.", "/privacy.html") + f"""
<section class="page-head"><div class="wrap"><h1>Privacy Policy</h1><p class="lead">Last updated: December 27, 2026</p></div></section>
<div class="wrap content narrow legal">
<p>{DISCLAIMER}</p>
<h2>Information we collect</h2>
<p>When you submit a quote request, we collect the information you enter: your name, phone number, email address, ZIP code, project type, budget range, timeline, and any project details you add. If you call a phone number listed on this site, the call may be forwarded and logged by our call-tracking provider, including the calling number, date, time, and duration.</p>
<p>Like most websites, our hosting provider may automatically record technical information such as IP address, browser type, and pages requested in server logs.</p>
<h2>How we use it</h2>
<p>We use this information to respond to your request and to share it with an independent, licensed local pool contractor we partner with so they can contact you about your project. We may also use it to measure which requests and calls came from this website and to arrange referral or marketing agreements with contractors.</p>
<h2>Who we share it with</h2>
<p>We share quote request details with the independent licensed pool contractor we partner with. We use service providers to operate the site and deliver form submissions, including GitHub (hosting) and FormSubmit (form delivery by email). We do not sell your information to unrelated third parties for their own marketing.</p>
<h2>Your choices</h2>
<p>You can ask us to delete the information you submitted or to stop sharing it by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. A contractor who already received your information handles it under their own policies.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
""" + footer()
write("privacy.html", privacy, "0.3")

terms = head("Terms of Use | Lakeland Pool Builder", "Terms of use for Lakeland Pool Builder, an independent pool contractor referral service.", "/terms.html") + f"""
<section class="page-head"><div class="wrap"><h1>Terms of Use</h1><p class="lead">Last updated: December 27, 2026</p></div></section>
<div class="wrap content narrow legal">
<h2>Referral service only</h2>
<p>{DISCLAIMER} {NAME} does not perform, supervise, or guarantee any construction, design, or repair work.</p>
<h2>Contractors are independent</h2>
<p>Contractors you are connected with are independent businesses. Any agreement, quote, price, schedule, warranty, or work is solely between you and the contractor. We encourage you to verify each contractor's Florida license with the DBPR and to request proof of insurance before hiring.</p>
<h2>Information on this site</h2>
<p>Cost ranges, timelines, and permit information are general, published estimates gathered from third-party and government sources and may change. They are not quotes or professional, legal, or engineering advice. Confirm permit requirements with the building department for your address.</p>
<h2>No obligation</h2>
<p>Submitting a request does not obligate you to hire anyone. Use of this site is free for homeowners.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent permitted by law, {NAME} is not liable for the acts, omissions, workmanship, or disputes of any contractor, or for reliance on information on this site.</p>
<h2>Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
""" + footer()
write("terms.html", terms, "0.3")

nf = head("Page Not Found | Lakeland Pool Builder", "The page you requested could not be found.", "/404.html").replace(
    '<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + """
<section class="page-head"><div class="wrap"><h1>Page Not Found</h1><p class="lead">That page doesn't exist. <a href="/">Go to the home page</a> or <a href="/contact.html">request a quote</a>.</p></div></section>
""" + footer()
write("404.html", nf)

# sitemap + robots
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url, pr in pages:
    sm.append(f"  <url><loc>{SITE}{url}</loc><priority>{pr}</priority></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm) + "\n")
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thank-you.html\n\nSitemap: {SITE}/sitemap.xml\n")
write("CNAME", "lakelandpoolbuilder.com\n")
write(".nojekyll", "")
print("built", len(pages), "sitemap urls")
