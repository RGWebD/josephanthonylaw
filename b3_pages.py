# ---------- pages ----------
def home():
    agenda=''.join(f'<li style="--i:{i}"><a href="practice/{p["slug"]}.html" class="hand">{E(p["tab"])}</a></li>' for i,p in enumerate(PRACTICE))
    pen='<svg class="pen" viewBox="0 0 400 40" aria-hidden="true"><defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2b2a"/><stop offset=".4" stop-color="#0d0d0d"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="pb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d892"/><stop offset=".5" stop-color="#c9a24a"/><stop offset="1" stop-color="#7d5f22"/></linearGradient></defs><path d="M30 20 L70 10 L300 10 Q330 10 345 20 Q330 30 300 30 L70 30 Z" fill="url(#pg)"/><rect x="200" y="10" width="14" height="20" fill="url(#pb)"/><rect x="290" y="10" width="6" height="20" fill="url(#pb)"/><path d="M30 20 L70 12 L70 28 Z" fill="url(#pb)"/><path d="M2 20 L32 16 L32 24 Z" fill="#d9c27a"/><line x1="4" y1="20" x2="28" y2="20" stroke="#5a4a1c" stroke-width="1"/><rect x="215" y="6" width="80" height="5" rx="2" fill="url(#pb)"/></svg>'
    t=f'''<section class="hero"><div class="blotter" aria-hidden="true"></div><div class="lampcone" aria-hidden="true"></div><canvas class="motes" aria-hidden="true"></canvas>
<div class="lamp" aria-hidden="true"><span class="l-shade"></span><span class="l-bulb"></span><span class="l-chain"></span></div>
<div class="wrap hero-g"><div class="hero-copy">{kick(f"{NAME} · Orange Park, FL")}
<h1><span class="sr">Joseph D. Anthony III, attorney in Orange Park, Florida: criminal defense, DUI, family law, personal injury, traffic tickets and wills.</span><span aria-hidden="true" class="h1v"><span class="ln">Sit down.</span><span class="ln">Start from the</span><span class="ln"><em>beginning.{INK_UL}</em></span></span></h1>
<p class="lede">Criminal defense, DUI, family law, personal injury, traffic tickets and wills, from an Orange Park attorney admitted to The Florida Bar in 1992.</p>
<div class="ctas">{btn_call('lg')}{btn_note('ghost lg')}</div>{nameplate()}</div>
<div class="hero-desk"><div class="pad hero-pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><p class="pad-date hand" aria-hidden="true">Initial consultation</p><p class="pad-sub">What he handles</p><ol class="agenda">{agenda}</ol><p class="pad-foot hand">Suite 3 · 1734 Kingsley Ave</p></div></div>
{frame('joe','hero-frame',lazy=False,cap=False)}{pen}</div></div>
<a class="scroll-cue" href="#consult" aria-label="Scroll to consult notes"><span></span></a></section>
{marquee()}
<section class="sec consult-sec" id="consult"><div class="wrap">{sec_h('Consult notes','What brings you in?','Pick what happened. The pad turns to that kind of matter, with a page of its own to read next.')}{consult()}</div></section>
<section class="sec paper mnotes-sec"><div class="wrap mn-g"><div>{sec_h('Margin notes','Who you’d be talking to','Joseph D. Anthony III runs a one-attorney office on Kingsley Avenue. Admitted in 1992, he spent 13 years at the Public Defender’s Office before opening his own practice.')}
<a class="lnk" href="about.html">More about Joe {I["arrow"]}</a></div>{margin_notes()}</div></section>
<section class="sec nums-sec"><div class="wrap">{sec_h('Underlined twice','The numbers on file')}
<div class="nums">{inknum('1992','Admitted to The Florida Bar')}{inknum('13','Years at the Public Defender’s Office')}{inknum('6','Practice areas')}{inknum('2010','St. Johns County Bar Association president')}</div></div></section>
<section class="sec rev-sec"><div class="wrap rev-g"><div>{sec_h('From the client file','In a client’s words')}<p class="rating-line">{stars()}<b>5.0</b><span>on Google from 3 reviews</span></p><p class="muted small">All three reviews are several years old. <a href="{GMAPS}" target="_blank" rel="noopener">Read them on Google</a>.</p></div>
{card_review(*REVIEWS[0])}</div></section>
<section class="sec paper visit-sec"><div class="wrap vs-g"><div>{sec_h('Your first visit','On one page','No forms to mail and nothing to download. It starts with a phone call.')}</div><div class="pad visit-pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body">{visit_steps()}</div></div></div></section>
<section class="sec teasers-sec"><div class="wrap">{sec_h('Next on the agenda','Read the rest of the file')}
<div class="teasers"><a class="tz rv" href="practice-areas.html"><span class="tz-img tz-pad" aria-hidden="true"><span class="hand">Criminal · DUI · Family</span><span class="hand">Injury · Traffic · Wills</span></span><span class="tz-k hand">Re: practice areas</span><h3>Six kinds of cases</h3><p>Criminal, DUI, family, injury, traffic and wills, each with its own page.</p><span class="lnk">Open {I["arrow"]}</span></a>
<a class="tz rv" href="about.html"><span class="tz-img tz-plate" aria-hidden="true"><img src="brand/logo-plaque.webp" alt="" width="1200" height="306" loading="lazy"></span><span class="tz-k hand">Re: the attorney</span><h3>About Joe Anthony</h3><p>Florida Bar record, education, and his years at the Public Defender’s Office.</p><span class="lnk">Open {I["arrow"]}</span></a>
<a class="tz tz-photo rv" href="contact.html"><span class="tz-img">{img('room')}</span><span class="tz-k hand">Re: the office</span><h3>Suite 3, Kingsley Ave</h3><p>Hours, map, and an intake note you can bring to the call.</p><span class="lnk">Open {I["arrow"]}</span></a></div></div></section>
{cta_band('The lamp’s on weekdays, 8:30 to 5.','One call to the office is the first step.')}'''
    return page('index.html',f'Joseph D. Anthony III, Attorney in Orange Park, FL | Criminal, DUI, Family Law','Orange Park, FL attorney Joseph D. Anthony III (Florida Bar since 1992): criminal defense, DUI, family law, personal injury, traffic tickets, wills. 1734 Kingsley Ave, Suite 3. Call (904) 531-9092.','',t,[schema_firm()]+schema_reviews(),intro=True)
def practice():
    finder=''.join(f'<a class="fchip" href="practice/{p["slug"]}.html"><span class="hand">{E(p["chip"])}</span></a>' for p in PRACTICE)
    secs=''
    for i,p in enumerate(PRACTICE):
        notes=''.join(f'<li><span class="hand">{E(x)}</span></li>' for x in p['notes'])
        secs+=f'''<section class="pa rv" id="{p["id"]}"><div class="pa-num hand" aria-hidden="true">{i+1:02d}</div><div class="pad pa-pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body">
<p class="re hand">Re: {E(p["tab"])}</p><h2><a href="practice/{p["slug"]}.html">{E(p["tab"])}</a></h2><p class="pa-q">{E(p["lead"])}</p><p class="pa-steps-k">Inside: how a {E(p["tab"].lower())} matter usually moves in Florida, common situations, and questions people ask.</p>
<div class="ctas"><a class="btn sm" href="practice/{p["slug"]}.html">{I["arrow"]}<span>Open the {E(p["tab"].lower())} page</span></a>{btn_call('ghost sm','Call about this')}</div></div></div>
<aside class="pa-margin"><p class="pa-mk">Margin notes</p><ul class="pa-notes">{notes}</ul></aside></section>'''
    courts=''.join(f'<li>{E(c)}</li>' for c in COURTS)
    t=phero('practice areas','Six kinds of cases, one attorney','Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates. Each one has its own page, with how that kind of matter usually moves in Florida.', 'court','Practice Areas')+f'''
<section class="sec finder-sec"><div class="wrap"><p class="kick"><span>Start with what happened</span></p><nav class="finder" aria-label="Practice area pages">{finder}</nav></div></section>
<section class="sec pa-sec"><div class="wrap">{secs}</div></section>
<section class="sec paper courts-sec"><div class="wrap">{sec_h('Where he works','Courts across Northeast Florida','The office is in Orange Park. Joe Anthony appears in courts throughout the region.')}<ul class="courts">{courts}</ul></div></section>
{cta_band('Charged, stopped or served?','Call Attorney Joe Anthony before you do anything.','COUNSEL')}'''
    sch=[schema_firm(),crumbs('Practice Areas','practice-areas.html'),{"@context":"https://schema.org","@type":"ItemList","name":"Practice areas","itemListElement":[{"@type":"ListItem","position":i+1,"name":p['tab'],"url":BASE+f"practice/{p['slug']}.html"} for i,p in enumerate(PRACTICE)]}]
    return page('practice-areas.html','Practice Areas | Criminal, DUI, Family, Injury, Traffic, Wills | Joseph D. Anthony III','Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates with Orange Park attorney Joseph D. Anthony III. Call (904) 531-9092.','practice-areas.html',t,sch)
PICON={
 'scales':'<path d="M32 8v46M20 54h24M12 18h40M12 18 4 34a8 8 0 0 0 16 0L12 18zm40 0-8 16a8 8 0 0 0 16 0l-8-16z"/><circle cx="32" cy="12" r="3"/>',
 'key':'<circle cx="20" cy="40" r="11"/><circle cx="20" cy="40" r="4"/><path d="M28 32 52 8M44 16l6 6M38 22l5 5"/>',
 'rings':'<circle cx="24" cy="38" r="14"/><circle cx="40" cy="38" r="14"/><path d="M19 14h10l-5 9zM24 14l-2-5h4z"/>',
 'cross':'<rect x="8" y="8" width="48" height="48" rx="8"/><path d="M32 20v24M20 32h24"/>',
 'cone':'<path d="M26 10h12l12 38H14z"/><path d="M22 24h20M18 36h28M8 54h48"/>',
 'seal':'<rect x="8" y="14" width="48" height="34" rx="3"/><path d="m8 16 24 18 24-18"/><circle cx="44" cy="46" r="9"/><path d="m40 54-2 6 6-3 6 3-2-6"/>',
}
def picon(k): return f'<svg class="pi-svg" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{PICON[k]}</svg>'
def practice_page(i,p):
    url=f'practice/{p["slug"]}.html'
    notes=''.join(f'<li style="--i:{j}"><span class="hand">{E(x)}</span></li>' for j,x in enumerate(p['notes']))
    lst=f'<ul class="pa-list">{"".join(f"<li>{E(x)}</li>" for x in p["list"])}</ul>' if p.get('list') else ''
    steps=''.join(f'<li class="fl rv"><span class="fl-n hand" aria-hidden="true">{j}</span><div><h3>{E(a)}</h3><p>{E(b)}</p></div></li>' for j,(a,b) in enumerate(p['steps'],1))
    sit=''.join(f'<li class="sit rv" style="--r:{(-1.2,.8,-.4,1.1,-.9,.5)[j%6]}deg"><span class="clip" aria-hidden="true"></span>{INK_CHECK}<p>{E(x)}</p></li>' for j,x in enumerate(p['situations']))
    qs=''.join(f'<details class="qa rv"{" open" if j==0 else ""}><summary><span class="q-n hand" aria-hidden="true">Q{j+1}</span><span class="q-t">{E(q)}</span><i aria-hidden="true"></i></summary><div class="qa-a"><p>{E(a)}</p></div></details>' for j,(q,a) in enumerate(p['faq']))
    sibs=''.join(f'<a class="sib rv" href="practice/{o["slug"]}.html"><span class="sib-i">{picon(o["icon"])}</span><span class="sib-k hand">No. {PRACTICE.index(o)+1:02d}</span><b>{E(o["tab"])}</b><span class="lnk">Open {I["arrow"]}</span></a>' for o in PRACTICE if o is not p)
    t=f'''<section class="phero pphero pp-{p["id"]}"><div class="glow" aria-hidden="true"></div><div class="wrap phero-g">
<div class="ph-pad pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="practice-areas.html">Practice Areas</a><span aria-hidden="true">/</span><span aria-current="page">{E(p["tab"])}</span></nav>
<p class="re hand">Re: {E(p["tab"])} <span class="pp-no">No. {i+1:02d}</span></p><h1 class="rise">{E(p["h1"])}</h1><p class="lede">{E(p["lead"])}</p><div class="ctas">{btn_call()}{btn_note('ghost','Start an intake note',p['id'])}</div></div></div>
<figure class="frame ph-frame pi-frame"><span class="clip" aria-hidden="true"></span><div class="fr-in desk-felt pi-felt"><span class="pi-big hand" aria-hidden="true">{i+1:02d}</span>{picon(p["icon"])}<p class="pi-t">{E(p["tab"])}</p><ul class="pi-notes">{notes}</ul></div></figure></div></section>
<section class="sec paper pp-file"><div class="wrap pp-g"><div class="pp-main"><div class="sh">{kick('The file')}<h2 class="rise">{E(p["tab"])} with Joe Anthony</h2></div><p class="pp-lead">{E(p["lead"])}</p><p>{E(p["more"])}</p>{lst}</div>
<aside class="pp-side pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><p class="re hand">Before you call</p><ul class="pp-chk"><li>Write down dates, names and any case number</li><li>Keep any paperwork you were given</li><li>Hold off on discussing it with others</li><li>Call {PHONE}, weekdays 8:30 to 5</li></ul></div></aside></div></section>
<section class="sec flow-sec"><div class="wrap">{sec_h('How it usually moves',f'The usual path of a {E(p["tab"].lower())} matter in Florida','General information about how these matters often proceed in Florida. Every case is different, and timelines vary by court and county.')}<ol class="flow">{steps}</ol></div></section>
<section class="sec paper sit-sec"><div class="wrap">{sec_h('Common situations','When people call about this')}<ul class="sits">{sit}</ul></div></section>
<section class="sec pfaq-sec"><div class="wrap faq-w">{sec_h('Questions','What people ask first')}<div class="faqs">{qs}</div><p class="muted small pp-disc">General information only, not legal advice, and laws change. Contacting the office does not create an attorney-client relationship. {DISCLAIMER}</p></div></section>
<section class="sec paper sib-sec"><div class="wrap">{sec_h('Other practice areas','Also on the desk')}<div class="sibs">{sibs}</div></div></section>
{cta_band(p["cta"][0],p["cta"][1])}'''
    svc={"@context":"https://schema.org","@type":"LegalService","@id":BASE+url+"#service","name":f'{p["tab"]} | {NAME}',"url":BASE+url,"description":p['meta'],"telephone":"+1-904-531-9092",
      "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},"parentOrganization":{"@id":BASE+"#firm"},
      "areaServed":[{"@type":"AdministrativeArea","name":f"{c}, Florida"} for c in COURTS if 'County' in c],"knowsAbout":p['tab'],
      "makesOffer":{"@type":"Offer","itemOffered":{"@type":"Service","name":p['tab'],"serviceType":p['tab'],"provider":{"@id":BASE+"#firm"}}}}
    cr={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":"Practice Areas","item":BASE+"practice-areas.html"},{"@type":"ListItem","position":3,"name":p['tab'],"item":BASE+url}]}
    return page(url,p['title'],p['meta'],url,t,[schema_firm(),svc,cr,schema_faq(p['faq'])])
def about():
    bio=''.join(f'<p>{E(b)}</p>' for b in BIO)
    rec=''.join(f'<li><span>{E(a)}</span></li>' for a in RECORD)
    soc=''.join(f'<a class="soc" href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{"Office news and updates" if n=="Facebook" else "Firm page" if n=="LinkedIn" else "Attorney profile" if n=="Avvo" else "Bar membership record"}</span>{I["arrow"]}</a>' for n,u in SOCIAL)
    t=phero('the attorney','Joseph D. Anthony III','An Orange Park attorney, admitted to The Florida Bar in 1992, who spent 13 years at the Public Defender’s Office before going into private practice.','joe','About Joe')+f'''
<section class="sec paper"><div class="wrap ab-g"><div class="ab-bio"><div class="sh">{kick('Background')}<h2 class="rise">From New Bern to Orange Park</h2></div><div class="bio">{bio}</div></div>
<div class="cert rv" id="joe"><p class="cert-k">The Florida Bar</p><h3>{E(ATTY_FULL)}</h3><dl>
<div><dt>Bar number</dt><dd>{BAR["num"]}</dd></div><div><dt>Admitted</dt><dd>{BAR["admitted"]}</dd></div><div><dt>Status</dt><dd>{BAR["status"]}</dd></div><div><dt>Law school</dt><dd>{BAR["school"]}</dd></div>
<div><dt>Bar sections</dt><dd>{", ".join(BAR["sections"])}</dd></div><div><dt>Federal court</dt><dd>{BAR["federal"]}</dd></div><div><dt>Discipline</dt><dd>{BAR["discipline"]}</dd></div><div><dt>Practice</dt><dd>{BAR["firm"]}</dd></div></dl>
<a class="btn sm ghost-dark" href="{BAR_URL}" target="_blank" rel="noopener">{I["scale"]}<span>Florida Bar profile</span></a></div></div></section>
<section class="sec rec-sec"><div class="wrap rec-g"><div>{sec_h('On the record','Career at a glance')}<ul class="rec">{rec}</ul></div>
<figure class="frame court-frame rv"><span class="clip" aria-hidden="true"></span><div class="fr-in">{img("court")}</div></figure></div></section>
<section class="sec paper"><div class="wrap rev-g"><div>{sec_h('From the client file','In a client’s words')}<p class="rating-line">{stars()}<b>5.0</b><span>on Google from 3 reviews</span></p></div>{card_review(*REVIEWS[0])}</div></section>
<section class="sec soc-sec"><div class="wrap">{sec_h('Find him elsewhere','Profiles')}<div class="socs">{soc}</div></div></section>
{cta_band('Questions for Joe?','Call the office and ask. Weekdays 8:30 AM to 5 PM.')}'''
    return page('about.html','About Joseph D. Anthony III | Orange Park, FL Attorney (Florida Bar 1992)','Joseph D. Anthony III: Florida Bar member since 1992, Wake Forest law graduate, 13 years at the Public Defender’s Office. Orange Park office at 1734 Kingsley Ave.','about.html',t,[schema_firm(),crumbs('About Joe','about.html'),{"@context":"https://schema.org",**person()}])
def faq():
    qs=''.join(f'<details class="qa rv"{" open" if i==0 else ""}><summary><span class="q-n hand" aria-hidden="true">Q{i+1}</span><span class="q-t">{E(q)}</span><i aria-hidden="true"></i></summary><div class="qa-a"><p>{E(a)}</p></div></details>' for i,(q,a) in enumerate(FAQ))
    t=phero('your questions','Questions people ask first','Hours, location, appointments and licensing, answered plainly.','postcard','FAQ',ctas=False)+f'''
<section class="sec paper"><div class="wrap faq-w"><div class="faqs">{qs}</div><p class="muted small">General information only, not legal advice. For anything about your own situation, call {PHONE}.</p></div></section>
{cta_band('Still have a question?','The quickest answer is a phone call to the office.')}'''
    return page('faq.html','FAQ | Joseph D. Anthony III, Attorney in Orange Park, FL','Office hours, location, appointments, practice areas and Florida Bar details for The Law Office of Joseph D. Anthony III in Orange Park, FL.','faq.html',t,[schema_firm(),crumbs('FAQ','faq.html'),schema_faq(FAQ)])
def contact():
    topics=''.join(f'<label class="tp"><input type="radio" name="topic" value="{E(p["tab"])}" data-id="{p["id"]}"><span>{E(p["tab"])}</span></label>' for p in PRACTICE)+'<label class="tp"><input type="radio" name="topic" value="Something else" data-id="other"><span>Something else</span></label>'
    t=phero('the office',f'Suite 3, 1734 Kingsley Ave','Call the office, or jot down an intake note first so you have it in front of you when you do.','room','Contact')+f'''
<section class="sec paper ct-sec"><div class="wrap ct-g">
<div class="ct-form" id="intake"><div class="sh">{kick('Intake note')}<h2 class="rise">Jot it down before you call</h2><p class="lede">This builds a short note on the pad below. Nothing is sent anywhere: copy it, or keep it on screen while you call.</p></div>
<form class="note-form" novalidate><div class="f2"><label>Your name<input name="fname" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label></div>
<fieldset><legend>What is it about?</legend><div class="tps">{topics}</div></fieldset>
<div class="f2"><label>Good time to reach you<select name="when"><option>Any time</option><option>Morning</option><option>Midday</option><option>Afternoon</option></select></label><label>Court date, if any<input name="court" type="date"></label></div>
<label>A few words about what happened <span class="muted">(keep it general)</span><textarea name="msg" rows="4" maxlength="600"></textarea></label>
<p class="warn">Please don’t include confidential details. Writing this note or calling the office does not create an attorney-client relationship.</p>
<button class="btn call" type="submit">{I["pen"]}<span>Write my note</span></button></form>
<div class="pad note-out" hidden><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><p class="re hand">Note for the call</p><div class="note-lines hand" aria-live="polite"></div>
<div class="ctas">{btn_call('sm')}<button class="btn ghost sm copy" type="button">{I["copy"]}<span>Copy note</span></button></div><p class="muted small">Design preview: this note stays in your browser.</p></div></div></div>
<aside class="ct-side"><div class="office-card"><p class="kick"><span>The office</span></p><h3>{E(NAME)}</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p>
<p class="big-ph"><a href="{TEL}">{PHONE}</a></p><p class="muted">Fax {FAX} · calls only, no texts<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>{status()}</p><ul class="amen"><li>Wheelchair-accessible entrance and parking</li><li>Wheelchair-accessible restroom</li><li>Appointments recommended</li></ul></div>
<div class="hours-card"><h3>Office hours</h3>{hours_chart()}<p class="muted small">{HOURS_TXT} · Sat–Sun closed</p></div></aside></div></section>
<section class="sec map-sec"><div class="wrap"><div class="map"><iframe title="Map to {E(NAME)}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
{cta_band('Rather just talk?','Skip the note and call. Weekdays 8:30 AM to 5 PM.')}'''
    return page('contact.html','Contact | Joseph D. Anthony III, 1734 Kingsley Ave, Orange Park, FL','Call (904) 531-9092 or visit 1734 Kingsley Ave, Suite 3, Orange Park, FL 32073. Office hours Monday to Friday, 8:30 AM to 5 PM.','contact.html',t,[schema_firm(),crumbs('Contact','contact.html')])
def e404():
    t=f'''<section class="phero e404"><div class="glow" aria-hidden="true"></div><div class="wrap"><div class="pad torn"><div class="pad-body"><p class="re hand">Re: page not found</p><h1>This page was torn off the pad.</h1><p class="lede">The link may be old, or the page moved. Everything else is still on the desk.</p><div class="ctas"><a class="btn call" href="{REPO}index.html">{I["arrow"]}<span>Back to the first page</span></a><a class="btn ghost" href="{TEL}">{I["phone"]}<span>Call {PHONE}</span></a></div></div></div></div></section>'''
    return page('404.html','Page not found | Joseph D. Anthony III','This page could not be found.','404.html',t,[],abs_=True)
