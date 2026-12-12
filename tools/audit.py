"""Self-audit for built pages: python3 tools/audit.py"""
import os,re,glob,json,html
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
BANNED=[r'24/7',r'24 hours',r'24-hour',r'around the clock',r'\bcertified\b',r'5-star',r'award-winning',r'free estimate',r'years in business',r'10\+ years',r'placeholder',r'lorem',r'coming soon',r'example\.com',r'minutes away',r'live person',r'insured and bonded']
files=[f for f in glob.glob(ROOT+'/**/*.html',recursive=True) if '/tools/' not in f]
paths={('/'+os.path.relpath(f,ROOT)).replace('index.html','').replace('//','/') for f in files}
issues=[];titles={};descs={}
def text(h):
    h=re.sub(r'<(script|style)[^>]*>.*?</\1>','',h,flags=re.S); h=re.sub(r'<header.*?</header>|<footer.*?</footer>','',h,flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>',' ',h))
for f in sorted(files):
    p=('/'+os.path.relpath(f,ROOT)).replace('index.html','')
    h=open(f).read()
    t=re.search(r'<title>(.*?)</title>',h).group(1); d=re.search(r'name="description" content="(.*?)"',h).group(1)
    if len(t)>60: issues.append((p,'title>60',len(t)))
    if len(d)>155: issues.append((p,'meta>155',len(d)))
    if t in titles: issues.append((p,'dup title',titles[t]))
    titles[t]=p
    if d in descs: issues.append((p,'dup meta',descs[d]))
    descs[d]=p
    h1=len(re.findall(r'<h1',h))
    if h1!=1: issues.append((p,'h1 count',h1))
    lv=[int(x) for x in re.findall(r'<h([1-6])',h)]
    for a,b in zip(lv,lv[1:]):
        if b>a+1: issues.append((p,'skipped heading',f'h{a}->h{b}'));break
    for m in re.findall(r'<img [^>]*>',h):
        if 'alt="' not in m or 'width=' not in m: issues.append((p,'img attr',m[:60]))
    for u in re.findall(r'href="(/[^"#]*)"',h):
        if u.startswith('/assets') or u in ('/favicon.svg','/favicon.ico','/site.webmanifest'): 
            if not os.path.exists(ROOT+u): issues.append((p,'missing asset',u))
            continue
        if u not in paths: issues.append((p,'broken link',u))
    for m in re.findall(r'src="(/[^"]+)"',h):
        if not os.path.exists(ROOT+m): issues.append((p,'missing src',m))
    tx=text(h)
    for b in BANNED:
        if re.search(b,tx,re.I): issues.append((p,'banned',b))
    for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S): json.loads(s)
    tels=set(re.findall(r'href="tel:([^"]+)"',h))
    if tels-{'+18005550199'}: issues.append((p,'phone',tels))
    words=len(re.findall(r"[A-Za-z0-9'’-]+",re.sub(r'<nav class="crumbs.*?</nav>','',tx)))
    print(f'{p:22} words={words:5}  title={len(t)} meta={len(d)} kb={len(h)//1024}')
print('ISSUES:',len(issues))
for i in issues: print(' ',i)
