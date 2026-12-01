# ---------- layout ----------
def head(title,desc,url,schema,abs_=False):
    pre=REPO if abs_ else ''
    lds=''.join(f'<script type="application/ld+json">{json.dumps(s,ensure_ascii=False)}</script>' for s in schema)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASE}{url}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:site_name" content="{E(NAME)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}og.jpg">
<meta name="theme-color" content="#0b1f19"><meta name="robots" content="index,follow">
<link rel="icon" href="{pre}favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{pre}brand/favicon-32.png"><link rel="apple-touch-icon" href="{pre}brand/favicon-180.png">
<link rel="preload" href="{pre}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}fonts/publicsans.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}fonts/caveat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}site.css"><script>document.documentElement.classList.add("js")</script>{lds}</head>'''
def header(cur,abs_=False):
    pre=REPO if abs_ else ''
    ac=lambda h:' aria-current=page' if h==cur else ''
    sub=''.join(f'<a href="{pre}practice/{p["slug"]}.html"{ac("practice/"+p["slug"]+".html")}>{E(p["tab"])}</a>' for p in PRACTICE)
    links=''
    for h,t in NAV[1:]:
        if h=='practice-areas.html':
            on=' aria-current=page' if (cur==h or cur.startswith('practice/')) else ''
            links+=f'<div class="dd"><a href="{pre}{h}"{on} class="dd-top">{t}<svg class="dd-c" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a><div class="dd-m"><a href="{pre}{h}" class="dd-all">All practice areas</a>{sub}</div></div>'
        else: links+=f'<a href="{pre}{h}"{ac(h)}>{t}</a>'
    mlinks=''
    for i,(h,t) in enumerate(NAV,1):
        mlinks+=f'<a href="{pre}{h}"{ac(h)}><small>{i}.</small>{t}</a>'
        if h=='practice-areas.html': mlinks+=f'<div class="mm-sub">{sub}</div>'
    return f'''<a class="skip" href="#main">Skip to content</a><div class="inkbar" aria-hidden="true"><i></i><b></b></div>
<header class="nav" id="top"><div class="nav-in"><a class="brand" href="{pre}index.html" aria-label="Attorney Joe Anthony, home"><img src="{pre}brand/logo-plaque.webp" alt="Attorney Joe Anthony" width="1200" height="306"></a>
<nav class="links" aria-label="Main">{links}</nav><div class="nav-cta"><a class="btn call sm" href="{TEL}">{I["phone"]}<span>{PHONE}</span></a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mmenu"><i></i><i></i><i></i></button></div></div></header>
<div class="mmenu" id="mmenu" aria-hidden="true"><div class="mm-in"><p class="mm-k">Agenda</p>{mlinks}<div class="mm-cta">{btn_call()}{btn_note()}</div><p class="mm-a">{ADDR}<br>{HOURS_TXT}</p></div></div>'''
def footer(abs_=False):
    CREDITS=' · '.join(f'<a href="{COMMONS[k]}" target="_blank" rel="noopener">{E(PH[k][2])}</a>' for k in COMMONS)
    pre=REPO if abs_ else ''
    links=''.join(f'<a href="{pre}{h}">{t}</a>' for h,t in NAV)
    soc=''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in SOCIAL)
    return f'''<footer class="foot"><div class="foot-lamp" aria-hidden="true"></div><div class="wrap foot-g">
<div class="f-brand"><img src="{pre}brand/logo-plaque.webp" alt="Attorney Joe Anthony" width="1200" height="306" loading="lazy"><p>{E(NAME)}<br><span class="muted">{E(LEGAL)}</span></p>
<button class="chain" type="button" aria-pressed="false"><span class="chain-c" aria-hidden="true"></span><span class="chain-t">Pull the lamp chain</span></button></div>
<div><h3 class="f-h">Visit</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p>{HOURS_TXT}<br>Sat–Sun closed</p></div>
<div><h3 class="f-h">Call</h3><p><a href="{TEL}">{PHONE}</a><br><span class="muted">Fax {FAX}</span><br><span class="muted">Calls only, no texts</span></p><h3 class="f-h">Elsewhere</h3><nav class="f-soc" aria-label="Profiles">{soc}</nav></div>
<div><h3 class="f-h">Pages</h3><nav class="f-links" aria-label="Footer">{links}</nav></div></div>
<div class="wrap f-legal"><p><strong>Attorney advertising.</strong> {DISCLAIMER}</p><p>{NOT_ADVICE}</p><p>{REVIEW_NOTE} Responsible attorney: {ATTY}, {ADDR}.</p>
<p class="f-small">© 2026 {E(NAME)} · Design preview by RGWebD, not the official website </p><p class="f-small f-cred">Photo credits: {CREDITS}</p></div></footer>
<div class="mbar" aria-label="Quick actions"><a href="{TEL}">{I["phone"]}<span>Call</span></a><a href="{DIRS}" target="_blank" rel="noopener">{I["pin"]}<span>Directions</span></a><a href="{pre}contact.html#intake">{I["pen"]}<span>Note</span></a></div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button type="button" aria-label="Dismiss design preview notice">×</button></div>
<script src="{pre}site.js" defer></script></body></html>'''
def page(cur,title,desc,url,body,schema,abs_=False,intro=False):
    intro_html=f'''<div class="boot" hidden aria-hidden="true"><div class="boot-lamp"><span class="bl-shade"></span><span class="bl-stem"></span><span class="bl-chain"></span><span class="bl-glow"></span></div><div class="boot-plate"><img src="brand/logo-plaque.webp" alt="" width="1200" height="306"></div><p class="boot-k">Orange Park · Florida Bar since 1992</p></div>''' if intro else ''
    return head(title,desc,url,schema,abs_=abs_)+f'<body class="p-{cur.split(".")[0]}">'+intro_html+header(cur,abs_)+f'<main id="main">{body}</main>'+footer(abs_)
# ---------- components ----------
def nameplate():
    return f'''<div class="plate-chip"><a class="pc-plate" href="{BAR_URL}" target="_blank" rel="noopener"><span class="pc-k">The Florida Bar</span><b>Admitted 1992 · #935440</b><span class="pc-s">Member in good standing</span></a>{status()}</div>'''
def frame(k,cls='',lazy=True,cap=True,clip=True):
    return f'''<figure class="frame {cls}">{'<span class="clip" aria-hidden="true"></span>' if clip else ''}<div class="fr-in">{img(k,lazy=lazy)}</div></figure>'''
def plate_frame(cls=''):
    return f'''<figure class="frame plateonly {cls}"><div class="fr-in desk-felt"><img src="brand/logo-plaque.webp" alt="Joe Anthony’s nameplate logo" width="1200" height="306" loading="lazy"></div></figure>'''
def phero(re_,title,lead,photo,crumb,ctas=True,sr=None):
    right=frame(photo,'ph-frame',lazy=False) if photo else plate_frame('ph-frame')
    return f'''<section class="phero"><div class="glow" aria-hidden="true"></div><div class="wrap phero-g">
<div class="ph-pad pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
<p class="re hand">Re: {re_}</p><h1 class="rise">{title}</h1><p class="lede">{lead}</p>{f'<div class="ctas">{btn_call()}{btn_note()}</div>' if ctas else ''}</div></div>
{right}</div></section>'''
def cta_band(title,sub,word='COUNSEL'):
    return f'''<section class="cta-band"><div class="cb-glow" aria-hidden="true"></div><div class="cta-word" aria-hidden="true">{word}</div><div class="wrap cta-in">{kick("Pick up the phone")}<h2 class="rise">{title}</h2><p class="lede">{sub}</p>
<div class="ctas">{btn_call('xl')}{btn_note('ghost xl')}</div><p class="cta-note">{status('st-cta')} <span>{HOURS_TXT} · {STREET}, {CITY}</span></p></div></section>'''
def inknum(val,label):
    return f'''<div class="inknum rv"><p class="in-v"><span class="in-ink" aria-hidden="true">{E(val)}</span><span class="sr">{E(val)}</span>{INK_CIRC}</p><p class="in-l">{label}</p></div>'''
def card_review(n,when,s,text):
    return f'''<figure class="icard rv"><span class="clip" aria-hidden="true"></span><blockquote class="rq"><p>“{E(text)}”</p></blockquote><figcaption><b>{E(n)}</b><span class="tag">Google review · {s} stars</span><span class="muted">{E(when)}</span></figcaption></figure>'''
def marquee():
    words=[p['tab'] for p in PRACTICE]+['Orange Park','Clay County','Florida Bar since 1992']
    row=''.join(f'<span>{E(w)}</span><i aria-hidden="true">✓</i>' for w in words)
    return f'<div class="marq" aria-hidden="true"><div class="marq-t">{row}{row}</div></div>'
def consult(tid='cn'):
    tabs=''.join(f'<button role="tab" type="button" id="{tid}-t-{p["id"]}" aria-controls="{tid}-p-{p["id"]}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}"><small>{i+1:02d}</small><span>{E(p["chip"])}</span></button>' for i,p in enumerate(PRACTICE))
    panels=''
    for i,p in enumerate(PRACTICE):
        notes=''.join(f'<li style="--i:{j}"><span class="hand">{E(x)}</span></li>' for j,x in enumerate(p['notes']))
        panels+=f'''<div class="cn-p" role="tabpanel" id="{tid}-p-{p["id"]}" aria-labelledby="{tid}-t-{p["id"]}" tabindex="0"{"" if i==0 else " hidden"}>
<p class="re hand w" style="--i:0">Re: {E(p["tab"])}</p><p class="cn-q w" style="--i:1">{E(p["lead"])}</p>
<ul class="cn-notes">{notes}</ul><div class="cn-act w" style="--i:6">{btn_call('sm','Call about this')}{btn_note('ghost sm','Start a note',p['id'])}<a class="lnk" href="practice/{p["slug"]}.html">{E(p["tab"])} page {I["arrow"]}</a></div></div>'''
    return f'''<div class="consult rv"><div class="cn-tabs" role="tablist" aria-label="What brings you in?" aria-orientation="vertical">{tabs}</div>
<div class="cn-pad pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body cn-body">{panels}</div><div class="cn-sheet" aria-hidden="true"></div></div></div>
<p class="cn-foot">General information, not legal advice. Use ↑ ↓ to move between topics.</p>'''
def margin_notes():
    items=[('since ’92',f'Admitted to The Florida Bar on {BAR["admitted"]}. Law degree from {BAR["school"]}.',),
           ('13 yrs','Spent 13 years with the Public Defender’s Office in St. Johns and Putnam counties before opening his own practice.'),
           ('fed. court',f'Also admitted to the {BAR["federal"]}.'),
           ('1 lawyer','A one-attorney practice on Kingsley Avenue in Orange Park.')]
    return '<div class="mnotes">'+''.join(f'<div class="mn rv"><p class="mn-m hand" aria-hidden="true">{E(m)}</p><p class="mn-t">{E(t)}</p></div>' for m,t in items)+'</div>'
def visit_steps():
    st=[('Call the office',f'<a href="{TEL}">{PHONE}</a>, Monday to Friday, 8:30 AM to 5 PM. Calls only, no texts.'),
        ('Set an appointment','Appointments are recommended, so call ahead to set a time.'),
        ('Come to Suite 3',f'{ADDR}. Wheelchair-accessible parking and entrance.')]
    li=''.join(f'<li class="vs"><span class="vs-n hand">{i}.</span>{INK_CHECK}<div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(st,1))
    return f'<ol class="visit pad-lines">{li}</ol>'
def hours_chart():
    days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    cols=''.join(f'<div class="hc-d" data-day="{i}"><span class="hc-n">{d}</span><div class="hc-track">{"<span class=hc-bar></span>" if i<5 else "<span class=hc-x>Closed</span>"}</div></div>' for i,d in enumerate(days))
    return f'''<div class="hchart" role="img" aria-label="Office hours: Monday to Friday 8:30 AM to 5 PM, closed Saturday and Sunday"><div class="hc-axis" aria-hidden="true"><span style="--t:0">8 AM</span><span style="--t:.4">12 PM</span><span style="--t:.8">4 PM</span><span style="--t:1">6 PM</span></div><div class="hc-cols">{cols}<span class="hc-now" hidden></span></div></div>'''
