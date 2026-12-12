from layout import *
from imgs import img

SERVICES = [
    ("Roof repair", "Leaks, missing or blown-off shingles, worn flashing, soft spots and damaged ridge caps fixed before water reaches the deck.", "M4 20h16M6 20V10l6-5 6 5v10M10 20v-5h4v5"),
    ("Roof replacement", "Full tear-off and re-roof: deck check, new underlayment, flashing, ventilation and the roof covering you choose.", "M3 12l9-8 9 8M5 10v10h14V10M9 20v-6h6v6"),
    ("Storm and hail damage", "Inspection and repair after hail, high wind, hurricanes and fallen limbs, with photos you can share with your insurer.", "M7 16a5 5 0 1 1 1-9.9A6 6 0 0 1 19 9a4 4 0 0 1-1 7.9M9 19l-1 2M13 19l-1 2M17 19l-1 2"),
    ("Emergency roof repair", "24/7 emergency roof tarping, leak stops and board-up to keep water out until the permanent repair.", "M12 3l9 16H3zM12 10v4M12 17h.01"),
    ("Roof inspection", "Walk-on and attic inspections with a written condition report for buyers, sellers, owners and property managers.", "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5"),
    ("Metal roofing", "Standing seam, exposed-fastener and stone-coated steel roofs installed, re-screwed, resealed and repaired.", "M4 6h16v12H4zM8 6v12M12 6v12M16 6v12"),
    ("Flat roof repair", "TPO, EPDM, PVC, modified bitumen and built-up roofs: seams, blisters, ponding water and drains.", "M3 9h18v6H3zM6 15v3M18 15v3"),
    ("Commercial roofing", "Low-slope and metal roofs for offices, retail, warehouses, churches and multi-family buildings.", "M3 21V8l6-3v16M9 21V5l12 4v12M13 11h4M13 15h4"),
]

REGIONS = [
    ("Northeast", ["Connecticut", "Maine", "Massachusetts", "New Hampshire", "New Jersey", "New York", "Pennsylvania", "Rhode Island", "Vermont"]),
    ("Southeast", ["Alabama", "Delaware", "District of Columbia", "Florida", "Georgia", "Kentucky", "Maryland", "Mississippi", "North Carolina", "South Carolina", "Tennessee", "Virginia", "West Virginia"]),
    ("Midwest", ["Illinois", "Indiana", "Iowa", "Kansas", "Michigan", "Minnesota", "Missouri", "Nebraska", "North Dakota", "Ohio", "South Dakota", "Wisconsin"]),
    ("South Central", ["Arkansas", "Louisiana", "Oklahoma", "Texas"]),
    ("West", ["Alaska", "Arizona", "California", "Colorado", "Hawaii", "Idaho", "Montana", "Nevada", "New Mexico", "Oregon", "Utah", "Washington", "Wyoming"]),
]

FAQ = [
    ("How do I know if my roof needs repair or replacement?",
     "Repair usually makes sense when damage is limited to one area and the rest of the roof has life left. Replacement is the better choice when shingles are curling or bald across several slopes, the deck is soft in more than one spot, leaks keep returning, or the roof is near the end of its expected life. An inspection tells you which one you are facing."),
    ("What should I do right after a hail or wind storm?",
     "Stay off the roof. Take photos of the yard, gutters, vents and any shingles on the ground, and put a bucket under any drip inside. Then call for an inspection. If water is coming in, ask for an emergency tarp first so the damage does not spread while repairs are planned."),
    ("Will my homeowners insurance pay for a new roof?",
     "It depends on your policy, the cause of the damage and your roof's age. Most policies cover sudden damage such as hail or wind, not wear and tear. Read your policy, note your deductible, and contact your insurer directly to open a claim. We can give you inspection photos and a written repair scope to share with them."),
    ("How long does a roof replacement take?",
     "Most homes with an asphalt shingle roof are re-roofed in one to three days once materials arrive and the permit is issued. Larger roofs, steep pitches, extra layers to tear off, rotted decking, metal or tile systems, and weather can all add time."),
    ("Do I need a permit to replace my roof?",
     "In most cities and counties, yes. A full re-roof almost always needs a building permit and a final inspection. Small repairs often do not. The rules differ by state and city, so check with your local building department or ask your roofer to pull the permit."),
    ("What roofing materials do you work with?",
     "Asphalt shingles (three-tab, architectural and impact-resistant), metal (standing seam, exposed-fastener and stone-coated steel), clay and concrete tile, slate, wood shake, and flat or low-slope systems such as TPO, EPDM, PVC, modified bitumen and built-up roofing."),
    ("How do I check a roofer's license?",
     "Ask for the license number and look it up with your state's contractor licensing board. Some states license roofers directly, others license general or home improvement contractors, and a few leave it to cities. Also ask for a certificate of liability insurance and workers' compensation coverage."),
]


def build():
    LINKS = {"Roof repair": "roof-repair", "Roof replacement": "roof-replacement", "Storm and hail damage": "storm-damage-roof-repair",
             "Emergency roof repair": "emergency-roof-repair", "Roof inspection": "roof-inspection", "Metal roofing": "metal-roofing"}
    def card(n, t, d):
        ico = f'<span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg></span>'
        if n in LINKS:
            return f'<a class="card card-link" href="/services/{LINKS[n]}/"><h3>{ico}{n}</h3><p>{t}</p><span class="more">{n} services</span></a>'
        return f'<div class="card"><h3>{ico}{n}</h3><p>{t}</p></div>'
    cards = "".join(card(n, t, d) for n, t, d in SERVICES)
    regions = "".join(
        f'<div class="region"><h3>{r}</h3><ul class="states">' + "".join(f"<li>{s}</li>" for s in sts) + "</ul></div>"
        for r, sts in REGIONS)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    body = f"""
<section class="hero"><div class="wrap hero-grid">
<div>
<h1>Roofing Company Near You for Roof Repair, Replacement and Storm Damage</h1>
<p class="lead">Roofstead repairs, replaces and inspects residential and commercial roofs across the United States, from hail country in Texas to snow country in Minnesota, with more than 10 years in roofing and an emergency line open 24/7.</p>
<div class="cta-row">{call_btn()}</div>
<ul class="chips" aria-label="What we cover"><li>24/7 emergency line</li><li>10+ years in roofing</li><li>Homes and commercial buildings</li><li>Shingle, metal, tile and flat roofs</li><li>All 50 states and DC</li></ul>
</div>
<div class="hero-img">{img("roofstead-hero-roofers-shingle-roof", "Two roofers replacing asphalt shingles on a brick house in Allen, Texas", eager=True)}</div>
</div></section>

<section><div class="wrap">
<div class="answer"><p><strong>Looking for a roofing company near you?</strong> Roofstead is a roofing company for homeowners and property managers who need a leak fixed, storm damage checked, or a worn-out roof replaced. Call {PHONE_TXT}, 24/7, to describe the problem, set up an inspection, and get a written scope of work before any job starts.</p></div>
</div></section>

<section class="alt" id="services"><div class="wrap">
<h2>Roofing services for homes and businesses</h2>
<p>Every roof problem falls into a few groups: something is leaking, something was damaged, or the roof is simply worn out. These are the core roofing services we cover. <a href="/services/">See all roofing services</a>.</p>
<div class="grid g4">{cards}</div>
<p style="margin-top:18px">We also handle skylights, chimney flashing, roof ventilation, gutters and drainage, soffit and fascia, roof coatings and snow and ice dam problems as part of repair and replacement jobs.</p>
</div></section>

<section><div class="wrap split">
<div>
<h2>How Roofstead works</h2>
<p>We keep the process plain and in writing, so you know what is being fixed, why, and what happens next.</p>
<ul class="checks">
<li><strong>Inspection first.</strong> A roofer checks the shingles or panels, flashing, vents, gutters and, where possible, the attic for leaks and soft decking.</li>
<li><strong>Photos and a written scope.</strong> You get photos of what was found and a written list of the work, so you can compare options or share them with your insurer.</li>
<li><strong>Materials matched to your climate.</strong> Hail-prone areas, high-wind coasts, heavy snow regions and hot, dry climates each need different products and details.</li>
<li><strong>Local code and permits.</strong> Re-roofs follow the building code your city or county has adopted, and the permit is pulled where one is required.</li>
<li><strong>Clean finish.</strong> Old roofing is hauled away, and the yard and driveway are swept for nails with a magnet before the final walk-through.</li>
</ul>
</div>
<figure>{img("roofstead-roofer-at-roof-edge", "Roofer fastening trim at the edge of a dark metal-tile roof")}</figure>
</div></section>

<section class="alt"><div class="wrap">
<h2>A roofing company near you, in every state</h2>
<p>Roofs fail differently in different places. In the Plains and Texas, hail is the main threat: Verisk's 2026 U.S. Roof Report found 16 states where severe hail affected 20% or more of roofs in 2025, led by Kansas, Nebraska, Arkansas, Oklahoma and South Dakota. Along the Gulf and Atlantic coasts, hurricane wind and wind-driven rain do the damage. In the Northeast and upper Midwest, ice dams and heavy snow loads cause most winter leaks, and in the desert Southwest, UV and heat age shingles and underlayment early.</p>
<p>A good roofer knows the local weather, code and common roof types. Roofstead serves all 50 states and Washington, DC.</p>
{regions}
</div></section>

<section><div class="wrap">
<h2>Our roofing process, step by step</h2>
<ol class="steps">
<li><strong>Call and describe the problem.</strong> Tell us what you are seeing: a leak, missing shingles, storm damage, or a roof that is simply old.</li>
<li><strong>Roof inspection.</strong> A roofer checks the roof covering, flashing, vents, valleys, gutters and attic, and photographs the damage.</li>
<li><strong>Written scope of work.</strong> You get a plain list of what needs repair or replacement, the materials proposed, and any decking or ventilation work found.</li>
<li><strong>Permit and scheduling.</strong> Where a permit is required, it is pulled before work starts. Materials are ordered and the job is scheduled around the weather.</li>
<li><strong>Tear-off and deck repair.</strong> For replacements, old layers come off down to the deck, and soft or rotted boards are replaced.</li>
<li><strong>Installation.</strong> Underlayment, ice and water barrier where needed, drip edge, flashing, ventilation and the new roof covering go on to the manufacturer's instructions.</li>
<li><strong>Cleanup and final walk-through.</strong> Debris is hauled away, nails are swept with a magnet, and you see the finished roof before the job is closed.</li>
</ol>
<div class="ctabox"><p><strong>Water coming through the ceiling?</strong> Our <a href="/services/emergency-roof-repair/">24/7 emergency roof repair</a> line can arrange a tarp before the damage spreads.</p>{call_btn()}</div>
</div></section>

<section class="alt"><div class="wrap split">
<figure>{img("roofstead-roofer-lift-tile-roof", "Roofer on a lift working on a clay tile roof of a brick building")}</figure>
<div>
<h2>What affects the cost of a roof</h2>
<p>No two roofs cost the same. These are the factors that move the price of a repair or replacement up or down:</p>
<ul class="checks">
<li><strong>Roof size,</strong> measured in squares (one square is 100 square feet of roof).</li>
<li><strong>Pitch and height.</strong> Steep or tall roofs need more safety equipment and time.</li>
<li><strong>Material.</strong> Asphalt shingles cost less up front than metal, tile or slate.</li>
<li><strong>Tear-off.</strong> Each existing layer that has to come off adds labor and disposal.</li>
<li><strong>Decking.</strong> Rotted or soft sheathing has to be replaced before the new roof goes on.</li>
<li><strong>Flashing and penetrations.</strong> Chimneys, skylights, vents and valleys add detail work.</li>
<li><strong>Local code and permits.</strong> Wind, hail and fire rules in some areas require specific products.</li>
</ul>
<p>Always get a written estimate that lists the materials, the scope and what happens if hidden damage is found. Our <a href="/services/roof-replacement/">roof replacement</a> and <a href="/services/roof-repair/">roof repair</a> pages explain each one in detail.</p>
</div>
</div></section>

<section><div class="wrap">
<h2>Roofing materials compared</h2>
<p>The right material depends on budget, climate, pitch and looks. Lifespans below are general industry ranges.</p>
<div class="table-wrap"><table>
<thead><tr><th scope="col">Material</th><th scope="col">Typical lifespan</th><th scope="col">Best for</th><th scope="col">Watch out for</th></tr></thead>
<tbody>
<tr><td>Asphalt shingles (architectural)</td><td>20 to 30 years</td><td>Most homes; lowest up-front cost; Class 4 impact-resistant options for hail areas</td><td>Granule loss, wind lift and hail bruising</td></tr>
<tr><td><a href="/services/metal-roofing/">Metal (standing seam)</a></td><td>40 to 70 years</td><td>Snow, wind and wildfire areas; low-slope homes; long-term owners</td><td>Higher up-front cost; needs a roofer experienced with metal</td></tr>
<tr><td>Clay or concrete tile</td><td>50 years or more</td><td>Hot climates in Florida, Arizona, California and Texas</td><td>Heavy; cracked tiles; underlayment wears out before the tile</td></tr>
<tr><td>Slate</td><td>75 years or more</td><td>Historic and high-end homes in the Northeast</td><td>Very heavy; repairs need a slate specialist</td></tr>
<tr><td>TPO, EPDM or PVC membrane</td><td>20 to 30 years</td><td>Flat and low-slope roofs on homes and commercial buildings</td><td>Seam failures, punctures and ponding water</td></tr>
</tbody></table></div>
</div></section>

<section class="alt"><div class="wrap split">
<div>
<h2>Warning signs your roof needs attention</h2>
<ul class="checks">
<li>Water stains on ceilings or walls, or drips in the attic after rain</li>
<li>Missing, cracked, curling or lifted shingles</li>
<li>Shingle granules collecting in gutters or at downspouts</li>
<li>Daylight through the roof boards in the attic</li>
<li>A sagging ridge line or soft spots when walked on</li>
<li>Rusted, loose or missing flashing around chimneys and vents</li>
<li>Dents in gutters, vents and metal trim after a hail storm</li>
<li>Moss, algae streaks or mold on the roof or attic sheathing</li>
<li>Ice dams along the eaves in winter</li>
<li>A roof older than 20 years with any of the signs above</li>
</ul>
</div>
<figure>{img("roofstead-attic-rafters-decking", "Exposed wooden roof rafters and decking in an attic under construction")}</figure>
</div></section>

<section><div class="wrap">
<h2>Storm damage and insurance claims</h2>
<p>Hail and wind damage is often invisible from the ground, and bruised shingles or lifted tabs can leak months later. An inspection with photos records what the storm did.</p>
<p>Your insurance claim is between you and your insurer. Contact your insurance company directly to report damage and ask about your coverage and deductible. Roofstead does not negotiate claims or act as a public adjuster, and we never offer to pay or waive a deductible; several states, including Texas, Florida, Colorado and Louisiana, specifically prohibit those practices. What we do provide is an inspection, photos and a written scope of repair you can share with your adjuster. Learn more about <a href="/services/storm-damage-roof-repair/">storm damage roof repair</a> and <a href="/services/roof-inspection/">roof inspections</a>.</p>
<div class="ctabox"><p><strong>Had hail or high wind this week?</strong> Book a roof inspection and get photos of what the storm left behind.</p>{call_btn()}</div>
</div></section>

<section class="alt"><div class="wrap">
<h2>Roofing questions homeowners ask</h2>
{faq}
</div></section>

<section class="callband"><div class="wrap">
<div><h2>Talk to Roofstead about your roof</h2><p>Leaks, storm damage, inspections and full replacements, for homes and commercial buildings.</p></div>
{call_btn()}
</div></section>
"""
    faq_ld = {"@type": "FAQPage", "@id": SITE + "/#faq",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    biz = {"@type": "RoofingContractor", "@id": BIZ_ID, "name": BRAND, "url": SITE + "/", "telephone": PHONE_TEL,
           "image": SITE + "/assets/img/roofstead-hero-roofers-shingle-roof.webp", "logo": SITE + "/assets/img/roofstead-logo.png",
           "description": "Roofstead is a roofing company for roof repair, roof replacement, storm and hail damage, emergency tarping, roof inspections, metal roofing, flat roofs and commercial roofing across the United States.",
           "parentOrganization": {"@id": ORG_ID},
           "areaServed": {"@type": "Country", "name": "United States", "sameAs": "https://en.wikipedia.org/wiki/United_States"},
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roofing services",
                               "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "serviceType": n}} for n, _, _ in SERVICES]},
           "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"},
           "knowsAbout": ["Roof repair", "Roof replacement", "Hail damage", "Asphalt shingles", "Metal roofing", "Flat roofing"]}
    webpage = {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "Roofing Company Near You for Roof Repair, Replacement and Storm Damage",
               "isPartOf": {"@id": WEB_ID}, "inLanguage": "en-US", "dateModified": UPDATED_ISO,
               "about": [{"@id": BIZ_ID}, {"@type": "Thing", "name": "Roof", "sameAs": "https://en.wikipedia.org/wiki/Roof"}],
               "mentions": [{"@type": "Thing", "name": "Roofer", "sameAs": "https://en.wikipedia.org/wiki/Roofer"},
                            {"@type": "Thing", "name": "Asphalt shingle", "sameAs": "https://en.wikipedia.org/wiki/Asphalt_shingle"},
                            {"@type": "Thing", "name": "Metal roof", "sameAs": "https://en.wikipedia.org/wiki/Metal_roof"},
                            {"@type": "Thing", "name": "Hail", "sameAs": "https://en.wikipedia.org/wiki/Hail"}],
               "primaryImageOfPage": SITE + "/assets/img/roofstead-hero-roofers-shingle-roof.webp"}
    return page("/", "Roofing Company Near You: Repair & Replacement | Roofstead",
                "Roofstead is a roofing company for roof repair and replacement nationwide: leaks, hail, wind, inspections, metal. 24/7, 10+ years. 1-800-555-0199.",
                body, org_nodes() + [biz, webpage, faq_ld])
