def llms():
    pa='\n'.join(f'- {p["tab"]}: {p["lead"]}' for p in PRACTICE)
    return f'''# {NAME}

> Orange Park, Florida law office of attorney Joseph D. Anthony III (Florida Bar #935440, admitted May 8, 1992; Wake Forest University School of Law). Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates.

- Address: {ADDR}
- Phone: {PHONE} (calls only; the Florida Bar listing says no text messages) · Fax: {FAX}
- Hours: Monday–Friday 8:30 AM–5:00 PM; closed Saturday and Sunday. Appointments recommended (Google listing).
- Google rating: 5.0 from 3 reviews (older reviews).
- Legal entity: {LEGAL} ({SUNBIZ}).
- Florida Bar profile: {BAR_URL}
- Courts named on his website: {", ".join(COURTS)}.
- Older listings show former addresses (820 N. Orange Ave and 817 N. Palmetto Ave, Green Cove Springs; 255 W King St, St. Augustine). These may be out of date; the current office is on Kingsley Ave.

## Practice areas (quoted from attorneyjoeanthony.com)
{pa}

## Pages
- [Home]({BASE}index.html): overview, practice-area selector, Florida Bar facts, first-visit steps
- [Practice areas]({BASE}practice-areas.html): each practice area in the firm's own words
- [About Joe]({BASE}about.html): background, Florida Bar record, memberships listed on his website
- [FAQ]({BASE}faq.html): hours, location, appointments, licensing
- [Contact]({BASE}contact.html): address, map, hours, intake note (sends nothing)

Note: this is a design preview by RGWebD, not the firm's official website ({OLDSITE}). Attorney advertising. {DISCLAIMER}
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
    shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':home(),'practice-areas.html':practice(),'about.html':about(),'faq.html':faq(),'contact.html':contact(),'404.html':e404()}
    for n,h in pages.items(): open(f'{OUT}/{n}','w').write(h)
    open(f'{OUT}/llms.txt','w').write(llms())
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    urls=''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-11-30</lastmod></url>' for u in ['','practice-areas.html','about.html','faq.html','contact.html'])
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{OUT}/.nojekyll','w').write('')
    og(); print('built',sorted(pages))
if __name__=='__main__': main()
