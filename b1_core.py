#!/usr/bin/env python3
"""Joseph D. Anthony III — RGWebD design preview generator. Writes the static site to ./docs"""
import json, os, shutil, html, re
from PIL import Image
from data import *
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/josephanthonylaw/')
REPO='/josephanthonylaw/'
E=lambda s: html.escape(str(s),quote=True)
DESC_SITE=f'{NAME} is an Orange Park, Florida law office at {ADDR}. Attorney Joseph D. Anthony III, admitted to The Florida Bar in 1992, handles criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates. Call {PHONE}.'
SZ={}
def isz(n):
    if n not in SZ: SZ[n]=Image.open(f'{ROOT}/img/{n}.webp').size
    return SZ[n]
def img(k,cls='',lazy=True,alt=None,extra=''):
    n,a,_=PH[k]; w,h=isz(n)
    la=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c=f' class="{cls}"' if cls else ''
    return f'<img src="img/{n}.webp" alt="{E(alt if alt is not None else a)}" width="{w}" height="{h}"{la}{c}{extra}>'
def credit(k):
    c=PH[k][2]
    return f'<a href="{COMMONS[k]}" target="_blank" rel="noopener">{E(c)}</a>' if k in COMMONS else E(c)
SV='viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
I={'phone':f'<svg {SV}><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin':f'<svg {SV}><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow':f'<svg {SV}><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'pen':f'<svg {SV}><path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="M2 2l7.6 7.6"/><circle cx="11" cy="11" r="2"/></svg>',
 'clock':f'<svg {SV}><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'mail':f'<svg {SV}><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 'star':'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18.3 5.5 22l1.7-7.4-5.7-5 7.5-.7z"/></svg>',
 'scale':f'<svg {SV}><path d="M12 3v18M7 21h10M5 7h14M5 7l-3 6a3 3 0 0 0 6 0L5 7zm14 0-3 6a3 3 0 0 0 6 0l-3-6z"/></svg>',
 'copy':f'<svg {SV}><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
}
# hand-drawn style ink svgs
INK_UL='<svg class="ink-ul" viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M3 13 C 60 6, 120 15, 180 9 S 270 7, 297 11"/></svg>'
INK_CIRC='<svg class="ink-circ" viewBox="0 0 200 110" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M108 8 C 40 4, 6 30, 10 58 C 14 92, 70 104, 120 100 C 172 96, 196 70, 190 44 C 184 18, 140 6, 92 12"/></svg>'
INK_CHECK='<svg class="ink-chk" viewBox="0 0 30 30" aria-hidden="true"><path pathLength="1" d="M4 16 L12 24 L27 5"/></svg>'
NAV=[('index.html','Home'),('practice-areas.html','Practice Areas'),('about.html','About Joe'),('faq.html','FAQ'),('contact.html','Contact')]
def stars(r=RATING):
    return f'<span class="pstars" role="img" aria-label="Rated {r} out of 5 on Google"><span class="ps-b">{I["star"]*5}</span><span class="ps-t" style="width:{r/5*100:.0f}%">{I["star"]*5}</span></span>'
def status(cls=''): return f'<span class="status {cls}" role="status"><i aria-hidden="true"></i><b>Checking office hours…</b></span>'
def btn_call(cls='',label=None): return f'<a class="btn call {cls}" href="{TEL}">{I["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_note(cls='ghost',label='Start an intake note',topic=None):
    q=f'?topic={topic}' if topic else ''
    return f'<a class="btn {cls}" href="contact.html{q}#intake">{I["pen"]}<span>{label}</span></a>'
def chip(t,href=None): return f'<a class="src" href="{href}" target="_blank" rel="noopener">{E(t)}</a>' if href else f'<span class="src">{E(t)}</span>'
def kick(t): return f'<p class="kick"><span>{t}</span></p>'
def sec_h(k,t,sub='',cls=''):
    return f'<header class="sh {cls}">{kick(k)}<h2 class="rise">{t}</h2>{f"<p class=lede>{sub}</p>" if sub else ""}</header>'
# ---------- schema ----------
def hours_spec(): return [{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:30","closes":"17:00"}]
def person():
    return {"@type":"Person","@id":BASE+"about.html#joe","name":ATTY,"alternateName":[ATTY_FULL,SHORT],"jobTitle":"Attorney","worksFor":{"@id":BASE+"#firm"},
            "image":BASE+f"img/{PH['joe'][0]}.webp","alumniOf":[{"@type":"CollegeOrUniversity","name":BAR['school']},{"@type":"CollegeOrUniversity","name":"Winthrop University"}],
            "knowsAbout":[p['tab'] for p in PRACTICE],"sameAs":[BAR_URL,SOCIAL[2][1]],
            "hasCredential":{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":"Member, The Florida Bar (admitted May 8, 1992), Bar #935440","dateCreated":BAR['admitted_iso'],"recognizedBy":{"@type":"Organization","name":"The Florida Bar","url":"https://www.floridabar.org"}}}
def schema_firm():
    return {"@context":"https://schema.org","@type":["LegalService","Attorney"],"@id":BASE+"#firm","name":NAME,"legalName":LEGAL,"url":BASE,"telephone":"+1-904-531-9092",
      "faxNumber":"+1-904-531-9369","email":EMAIL,"foundingDate":"2005-12-21","description":DESC_SITE,
      "image":[BASE+f"img/{PH['joe'][0]}.webp",BASE+f"img/{PH['room'][0]}.webp"],"logo":BASE+"brand/logo-plaque.png",
      "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,"openingHoursSpecification":hours_spec(),
      "areaServed":[{"@type":"City","name":"Orange Park, Florida"},{"@type":"City","name":"Green Cove Springs, Florida"},{"@type":"City","name":"Jacksonville, Florida"}]+[{"@type":"AdministrativeArea","name":f"{c}, Florida"} for c in COURTS if 'County' in c],
      "knowsAbout":[p['tab'] for p in PRACTICE],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":5},
      "employee":person(),"founder":{"@id":BASE+"about.html#joe"},"sameAs":SAMEAS,
      "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Wheelchair accessible entrance","Wheelchair accessible parking","Wheelchair accessible restroom","Appointments recommended"]]}
def schema_reviews():
    return [{"@context":"https://schema.org","@type":"Review","itemReviewed":{"@id":BASE+"#firm"},"author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":s,"bestRating":5},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,_,s,t in REVIEWS]
def schema_faq(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def crumbs(name,url):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+url}]}
