def llms():
    pa='\n'.join(f'- [{p["tab"]}]({BASE}practice/{p["slug"]}.html): {p["lead"]}' for p in PRACTICE)
    return f'''# {NAME}

> Orange Park, Florida law office of attorney Joseph D. Anthony III (Florida Bar #935440, admitted May 8, 1992; Wake Forest University School of Law). Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates.

- Address: {ADDR}
- Phone: {PHONE} (calls only, no text messages) · Fax: {FAX} · Email: {EMAIL}
- Hours: Monday–Friday 8:30 AM–5:00 PM; closed Saturday and Sunday. Appointments recommended.
- Google rating: 5.0 from 3 reviews.
- Legal entity: {LEGAL} ({SUNBIZ}).
- Florida Bar profile: {BAR_URL}
- Background: 13 years with the Public Defender’s Office in St. Johns and Putnam counties, including four years on death penalty cases; President of the St. Johns County Bar Association in 2010; admitted to the U.S. District Court, Middle District of Florida.
- Courts: {", ".join(COURTS)}.

## Practice areas
{pa}

## Pages
- [Home]({BASE}index.html): overview, practice-area selector, Florida Bar facts, first-visit steps
- [Practice areas]({BASE}practice-areas.html): hub linking each practice area page and the courts served
- [About Joe]({BASE}about.html): background, Florida Bar record, career history
- [FAQ]({BASE}faq.html): hours, location, appointments, licensing
- [Contact]({BASE}contact.html): address, map, hours, intake note (sends nothing)

Each practice page covers how that kind of matter usually moves in Florida, common situations and general FAQs. General information only, not legal advice.

Attorney advertising. {DISCLAIMER} Design preview by RGWebD.
'''
def og():
    from PIL import Image, ImageDraw, ImageFilter
    W,H=1200,630; im=Image.new('RGB',(W,H),'#0b1f19'); d=ImageDraw.Draw(im)
    glow=Image.new('L',(W,H),0); ImageDraw.Draw(glow).ellipse((-200,-300,700,450),fill=150); glow=glow.filter(ImageFilter.GaussianBlur(120))
    im=Image.composite(Image.new('RGB',(W,H),'#3d6b3a'),im,glow)
    pad=Image.new('RGB',(470,560),'#fbf0b2'); pd=ImageDraw.Draw(pad)
    for y in range(90,560,30): pd.line((0,y,470,y),fill='#a9c4d8',width=2)
    pd.line((60,0,60,560),fill='#d96a5f',width=3); pd.rectangle((0,0,470,40),fill='#7a1f2b')
    pad=pad.rotate(4,expand=True,fillcolor=None); 
    im.paste(pad,(690,60))
    por=Image.open(f'{ROOT}/img/{PH["joe"][0]}.webp').convert('RGB'); por=por.resize((240,int(por.height*240/por.width)))
    fr=Image.new('RGB',(por.width+28,por.height+28),'#c9a24a'); fr.paste(por,(14,14)); im.paste(fr,(860,170))
    lg=Image.open(f'{ROOT}/brand/logo-plaque.png').convert('RGBA'); lg=lg.resize((620,int(lg.height*620/lg.width))); im.paste(lg,(60,190),lg)
    from PIL import ImageFont
    try: f=ImageFont.truetype(f'{ROOT}/fonts/src_PublicSans.ttf',30)
    except Exception: f=None
    d=ImageDraw.Draw(im); d.text((64,370),'Orange Park, FL · Florida Bar since 1992',fill='#f6f0e1',font=f); d.text((64,416),'(904) 531-9092',fill='#e9cf8a',font=f)
    im.save(f'{OUT}/og.jpg',quality=86)
def main():
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            pth=os.path.join(OUT,n); shutil.rmtree(pth) if os.path.isdir(pth) else os.remove(pth)
    os.makedirs(OUT,exist_ok=True)
    for d in ('img','fonts','brand'): os.makedirs(f'{OUT}/{d}',exist_ok=True)
    for n in os.listdir(f'{ROOT}/img'): shutil.copy(f'{ROOT}/img/{n}',f'{OUT}/img/{n}')
    for n in os.listdir(f'{ROOT}/fonts'):
        if n.endswith('.woff2'): shutil.copy(f'{ROOT}/fonts/{n}',f'{OUT}/fonts/{n}')
    for n in os.listdir(f'{ROOT}/brand'):
        if not n.startswith('_'): shutil.copy(f'{ROOT}/brand/{n}',f'{OUT}/brand/{n}')
    shutil.copy(f'{ROOT}/brand/favicon.ico',f'{OUT}/favicon.ico')
    open(f'{ROOT}/src/site.css','w').write(''.join(open(f'{ROOT}/src/c{i}.css').read() for i in range(1,7))); shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':home(),'practice-areas.html':practice(),'about.html':about(),'faq.html':faq(),'contact.html':contact(),'404.html':e404()}
    os.makedirs(f'{OUT}/practice',exist_ok=True)
    for i,p in enumerate(PRACTICE):
        h=practice_page(i,p)
        h=re.sub(r'(href|src)="(?!https?:|#|tel:|mailto:|/|data:|\.\./)([^"]*)"',lambda m:f'{m.group(1)}="../{m.group(2)}"',h)
        pages[f'practice/{p["slug"]}.html']=h
    for n,h in pages.items(): open(f'{OUT}/{n}','w').write(h)
    open(f'{OUT}/llms.txt','w').write(llms())
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    urls=''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-11-30</lastmod></url>' for u in ['','practice-areas.html']+[f'practice/{p["slug"]}.html' for p in PRACTICE]+['about.html','faq.html','contact.html'])
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{OUT}/.nojekyll','w').write('')
    og(); checks(); print('built',sorted(pages))
def checks():
    hedge=re.compile(r'\b(?:from his website|from his site|per his|his website|his site|his own website|his old site|as published|according to|please confirm|as listed|Florida Bar listing|Google listing|Bar listing|quoted from|Wayback)\b|class="src"',re.I)
    old=re.compile(r'attorneyjoeanthony\.com/?(?!@)|web\.archive\.org',re.I)
    bad=[]
    for dp,_,fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(('.html','.txt','.xml')): continue
            t=open(os.path.join(dp,f)).read()
            t2=t.replace(EMAIL,'')
            for m in hedge.finditer(t): bad.append(f'hedge {f}: {m.group(0)}')
            for m in old.finditer(t2): bad.append(f'old-domain {f}: {t2[max(0,m.start()-40):m.end()+10]}')
    # every practice area must appear on the demo: listed on the hub and reachable on a page (own page, or a grouped page via 'slug')
    hub=open(f'{OUT}/practice-areas.html').read()
    for p in PRACTICE:
        if E(p['tab']) not in hub: bad.append('practice area missing from hub: '+p['tab'])
        if not os.path.exists(f'{OUT}/practice/{p["slug"]}.html'): bad.append('practice area has no page: '+p['tab'])
    if bad: raise SystemExit('BUILD CHECK FAILED\n'+'\n'.join(bad))
    print('checks ok: no hedges, no old-domain links, all',len(PRACTICE),'practice areas on the demo')
if __name__=='__main__': main()
