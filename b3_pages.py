# ---------- pages ----------
def home():
    agenda=''.join(f'<li style="--i:{i}"><a href="practice-areas.html#{p["id"]}" class="hand">{E(p["tab"])}</a></li>' for i,p in enumerate(PRACTICE))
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
<section class="sec consult-sec" id="consult"><div class="wrap">{sec_h('Consult notes','What brings you in?','Pick what happened. The pad shows how his own website describes that kind of matter, and you can call or start a note from there.')}{consult()}</div></section>
<section class="sec paper mnotes-sec"><div class="wrap mn-g"><div>{sec_h('Margin notes','Who you’d be talking to','Joseph D. Anthony III runs a one-attorney office on Kingsley Avenue. Everything below is from the Florida Bar’s public directory or his own website.')}
<a class="lnk" href="about.html">More about Joe {I["arrow"]}</a></div>{margin_notes()}</div></section>
<section class="sec nums-sec"><div class="wrap">{sec_h('Underlined twice','The numbers on file')}
<div class="nums">{inknum('1992','Admitted to The Florida Bar','Florida Bar directory',BAR_URL)}{inknum('13','Years at the Public Defender’s Office','From his website',OLDSITE+'about.html')}{inknum('6','Practice areas on his website','From his website',OLDSITE+'areas-of-service.html')}{inknum('2005','Professional association filed in Florida','Florida corporate record')}</div></div></section>
<section class="sec rev-sec"><div class="wrap rev-g"><div>{sec_h('From the client file','In a client’s words')}<p class="rating-line">{stars()}<b>5.0</b><span>on Google from 3 reviews</span></p><p class="muted small">All three reviews are several years old. <a href="{GMAPS}" target="_blank" rel="noopener">Read them on Google</a>.</p></div>
{card_review(*REVIEWS[0])}</div></section>
<section class="sec paper visit-sec"><div class="wrap vs-g"><div>{sec_h('Your first visit','On one page','No forms to mail and nothing to download. It starts with a phone call.')}</div><div class="pad visit-pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body">{visit_steps()}</div></div></div></section>
<section class="sec teasers-sec"><div class="wrap">{sec_h('Next on the agenda','Read the rest of the file')}
<div class="teasers"><a class="tz rv" href="practice-areas.html"><span class="tz-img tz-pad" aria-hidden="true"><span class="hand">Criminal · DUI · Family</span><span class="hand">Injury · Traffic · Wills</span></span><span class="tz-k hand">Re: practice areas</span><h3>Six kinds of cases</h3><p>Criminal, DUI, family, injury, traffic and wills, each in his own words.</p><span class="lnk">Open {I["arrow"]}</span></a>
<a class="tz rv" href="about.html"><span class="tz-img tz-plate" aria-hidden="true"><img src="brand/logo-plaque.webp" alt="" width="1200" height="306" loading="lazy"></span><span class="tz-k hand">Re: the attorney</span><h3>About Joe Anthony</h3><p>Florida Bar record, education, and his years at the Public Defender’s Office.</p><span class="lnk">Open {I["arrow"]}</span></a>
<a class="tz tz-photo rv" href="contact.html"><span class="tz-img">{img('room')}</span><span class="tz-k hand">Re: the office</span><h3>Suite 3, Kingsley Ave</h3><p>Hours, map, and an intake note you can bring to the call.</p><span class="lnk">Open {I["arrow"]}</span></a></div></div></section>
{cta_band('The lamp’s on weekdays, 8:30 to 5.','One call to the office is the first step.')}'''
    return page('index.html',f'Joseph D. Anthony III, Attorney in Orange Park, FL | Criminal, DUI, Family Law','Orange Park, FL attorney Joseph D. Anthony III (Florida Bar since 1992): criminal defense, DUI, family law, personal injury, traffic tickets, wills. 1734 Kingsley Ave, Suite 3. Call (904) 531-9092.','',t,[schema_firm()]+schema_reviews(),intro=True)
def practice():
    finder=''.join(f'<a class="fchip" href="#{p["id"]}"><span class="hand">{E(p["chip"])}</span></a>' for p in PRACTICE)
    secs=''
    for i,p in enumerate(PRACTICE):
        lst=f'<ul class="pa-list">{"".join(f"<li>{E(x)}</li>" for x in p["list"])}</ul>' if p.get('list') else ''
        notes=''.join(f'<li><span class="hand">{E(x)}</span></li>' for x in p['notes'])
        secs+=f'''<section class="pa rv" id="{p["id"]}"><div class="pa-num hand" aria-hidden="true">{i+1:02d}</div><div class="pad pa-pad"><div class="pad-bind" aria-hidden="true"></div><div class="pad-body">
<p class="re hand">Re: {E(p["tab"])}</p><h2>{E(p["tab"])}</h2><blockquote class="pa-q"><p>“{E(p["lead"])}”</p></blockquote><p>{E(p["more"])}</p>{lst}{chip("Quoted from attorneyjoeanthony.com",OLDSITE+p["src"])}
<div class="ctas">{btn_call('sm',f'Call about {p["tab"].lower()}')}{btn_note('ghost sm','Start a note',p['id'])}</div></div></div>
<aside class="pa-margin"><p class="pa-mk">Margin notes</p><ul class="pa-notes">{notes}</ul></aside></section>'''
    courts=''.join(f'<li>{E(c)}</li>' for c in COURTS)
    t=phero('practice areas','Six kinds of cases, one attorney',f'Each section quotes how his own website describes the work. The courts below are the ones his criminal defense page names.', 'court','Practice Areas')+f'''
<section class="sec finder-sec"><div class="wrap"><p class="kick"><span>Start with what happened</span></p><nav class="finder" aria-label="Jump to a practice area">{finder}</nav></div></section>
<section class="sec pa-sec"><div class="wrap">{secs}</div></section>
<section class="sec paper courts-sec"><div class="wrap">{sec_h('Where he works','Courts named on his website','His criminal defense page lists these courts and counties. The office itself is in Orange Park.')}<ul class="courts">{courts}</ul>{chip("From his website",OLDSITE+"criminal.html")}</div></section>
{cta_band('Charged, stopped or served?','His website puts it plainly: “Call Attorney Joe Anthony before you do anything.”','COUNSEL')}'''
    sch=[schema_firm(),crumbs('Practice Areas','practice-areas.html')]+[{"@context":"https://schema.org","@type":"Service","name":p['tab'],"serviceType":p['tab'],"provider":{"@id":BASE+"#firm"},"areaServed":"Northeast Florida","description":p['lead']} for p in PRACTICE]
    return page('practice-areas.html','Practice Areas | Criminal, DUI, Family, Injury, Traffic, Wills | Joseph D. Anthony III','Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates with Orange Park attorney Joseph D. Anthony III. Call (904) 531-9092.','practice-areas.html',t,sch)
def about():
    bio=''.join(f'<p>{E(b)}</p>' for b in BIO)
    rec=''.join(f'<li><span>{E(a)}</span>{chip(s,OLDSITE+"about.html")}</li>' for a,s in RECORD)
    soc=''.join(f'<a class="soc" href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{"Facebook page linked from his website" if n=="Facebook" else "Company page with his phone and website" if n=="LinkedIn" else "Attorney profile matched to his Bar record" if n=="Avvo" else "Official public directory entry"}</span>{I["arrow"]}</a>' for n,u in SOCIAL)
    t=phero('the attorney','Joseph D. Anthony III','An Orange Park attorney, admitted to The Florida Bar in 1992, who spent 13 years at the Public Defender’s Office before going into private practice.','joe','About Joe')+f'''
<section class="sec paper"><div class="wrap ab-g"><div class="ab-bio"><div class="sh">{kick('In his own words')}<h2 class="rise">Background</h2></div><div class="bio">{bio}</div>{chip("From his website (c. 2014)",OLDSITE+"about.html")}</div>
<div class="cert rv" id="joe"><p class="cert-k">The Florida Bar · public directory</p><h3>{E(ATTY_FULL)}</h3><dl>
<div><dt>Bar number</dt><dd>{BAR["num"]}</dd></div><div><dt>Admitted</dt><dd>{BAR["admitted"]}</dd></div><div><dt>Status</dt><dd>{BAR["status"]}</dd></div><div><dt>Law school</dt><dd>{BAR["school"]}</dd></div>
<div><dt>Bar sections</dt><dd>{", ".join(BAR["sections"])}</dd></div><div><dt>Federal court</dt><dd>{BAR["federal"]}</dd></div><div><dt>Discipline</dt><dd>{BAR["discipline"]}</dd></div><div><dt>Practice</dt><dd>{BAR["firm"]}</dd></div></dl>
<a class="btn sm ghost-dark" href="{BAR_URL}" target="_blank" rel="noopener">{I["scale"]}<span>Verify on floridabar.org</span></a><span class="seal" aria-hidden="true">Verified<br>Nov 2026</span></div></div></section>
<section class="sec rec-sec"><div class="wrap rec-g"><div>{sec_h('On the record','As listed on his website','His website lists these memberships and figures. They come from an older version of the site, so some may have changed.')}<ul class="rec">{rec}</ul></div>
<figure class="frame court-frame rv"><span class="clip" aria-hidden="true"></span><div class="fr-in">{img("court")}</div><figcaption>{credit("court")}</figcaption></figure></div></section>
<section class="sec paper"><div class="wrap rev-g"><div>{sec_h('From the client file','In a client’s words')}<p class="rating-line">{stars()}<b>5.0</b><span>on Google from 3 reviews</span></p></div>{card_review(*REVIEWS[0])}</div></section>
<section class="sec soc-sec"><div class="wrap">{sec_h('Find him elsewhere','Profiles that are confirmed his')}<div class="socs">{soc}</div></div></section>
{cta_band('Questions for Joe?','Call the office and ask. Weekdays 8:30 AM to 5 PM.')}'''
    return page('about.html','About Joseph D. Anthony III | Orange Park, FL Attorney (Florida Bar 1992)','Joseph D. Anthony III: Florida Bar member since 1992, Wake Forest law graduate, 13 years at the Public Defender’s Office. Orange Park office at 1734 Kingsley Ave.','about.html',t,[schema_firm(),crumbs('About Joe','about.html'),{"@context":"https://schema.org",**person()}])
def faq():
    qs=''.join(f'<details class="qa rv"{" open" if i==0 else ""}><summary><span class="q-n hand" aria-hidden="true">Q{i+1}</span><span class="q-t">{E(q)}</span><i aria-hidden="true"></i></summary><div class="qa-a"><p>{E(a)}</p></div></details>' for i,(q,a) in enumerate(FAQ))
    t=phero('your questions','Questions people ask first','Straight answers from the firm’s Google listing, the Florida Bar directory and his website.','postcard','FAQ',ctas=False)+f'''
<section class="sec paper"><div class="wrap faq-w"><div class="faqs">{qs}</div><p class="muted small">General information only, not legal advice. For anything about your own situation, call {PHONE}.</p></div></section>
{cta_band('Still have a question?','The quickest answer is a phone call to the office.')}'''
    return page('faq.html','FAQ | Joseph D. Anthony III, Attorney in Orange Park, FL','Office hours, location, appointments, practice areas and Florida Bar details for The Law Office of Joseph D. Anthony III in Orange Park, FL.','faq.html',t,[schema_firm(),crumbs('FAQ','faq.html'),schema_faq(FAQ)])
def contact():
    topics=''.join(f'<label class="tp"><input type="radio" name="topic" value="{E(p["tab"])}" data-id="{p["id"]}"><span>{E(p["tab"])}</span></label>' for p in PRACTICE)+'<label class="tp"><input type="radio" name="topic" value="Something else" data-id="other"><span>Something else</span></label>'
    t=phero('the office',f'Suite 3, 1734 Kingsley Ave','Call the office, or jot down an intake note first so you have it in front of you when you do.','room','Contact')+f'''
<section class="sec paper ct-sec"><div class="wrap ct-g">
<div class="ct-form" id="intake"><div class="sh">{kick('Intake note')}<h2 class="rise">Jot it down before you call</h2><p class="lede">This builds a short note on the pad below. Nothing is sent anywhere: copy it, or keep it on screen while you call.</p></div>
<form class="note-form" novalidate><div class="f2"><label>Your name<input name="fname" autocomplete="name" required></label><label>Best phone<input name="phone" type="tel" autocomplete="tel"></label></div>
<fieldset><legend>What is it about?</legend><div class="tps">{topics}</div></fieldset>
<div class="f2"><label>Best time to reach you<select name="when"><option>Any time</option><option>Morning</option><option>Midday</option><option>Afternoon</option></select></label><label>Court date, if any<input name="court" type="date"></label></div>
<label>A few words about what happened <span class="muted">(keep it general)</span><textarea name="msg" rows="4" maxlength="600"></textarea></label>
<p class="warn">Please don’t include confidential details. Writing this note or calling the office does not create an attorney-client relationship.</p>
<button class="btn call" type="submit">{I["pen"]}<span>Write my note</span></button></form>
<div class="pad note-out" hidden><div class="pad-bind" aria-hidden="true"></div><div class="pad-body"><p class="re hand">Note for the call</p><div class="note-lines hand" aria-live="polite"></div>
<div class="ctas">{btn_call('sm')}<button class="btn ghost sm copy" type="button">{I["copy"]}<span>Copy note</span></button></div><p class="muted small">Design preview: this note stays in your browser.</p></div></div></div>
<aside class="ct-side"><div class="office-card"><p class="kick"><span>The office</span></p><h3>{E(NAME)}</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p>
<p class="big-ph"><a href="{TEL}">{PHONE}</a></p><p class="muted">Fax {FAX} · calls only, no texts (Florida Bar listing)<br>Email (Florida Bar listing): <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>{status()}</p><ul class="amen"><li>Wheelchair-accessible entrance and parking</li><li>Wheelchair-accessible restroom</li><li>Appointments recommended</li></ul>{chip("Google listing",GMAPS)}</div>
<div class="hours-card"><h3>Office hours</h3>{hours_chart()}<p class="muted small">{HOURS_TXT} · Sat–Sun closed · Hours as listed on Google</p></div></aside></div></section>
<section class="sec map-sec"><div class="wrap"><div class="map"><iframe title="Map to {E(NAME)}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p class="muted small">Older listings online still show former Green Cove Springs and St. Augustine addresses. Google and the state corporate record list 1734 Kingsley Ave, Suite 3.</p></div></section>
{cta_band('Rather just talk?','Skip the note and call. Weekdays 8:30 AM to 5 PM.')}'''
    return page('contact.html','Contact | Joseph D. Anthony III, 1734 Kingsley Ave, Orange Park, FL','Call (904) 531-9092 or visit 1734 Kingsley Ave, Suite 3, Orange Park, FL 32073. Office hours Monday to Friday, 8:30 AM to 5 PM.','contact.html',t,[schema_firm(),crumbs('Contact','contact.html')])
def e404():
    t=f'''<section class="phero e404"><div class="glow" aria-hidden="true"></div><div class="wrap"><div class="pad torn"><div class="pad-body"><p class="re hand">Re: page not found</p><h1>This page was torn off the pad.</h1><p class="lede">The link may be old, or the page moved. Everything else is still on the desk.</p><div class="ctas"><a class="btn call" href="{REPO}index.html">{I["arrow"]}<span>Back to the first page</span></a><a class="btn ghost" href="{TEL}">{I["phone"]}<span>Call {PHONE}</span></a></div></div></div></div></section>'''
    return page('404.html','Page not found | Joseph D. Anthony III','This page could not be found.','404.html',t,[],abs_=True)
