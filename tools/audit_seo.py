"""Rule checks: keyword placement, duplicate paragraphs, reading level, in-text inbound links."""
import os, re, glob, html, collections
def _syl(w):
    w=w.lower(); v=re.findall(r'[aeiouy]+',w); n=len(v)
    if w.endswith('e') and n>1 and not w.endswith(('le','ee')): n-=1
    return max(1,n)
def fk(t):
    sents=max(1,len(re.findall(r'[.!?]+(\s|$)',t))); words=re.findall(r"[A-Za-z']+",t)
    return 0.39*len(words)/sents+11.8*sum(_syl(w) for w in words)/max(1,len(words))-15.59
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist'))
KW = {'/services/roof-repair/': 'roof repair', '/services/roof-replacement/': 'roof replacement',
      '/services/storm-damage-roof-repair/': 'storm damage roof repair', '/services/emergency-roof-repair/': 'emergency roof repair',
      '/services/roof-inspection/': 'roof inspection', '/services/metal-roofing/': 'metal roofing', '/services/': 'roofing services', '/': 'roofing company'}
pages = {}
for f in glob.glob(ROOT + '/**/index.html', recursive=True):
    p = '/' + os.path.relpath(f, ROOT).replace('index.html', '')
    pages[p.replace('//', '/')] = open(f).read()
def main(h): return re.search(r'<main id="main">(.*)</main>', h, re.S).group(1)
def strip(h): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()
issues = []
for p, kw in KW.items():
    h = pages[p]; m = main(h); low = strip(m).lower()
    t = re.search(r'<title>(.*?)</title>', h).group(1).lower(); d = re.search(r'name="description" content="(.*?)"', h).group(1).lower()
    h1 = strip(re.search(r'<h1>(.*?)</h1>', m).group(1)).lower(); h2s = [strip(x).lower() for x in re.findall(r'<h2>(.*?)</h2>', m)]
    body = strip(re.sub(r'<nav class="crumbs.*?</nav>', '', m)).lower(); first100 = ' '.join(body.split()[:100])
    chk = {'title': kw in t, 'meta': kw in d, 'h1': kw in h1, 'first100': kw in first100, 'h2': any(kw in x for x in h2s)}
    bad = [k for k, v in chk.items() if not v]
    if bad: issues.append((p, 'keyword missing in', bad))
# duplicate paragraphs (>=14 words) across pages
seen = collections.defaultdict(set)
for p, h in pages.items():
    for para in re.findall(r'<(?:p|li)>(.*?)</(?:p|li)>', main(h), re.S):
        tx = strip(para)
        if len(tx.split()) >= 14: seen[tx].add(p)
dups = [(t[:70], sorted(ps)) for t, ps in seen.items() if len(ps) > 1]
for d in dups: issues.append(('dup paragraph', d))
# reading level + inbound in-text links
inbound = collections.Counter()
for p, h in pages.items():
    m = main(h)
    m2 = re.sub(r'<a class="card[^"]*".*?</a>|<nav class="crumbs.*?</nav>', '', m, flags=re.S)
    for u in set(re.findall(r'href="(/services/[^"#]*)"', m2)):
        if u != p: inbound[u] += 1
    if p.startswith('/services/') or p == '/':
        txt = strip(re.sub(r'</(li|p|h[1-6]|td|th|summary|figcaption)>', '. ', re.sub(r'<ul class="sources">.*?</ul>', '', m, flags=re.S)))
        print(f'{p:40} FK grade {fk(txt):4.1f}')
for p in KW:
    if p.startswith('/services/') and p != '/services/':
        print(f'{p:40} in-text inbound links {inbound[p]}')
        if inbound[p] < 3: issues.append((p, 'inbound<3', inbound[p]))
imgs = [(os.path.basename(f), os.path.getsize(f)) for f in glob.glob(ROOT + '/assets/img/*') if os.path.getsize(f) > 200000]
if imgs: issues.append(('images >200KB', imgs))
print('SEO ISSUES:', len(issues)); [print(' ', i) for i in issues]
