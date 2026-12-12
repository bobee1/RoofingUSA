"""Service page template + services hub."""
from layout import *
from imgs import img, fill
from services_data import SERVICES, ORDER

WIKI = "https://en.wikipedia.org/wiki/"


def thing(name, slug):
    return {"@type": "Thing", "name": name, "sameAs": WIKI + slug}


def cta(text):
    return f'<div class="ctabox"><p>{text}</p>{call_btn()}</div>'


def related_cards(keys):
    out = []
    for k in keys:
        s = SERVICES[k]
        out.append(f'<a class="card card-link" href="/services/{k}/"><h3>{s["card_title"]}</h3><p>{s["card_text"]}</p><span class="more">{s["anchor"]}</span></a>')
    return '<div class="grid g3">' + "".join(out) + "</div>"


def service_page(key):
    s = SERVICES[key]
    path = f"/services/{key}/"
    bc_html, bc_ld = crumbs([("/", "Home"), ("/services/", "Roofing services"), (path, s["crumb"])])
    sections = []
    for i, (h2, html) in enumerate(s["sections"]):
        sections.append(f'<section class="{"alt" if i % 2 else ""}"><div class="wrap prose-wide"><h2>{h2}</h2>{fill(html)}</div></section>')
        if i in s.get("cta_after", ()):
            sections.append(f'<div class="wrap">{cta(s["ctas"][s["cta_after"].index(i)])}</div>')
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in s["faq"])
    sources = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{t}</a></li>' for t, u in s["sources"])
    chips = "".join(f"<li>{c}</li>" for c in s["chips"])
    body = f"""{bc_html}
<section class="hero"><div class="wrap hero-grid">
<div>
<h1>{s["h1"]}</h1>
<p class="lead">{s["lead"]}</p>
<div class="cta-row">{call_btn()}</div>
<ul class="chips">{chips}</ul>
</div>
<div class="hero-img">{img(s["hero"][0], s["hero"][1], eager=True)}</div>
</div></section>
<section><div class="wrap"><div class="answer"><p><strong>Quick answer:</strong> {s["quick"]}</p></div></div></section>
{"".join(sections)}
<section class="{"alt" if len(s["sections"]) % 2 else ""}"><div class="wrap prose-wide"><h2>{s["faq_title"]}</h2>{faq}</div></section>
<section><div class="wrap prose-wide"><h2>Sources</h2><ul class="sources">{sources}</ul>
<p class="reviewed">Last reviewed {UPDATED} by the Roofstead team under our <a href="/editorial-policy/">editorial policy</a>. This page is general information, not engineering, legal or insurance advice; your roof's condition and your local code decide the right fix.</p></div></section>
<section class="alt"><div class="wrap"><h2>Related roofing services</h2>{related_cards(s["related"])}<p style="margin-top:16px"><a href="/services/">See all roofing services</a></p></div></section>
<section class="callband"><div class="wrap"><div><h2>{s["band_title"]}</h2><p>{s["band_text"]}</p></div>{call_btn()}</div></section>"""
    url = SITE + path
    svc = {"@type": "Service", "@id": url + "#service", "name": s["service_name"], "serviceType": s["service_type"],
           "description": s["desc"], "provider": {"@id": BIZ_ID}, "url": url,
           "areaServed": {"@type": "Country", "name": "United States", "sameAs": WIKI + "United_States"},
           "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service", "areaServed": "US", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}}}
    wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": s["h1"], "isPartOf": {"@id": WEB_ID},
          "inLanguage": "en-US", "dateModified": UPDATED_ISO, "breadcrumb": {"@id": bc_ld["@id"]},
          "about": [{"@id": url + "#service"}, thing(*s["about"])], "mentions": [thing(n, sl) for n, sl in s["mentions"]],
          "citation": [u for _, u in s["sources"]], "primaryImageOfPage": SITE + f"/assets/img/{s['hero'][0]}.webp"}
    faq_ld = {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    return page(path, s["title"], s["desc"], body, org_nodes() + [biz_ref(), svc, wp, bc_ld, faq_ld], og_image=f"/assets/img/roofstead-og.jpg", active="/services/")


def biz_ref():
    return {"@type": "RoofingContractor", "@id": BIZ_ID, "name": BRAND, "url": SITE + "/", "telephone": PHONE_TEL}


def hub():
    path = "/services/"
    bc_html, bc_ld = crumbs([("/", "Home"), (path, "Roofing services")])
    cards = []
    for k in ORDER:
        s = SERVICES[k]
        cards.append(f'<a class="card card-link" href="/services/{k}/"><h3>{s["card_title"]}</h3><p>{s["card_text"]}</p><span class="more">{s["anchor"]}</span></a>')
    body = f"""{bc_html}
<section class="hero"><div class="wrap hero-grid">
<div><h1>Roofing Services for Homes and Businesses</h1>
<p class="lead">Roof repair, roof replacement, storm and hail damage, 24/7 emergency roof repair, roof inspections and metal roofing, from a roofing company with more than 10 years in the trade.</p>
<div class="cta-row">{call_btn()}</div>
<ul class="chips"><li>24/7 emergency line</li><li>10+ years in roofing</li><li>Residential and commercial</li><li>All 50 states and DC</li></ul></div>
<div class="hero-img">{img("roofstead-crew-repairing-city-rooftop", "Roofing crew working on the roof of an apartment building", eager=True)}</div>
</div></section>
<section><div class="wrap"><div class="answer"><p><strong>Quick answer:</strong> Roofstead's roofing services cover the four things a roof ever needs: fixing a leak or damage (repair), starting over when the roof is worn out (replacement), recovering after hail, wind or a hurricane (storm damage and emergency tarping), and finding out what condition it is in (inspection). Call {PHONE_TXT} any time.</p></div></div></section>
<section class="alt"><div class="wrap"><h2>Our roofing services</h2><p>Each service page explains what is included, how the work is done, what affects the cost and the questions homeowners ask most.</p><div class="grid g3">{"".join(cards)}</div></div></section>
<section><div class="wrap prose-wide"><h2>How to choose the right roofing service</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">What you are seeing</th><th scope="col">Start with</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td>Water coming through the ceiling right now</td><td><a href="/services/emergency-roof-repair/">Emergency roof repair</a></td><td>Stop the water first with a tarp or temporary patch, then plan the permanent fix</td></tr>
<tr><td>A drip or stain after rain, a few missing shingles</td><td><a href="/services/roof-repair/">Roof repair</a></td><td>Most leaks come from flashing, vents or a small damaged area that can be repaired</td></tr>
<tr><td>Hail, high wind, a hurricane or a fallen limb</td><td><a href="/services/storm-damage-roof-repair/">Storm damage roof repair</a></td><td>Storm damage needs photos and a written scope before repairs, for you and your insurer</td></tr>
<tr><td>An old roof, curling shingles everywhere, repeat leaks</td><td><a href="/services/roof-replacement/">Roof replacement</a></td><td>When damage is widespread or the roof is at the end of its life, repairs stop paying off</td></tr>
<tr><td>Buying, selling, insuring or just unsure</td><td><a href="/services/roof-inspection/">Roof inspection</a></td><td>A written condition report tells you what you have and what it needs</td></tr>
<tr><td>Want a roof that lasts 40 years or more</td><td><a href="/services/metal-roofing/">Metal roofing</a></td><td>Standing seam and other metal systems resist wind, fire and snow and last decades</td></tr>
</tbody></table></div>
<h2>Residential and commercial roofing services</h2>
<p>Our roofing services cover single-family homes, townhomes, multi-family buildings and commercial property. Residential work is mostly steep-slope roofing: asphalt shingles, metal, tile, slate and wood shake. Commercial work is mostly low-slope roofing: TPO, EPDM, PVC, modified bitumen, built-up roofs and metal panels. Flat roof repair and commercial roofing pages are being added next.</p>
<h2>What every Roofstead job includes</h2>
<ul class="checks"><li>An inspection before any work is priced</li><li>Photos and a written scope of work</li><li>Materials suited to your climate and local building code</li><li>Permits pulled where your city or county requires them</li><li>Cleanup with a magnetic nail sweep and a final walk-through</li></ul>
</div></section>
<section class="callband"><div class="wrap"><div><h2>Not sure which roofing service you need?</h2><p>Describe what you are seeing and we will point you to the right next step.</p></div>{call_btn()}</div></section>"""
    url = SITE + path
    cp = {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": "Roofing Services for Homes and Businesses", "isPartOf": {"@id": WEB_ID},
          "inLanguage": "en-US", "dateModified": UPDATED_ISO, "breadcrumb": {"@id": bc_ld["@id"]}, "about": {"@id": BIZ_ID},
          "hasPart": [{"@id": SITE + f"/services/{k}/#webpage"} for k in ORDER]}
    return page(path, "Roofing Services: Repair, Replacement & Storm | Roofstead",
                "Roofing services: roof repair, replacement, storm and hail damage, 24/7 emergency repair, inspections and metal roofing. Call 1-800-555-0199.",
                body, org_nodes() + [biz_ref(), cp, bc_ld], active="/services/")
