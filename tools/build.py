"""Build the Roofstead static site: python3 tools/build.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from layout import *
from imgs import img, MISSING
import build_home, build_services
from services_data import ORDER

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ROOT = os.path.join(SRC, "dist")
PAGES = []  # (path, priority)


def write(path, html, prio):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    if path == "/404.html":
        out = os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    if prio is not None:
        PAGES.append((path, prio))


def simple(path, name, title, desc, h1, intro, content, doc_line=None, extra_nodes=(), webtype="WebPage", prio=0.5):
    bc_html, bc_ld = crumbs([("/", "Home"), (path, name)])
    doc = f'<p class="doc-line">{doc_line}</p>' if doc_line else ""
    body = f"""{bc_html}
<section class="page-hero"><div class="wrap"><h1>{h1}</h1><p class="lead">{intro}</p></div></section>
<section><div class="wrap prose">{doc}{content}</div></section>
<section class="callband"><div class="wrap"><div><h2>Questions about your roof?</h2><p>Call Roofstead for roof repair, replacement, storm damage and inspections.</p></div>{call_btn()}</div></section>"""
    wp = {"@type": webtype, "@id": SITE + path + "#webpage", "url": SITE + path, "name": h1, "isPartOf": {"@id": WEB_ID},
          "inLanguage": "en-US", "dateModified": UPDATED_ISO, "breadcrumb": {"@id": bc_ld["@id"]}, "publisher": {"@id": ORG_ID}}
    write(path, page(path, title, desc, body, org_nodes() + [wp, bc_ld] + list(extra_nodes), active=path), prio)


ABOUT = f"""
<h2>Who we are</h2>
<p>Roofstead is a roofing company that repairs, replaces and inspects roofs on homes and commercial buildings across the United States, with more than 10 years in roofing and an emergency line open 24/7. The business is owned and operated by {OWNER}. We built Roofstead around one idea: a roof is the part of a building people think about least until it fails, so the help should be easy to reach, easy to understand and in writing.</p>
<h2>What we do</h2>
<ul class="checks">
<li>Roof repair for leaks, missing shingles, flashing, vents, valleys and soft decking</li>
<li>Full roof replacement, including tear-off, deck repair, underlayment, ventilation and new flashing</li>
<li>Storm, hail and wind damage inspections with photos and a written scope</li>
<li>Emergency roof tarping to stop water getting in</li>
<li>Asphalt shingle, metal, tile, slate, wood shake and flat or low-slope roofs</li>
<li>Residential, multi-family and commercial roofing</li>
</ul>
<h2>How we work</h2>
<p>Every job starts with an inspection and ends with a walk-through. In between, you get photos of what was found, a written list of the work, and materials chosen for your local weather and building code. Where a permit is required, it is pulled before work starts.</p>
<h2>What we will not claim</h2>
<p>We do not publish reviews we did not receive, ratings we cannot show, prices that depend on a roof we have not seen, or credentials we do not hold. Licensing rules for roofers differ from state to state, and in some states from city to city, so we encourage every customer to ask for license and insurance details before work begins. Our <a href="/editorial-policy/">editorial policy</a> explains how the information on this website is written and checked.</p>
<h2>About the photos</h2>
<p>The photos on this website are licensed stock images from Pexels that show typical roofing work. They are not photos of Roofstead jobs or crews.</p>
<h2>Contact</h2>
<p>The fastest way to reach us is by phone at <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a>. See the <a href="/contact/">contact page</a> for what to have ready when you call.</p>
"""

CONTACT = f"""
<h2>Call Roofstead</h2>
<p style="font-size:1.4rem;font-weight:800"><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></p>
<p>Our phone line is open 24/7. Call to report a leak or storm damage, book a roof inspection, or talk about a roof replacement.</p>
<h2>What to have ready when you call</h2>
<ul class="checks">
<li>The property address, including the ZIP code</li>
<li>Whether it is a house, a multi-family building or a commercial property</li>
<li>What you are seeing: a leak, missing shingles, hail or wind damage, or an old roof</li>
<li>Whether water is coming inside right now (we will talk about an emergency tarp first)</li>
<li>The roof type if you know it: asphalt shingle, metal, tile, slate or flat</li>
<li>The roof's approximate age, and any past repairs</li>
<li>Photos taken safely from the ground, if you have them</li>
</ul>
<h2>Where we work</h2>
<p>Roofstead serves homeowners and property managers in all 50 states and Washington, DC.</p>
<h2>Safety first</h2>
<p>Please do not climb onto a wet, icy, steep or storm-damaged roof. Most roof falls happen to homeowners doing their own checks. Photos from the ground or through an attic hatch are enough to start.</p>
"""

EDITORIAL = f"""
<h2>Who writes our content</h2>
<p>Content on roofstead.us is written and edited by the Roofstead team under the direction of {OWNER}, the owner of Roofstead. Pages are written for homeowners and property managers, in plain language, and reviewed before they are published.</p>
<h2>How we research</h2>
<ul class="checks">
<li>Building codes such as the International Residential Code (IRC) and International Building Code (IBC), and the versions adopted by states and cities</li>
<li>Roofing manufacturers' published installation instructions and warranty terms</li>
<li>Industry guidance from groups such as the National Roofing Contractors Association (NRCA)</li>
<li>Government sources, including state contractor licensing boards, state insurance departments, NOAA and FEMA</li>
<li>Published research, such as Verisk's annual U.S. Roof Report, for national roofing and storm data</li>
</ul>
<h2>Fact-checking and sources</h2>
<p>Facts, figures, laws and dates are checked against a primary source before publishing. Service pages list their main sources at the bottom of the page. Where a rule differs by state or city, we say so rather than give one answer for the whole country.</p>
<h2>What we do not do</h2>
<ul class="checks">
<li>We do not publish fake reviews, testimonials, ratings or awards.</li>
<li>We do not claim licenses, certifications or credentials we do not hold.</li>
<li>We do not publish prices for jobs we have not inspected.</li>
<li>We do not offer to negotiate insurance claims, act as a public adjuster, or waive deductibles.</li>
<li>We do not present stock photos as photos of our own jobs.</li>
</ul>
<h2>Review cycle</h2>
<p>Pages are reviewed at least once a year, and sooner when a law, building code or major product change affects them. Each page shows the date it was last updated or reviewed.</p>
<h2>Report an error</h2>
<p>If you find a mistake, call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> and tell us the page and the problem. We correct confirmed errors and update the page date.</p>
"""

DISCLAIMER = f"""
<h2>General information only</h2>
<p>The content on roofstead.us is general information about roofs, roofing materials, storm damage and home maintenance. It is not legal, insurance, engineering, financial or safety advice, and it may not apply to your roof, your policy or your local building code.</p>
<h2>Every roof is different</h2>
<p>Recommendations on this website are general. The right repair or replacement for a specific roof can only be decided after an inspection. Typical lifespans, timelines and cost factors are general ranges, not promises.</p>
<h2>Licensing and permits</h2>
<p>Roofing licenses, contractor registrations, permits and building codes vary by state, county and city. Information about these rules on this website is a starting point. Check with your state licensing board and local building department for the rules that apply to you.</p>
<h2>Insurance</h2>
<p>Roofstead is not an insurance company, an insurance agent or a public adjuster. We do not negotiate claims and we do not pay, waive or rebate insurance deductibles. Questions about coverage, deductibles and claim deadlines should go to your insurance company or a licensed professional.</p>
<h2>Safety</h2>
<p>Roof work is dangerous. Nothing on this website is an instruction to climb onto a roof. Never go onto a wet, icy, steep or storm-damaged roof.</p>
<h2>Photos</h2>
<p>Photos on this website are licensed stock images from Pexels showing typical roofing work. They do not show Roofstead jobs, crews or customers.</p>
<h2>Third-party links</h2>
<p>Links to other websites, such as government agencies and manufacturers, are provided for reference. Roofstead does not control those sites and is not responsible for their content.</p>
<h2>Calls</h2>
<p>Calls to Roofstead may be recorded for quality and training. See our <a href="/privacy-policy/">privacy policy</a> for details.</p>
"""

PRIVACY = f"""
<h2>Who we are</h2>
<p>This website, roofstead.us, is operated by Roofstead, owned by {OWNER}. This policy explains what information we collect when you visit the website or call us, how we use it, and the choices you have.</p>
<h2>Information we collect</h2>
<ul class="checks">
<li><strong>Phone calls.</strong> When you call, we receive your phone number, the time and length of the call, and the details you share, such as your name, property address and the roof problem.</li>
<li><strong>Call recordings.</strong> Calls may be recorded for quality, training and to keep an accurate record of your request. You will be told at the start of a recorded call.</li>
<li><strong>Website usage.</strong> We use Google Analytics to understand how visitors use the website, such as which pages are viewed, how long visits last, the type of device and browser, approximate location (city or region) and how visitors found us. Google Analytics uses cookies and similar technologies, and we record when a phone number on the site is tapped. We do not use this data to identify you personally.</li>
<li><strong>Technical data.</strong> Our hosting provider processes IP addresses and browser details to deliver pages and protect the site from abuse.</li>
</ul>
<h2>How we use information</h2>
<ul class="checks">
<li>To respond to your call and arrange an inspection, repair or replacement</li>
<li>To keep records of the work requested and performed</li>
<li>To improve the website and our service</li>
<li>To meet legal, tax and accounting obligations</li>
</ul>
<p>We do not sell your personal information, and we do not share it for cross-context behavioral advertising.</p>
<h2>Analytics and cookies</h2>
<p>Google Analytics is provided by Google LLC. Google processes this data under its own privacy policy, available at <a href="https://policies.google.com/privacy" rel="nofollow noopener" target="_blank">policies.google.com/privacy</a>, and explains how it uses data from sites that use its services at <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">policies.google.com/technologies/partner-sites</a>. You can block analytics cookies in your browser settings, or install the <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow noopener" target="_blank">Google Analytics opt-out browser add-on</a>. The site works the same with analytics blocked. We do not use advertising or remarketing cookies.</p>
<h2>Call recording and consent</h2>
<p>Federal law allows a call to be recorded with the consent of one party. Several states, including California, Florida, Illinois, Maryland, Massachusetts, Montana, New Hampshire, Pennsylvania and Washington, require the consent of everyone on the call. We give notice at the start of any recorded call so that every caller can consent or choose to end the call.</p>
<h2>Calls and text messages</h2>
<p>We contact you by phone or text only about the request you made. We follow the federal Telephone Consumer Protection Act (TCPA) and the National Do Not Call rules, and similar state laws. You can ask us to stop calling or texting you at any time.</p>
<h2>Your privacy rights</h2>
<p>Depending on where you live, state privacy laws may give you the right to know what personal information we hold about you, to correct it, to delete it, and to opt out of its sale or sharing. These laws include the California Consumer Privacy Act as amended by the CPRA, and consumer data privacy laws in states such as Virginia, Colorado, Connecticut, Texas and Oregon. Whether or not a specific law applies to us, we will honor reasonable requests to access, correct or delete your information. To make a request, call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a>. We may need to confirm your identity first.</p>
<h2>How long we keep information</h2>
<p>We keep call and job records for as long as needed to provide the service, handle warranty questions, and meet legal and tax requirements, and then delete or anonymize them.</p>
<h2>Security and data breaches</h2>
<p>We use reasonable safeguards to protect personal information. Every U.S. state has a data breach notification law. If a breach affects your personal information, we will notify you and any required authorities as those laws require.</p>
<h2>Children</h2>
<p>This website is not directed to children under 13, and we do not knowingly collect personal information from them, in line with the Children's Online Privacy Protection Act (COPPA).</p>
<h2>Changes to this policy</h2>
<p>We may update this policy. The date at the top shows when it last changed.</p>
"""

TERMS = f"""
<h2>Agreement to these terms</h2>
<p>By using roofstead.us, you agree to these terms. If you do not agree, please do not use the website. The website is operated by Roofstead, owned by {OWNER}.</p>
<h2>Use of the website</h2>
<p>You may use this website for personal, non-commercial purposes to learn about roofing and to contact Roofstead. You may not copy, scrape or republish the content in bulk, interfere with the website's operation, or use it for any unlawful purpose.</p>
<h2>No contract from browsing</h2>
<p>Information on this website is not an offer or a quote. Any roofing work is governed by a separate written estimate or contract that describes the scope, materials, price, schedule and warranty for that job. If anything on this website conflicts with your written contract, the contract controls.</p>
<h2>Estimates and hidden damage</h2>
<p>Estimates are based on what can be seen during an inspection. Damage hidden under the roof covering, such as rotted decking or framing, may only be found once work starts. Any added work should be described and agreed in writing before it is done.</p>
<h2>Right to cancel</h2>
<p>For home improvement contracts signed at your home, federal and state law may give you a period to cancel, such as the three-day cooling-off rule. Some states give extra cancellation rights for roofing contracts tied to insurance claims. Your contract will explain any cancellation rights that apply.</p>
<h2>Information accuracy</h2>
<p>We work to keep content accurate and current, but we do not guarantee that every statement is complete or applies to your situation. See the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Intellectual property</h2>
<p>The Roofstead name, logo, text and site design belong to Roofstead. Photos are licensed from Pexels under the Pexels license.</p>
<h2>Limitation of liability</h2>
<p>To the extent allowed by law, Roofstead is not liable for any loss or damage that results from relying on general information on this website. Nothing in these terms limits rights you have under consumer protection laws that cannot be waived.</p>
<h2>Governing law</h2>
<p>These terms are governed by applicable U.S. federal law and the laws of the state where the property or work is located, unless a written contract says otherwise.</p>
<h2>Changes</h2>
<p>We may update these terms. The date at the top shows when they last changed.</p>
<h2>Contact</h2>
<p>Questions about these terms: call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a>.</p>
"""

ACCESS = f"""
<h2>Our commitment</h2>
<p>Roofstead wants everyone to be able to use this website, including people who use screen readers, keyboard navigation, magnification or voice control. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA.</p>
<h2>What we do</h2>
<ul class="checks">
<li>Semantic HTML with one main heading per page and headings in order</li>
<li>Text alternatives (alt text) for meaningful images</li>
<li>Color contrast of at least 4.5:1 for body text</li>
<li>A skip link and visible focus outlines for keyboard users</li>
<li>Layouts that work at 360 pixels wide and when zoomed to 200%</li>
<li>Phone numbers as tappable links</li>
</ul>
<h2>Known limitations</h2>
<p>Some third-party content we link to, such as government or manufacturer websites, may not meet the same standard.</p>
<h2>Feedback and help</h2>
<p>If something on this website is hard to use, or you need information in another format, call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a>. Tell us the page and the problem, and we will help you get the information and work to fix the issue.</p>
"""


def prepare():
    import shutil
    if os.path.exists(ROOT):
        shutil.rmtree(ROOT)
    os.makedirs(ROOT)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(ROOT, "assets"))
    for f in ("favicon.svg", "favicon.ico", "site.webmanifest", "_headers", "_redirects"):
        shutil.copy(os.path.join(SRC, f), os.path.join(ROOT, f))


def build():
    prepare()
    write("/", build_home.build(), 1.0)
    write("/services/", build_services.hub(), 0.9)
    for k in ORDER:
        write(f"/services/{k}/", build_services.service_page(k), 0.9)
    simple("/about/", "About", "About Roofstead | Roofing Company Owned by Anjam Javed",
           "Roofstead repairs, replaces and inspects roofs on homes and commercial buildings across the US. Who we are, how we work, and what we won't claim.",
           "About Roofstead", "A roofing company for roof repair, replacement, storm damage and inspections, for homes and commercial buildings nationwide.",
           ABOUT + f'<figure style="margin:24px 0">{img("roofstead-roofers-on-roof-blue-sky", "Roofers working on a building roof under a blue sky")}</figure>',
           webtype="AboutPage", prio=0.6)
    simple("/contact/", "Contact", "Contact Roofstead | Call 1-800-555-0199 for Roof Help",
           "Call Roofstead at 1-800-555-0199 for roof repair, storm and hail damage, inspections and roof replacement. What to have ready when you call.",
           "Contact Roofstead", "Call for roof leaks, storm damage, inspections and roof replacement anywhere in the United States.",
           CONTACT, webtype="ContactPage", prio=0.6)
    simple("/editorial-policy/", "Editorial policy", "Editorial Policy | How Roofstead Writes and Checks Content",
           "How Roofstead researches, writes, fact-checks and updates roofing content, the sources we use, and what we never publish.",
           "Editorial policy", "How the roofing information on roofstead.us is researched, written, checked and kept up to date.",
           EDITORIAL, doc_line=f"Document: Roofstead editorial policy. Owner: {OWNER}. Last updated {UPDATED}.", prio=0.3)
    simple("/disclaimer/", "Disclaimer", "Disclaimer | Roofstead Roofing Information",
           "Roofstead website content is general roofing information, not legal, insurance or engineering advice. Licensing, insurance, photo and safety notes.",
           "Disclaimer", "What the information on this website is, and what it is not.",
           DISCLAIMER, doc_line=f"Document: Roofstead website disclaimer. Owner: {OWNER}. Last updated {UPDATED}.", prio=0.3)
    simple("/privacy-policy/", "Privacy policy", "Privacy Policy | Roofstead",
           "How Roofstead collects, uses and protects information from calls and website visits, call recording notice, and your state privacy rights.",
           "Privacy policy", "What information we collect when you call or visit roofstead.us, and how we handle it.",
           PRIVACY, doc_line=f"Document: Roofstead privacy policy. Owner and operator: {OWNER}. Effective and last updated {UPDATED}.", prio=0.3)
    simple("/terms/", "Terms of service", "Terms of Service | Roofstead",
           "The terms for using roofstead.us: website use, estimates and contracts, hidden damage, cancellation rights, liability and governing law.",
           "Terms of service", "The rules for using this website, and how they relate to any roofing contract you sign.",
           TERMS, doc_line=f"Document: Roofstead terms of service. Owner and operator: {OWNER}. Last updated {UPDATED}.", prio=0.3)
    simple("/accessibility/", "Accessibility", "Accessibility Statement | Roofstead",
           "Roofstead aims to meet WCAG 2.2 AA. What we do to make roofstead.us accessible, known limits, and how to get help by phone.",
           "Accessibility statement", "Our commitment to making roofstead.us usable for everyone.",
           ACCESS, doc_line=f"Document: Roofstead accessibility statement. Owner: {OWNER}. Last updated {UPDATED}.", prio=0.3)
    # 404
    body404 = f"""<section class="page-hero"><div class="wrap"><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p></div></section>
<section><div class="wrap prose"><h2>Try one of these</h2><ul class="checks"><li><a href="/">Roofstead home page</a></li><li><a href="/services/">Roofing services</a></li><li><a href="/about/">About Roofstead</a></li><li><a href="/contact/">Contact Roofstead</a></li></ul><p>Need help with a roof now? {call_btn()}</p></div></section>"""
    write("/404.html", page("/404.html", "Page Not Found | Roofstead", "The page you requested could not be found. Go to the Roofstead home page or call 1-800-555-0199.", body404, org_nodes(), noindex=True), None)
    # sitemap + robots
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{p}</loc><lastmod>{UPDATED_ISO}</lastmod><priority>{pr:.1f}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(PAGES), "pages; missing images:", sorted(set(MISSING)))


if __name__ == "__main__":
    build()
