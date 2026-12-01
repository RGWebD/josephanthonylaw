import asyncio, sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]; TAG=sys.argv[2] if len(sys.argv)>2 else 'q1'
OUT='/workspace/lead9/qa/shots'
SLUGS=['criminal-defense','dui-defense','family-law','personal-injury','traffic-tickets','wills-estates']
PAGES=['index.html','practice-areas.html']+[f'practice/{s}.html' for s in SLUGS]+['about.html','faq.html','contact.html','nope-404-test.html']
JS=r'''() => {
 const o=document.documentElement.scrollWidth-window.innerWidth;
 const imgs=[...document.images].filter(i=>!i.closest('[hidden]'));
 const broken=imgs.filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.src);
 const srcs=[...document.images].map(i=>i.getAttribute('src')).filter(s=>s&&/img\//.test(s));
 const dup=srcs.filter((s,i)=>srcs.indexOf(s)!==i);
 const hidden=[...document.querySelectorAll('.rv,.rise,.h1v .ln')].filter(e=>parseFloat(getComputedStyle(e).opacity)<0.99).length;
 const nums=[...document.querySelectorAll('.inknum')].map(n=>[n.querySelector('.in-ink').textContent,n.querySelector('.sr').textContent,getComputedStyle(n.querySelector('.in-ink')).clipPath]);
 const numBad=nums.filter(n=>n[0]!==n[1]||/100%/.test(n[2])).length;
 const chk=[...document.querySelectorAll('.ink-chk path')].filter(p=>parseFloat(getComputedStyle(p).strokeDashoffset)>0.01).length;
 let ld=[];for(const s of document.querySelectorAll('script[type="application/ld+json"]')){try{const j=JSON.parse(s.textContent);ld.push([].concat(j['@type']).join('+'))}catch(e){ld.push('INVALID')}}
 const txt=document.body.innerText; const ph=/\{[A-Z_]+\}/.test(txt);
 const bar=(txt.match(/\b(best|expert|experts|expertise|specialist|specializ\w*|guarantee[ds]?|board certified|results|aggressive|top notch)\b/gi)||[]);
 let ldTxt='';for(const s of document.querySelectorAll('script[type="application/ld+json"]')){ldTxt+=s.textContent}
 const ldBar=(ldTxt.match(/\b(best|expert|specialist|guarantee[ds]?|results)\b/gi)||[]);
 const old=/820 N\.? Orange|817 N\.? Palmetto|King Street/i.test(txt.replace(/Older listings online still show former Green Cove Springs and St\. Augustine addresses\./,''));
 const stBad=[...document.querySelectorAll('.status b')].some(b=>/Checking/.test(b.textContent));
 const offBtns=[...document.querySelectorAll('.btn')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1}).length;
 const ring=[...document.querySelectorAll('[class*=cursor]')].length;
 const disc=txt.includes('The hiring of a lawyer is an important decision');
 const pill=!!document.querySelector('.demo');
 const hedge=(txt.match(/\b(from his website|his website|his site|his own website|per his|as published|according to|as listed|Florida Bar listing|Google listing|quoted from)\b/gi)||[]);
 const oldLinks=[...document.querySelectorAll('a[href]')].filter(a=>/attorneyjoeanthony\.com|web\.archive\.org/i.test(a.getAttribute('href'))&&!/^mailto:/.test(a.getAttribute('href'))).length+[...document.querySelectorAll('.src')].length;
 const deadRel=[...document.querySelectorAll('a[href]')].filter(a=>{const h=a.getAttribute('href');return /^(practice\/|\.\.\/)/.test(h)===false&&location.pathname.includes('/practice/')&&!/^(https?:|#|tel:|mailto:|\/)/.test(h)}).length;
 const cnLinks=[...document.querySelectorAll('.cn-act a.lnk')].map(a=>a.getAttribute('href'));
 return {hedge,oldLinks,deadRel,cnLinks,overflow:o,broken,dup,hidden,numBad,nums,chk,ld,ph,bar,ldBar,old,stBad,offBtns,ring,disc,pill,h:document.documentElement.scrollHeight};
}'''
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    report=[]
    for w,h in [(1440,900),(390,844)]:
      for rm in ['no-preference','reduce']:
        ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
        await ctx.add_init_script("try{sessionStorage.setItem('ja_lamp','1')}catch(e){}")
        for pg in PAGES:
          page=await ctx.new_page(); errs=[]
          page.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'google' not in m.text.lower() and 'maps' not in m.text.lower() and not (pg.startswith('nope') and '404' in m.text) else None)
          page.on('pageerror',lambda e: errs.append(str(e)))
          await page.goto(BASE+pg,wait_until='domcontentloaded',timeout=60000); await page.wait_for_timeout(1500)
          y=0
          while y < await page.evaluate('document.body.scrollHeight'):
            await page.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})'); await page.wait_for_timeout(110); y+=500
          await page.wait_for_timeout(2600)
          r=await page.evaluate(JS)
          if pg.startswith('nope'): r['is404']=await page.evaluate('!!document.querySelector(".e404") && [...document.images].every(i=>i.naturalWidth>0)')
          if pg=='index.html' and rm=='no-preference':
            await page.evaluate('document.querySelector(".consult").scrollIntoView({block:"center",behavior:"instant"})'); await page.wait_for_timeout(400)
            await page.click('#cn-t-family'); await page.wait_for_timeout(1800)
            r['consult']=await page.evaluate('!document.getElementById("cn-p-family").hidden && document.getElementById("cn-p-criminal").hidden && [...document.querySelectorAll("#cn-p-family .cn-notes li")].every(l=>!/100%/.test(getComputedStyle(l).clipPath))')
            if w==1440: await page.screenshot(path=f'{OUT}/{TAG}_consult_1440.png')
            await page.focus('#cn-t-family'); await page.keyboard.press('ArrowDown'); await page.wait_for_timeout(300)
            r['cnkey']=await page.evaluate('document.activeElement.id')
            await page.click('.chain'); await page.wait_for_timeout(400)
            r['egg']=await page.evaluate('document.body.classList.contains("lamp-on") && !!document.querySelector(".lamp-badge")')
            if w==390:
              await page.evaluate('window.scrollTo({top:0,behavior:"instant"})'); await page.wait_for_timeout(300)
              await page.click('.burger'); await page.wait_for_timeout(500)
              r['menu']=await page.evaluate('getComputedStyle(document.querySelector(".mmenu")).visibility')
              await page.screenshot(path=f'{OUT}/{TAG}_menu_390.png')
              await page.click('.burger'); await page.wait_for_timeout(400)
          if pg=='contact.html' and rm=='no-preference':
            await page.goto(BASE+'contact.html?topic=family#intake',wait_until='domcontentloaded'); await page.wait_for_timeout(800)
            r['pre']=await page.evaluate('document.querySelector("input[data-id=family]").checked')
            await page.fill('input[name=fname]','Test Person')
            await page.click('.note-form button[type=submit]'); await page.wait_for_timeout(700)
            r['form']=await page.evaluate('(()=>{const t=document.querySelector(".note-out");return !t.hidden && t.textContent.includes("Family law") && t.textContent.includes("Test Person")})()')
          r.update(page=pg,w=w,rm=rm,errs=errs); report.append(r)
          await page.close()
        await ctx.close()
    await b.close()
    bad=0
    for r in report:
      iss=[]
      if r['hedge']: iss.append(f"hedge {r['hedge']}")
      if r['oldLinks']: iss.append(f"old-site links {r['oldLinks']}")
      if r['deadRel']: iss.append(f"bad rel links {r['deadRel']}")
      if r['page']=='index.html' and (len(r['cnLinks'])!=6 or not all(h.startswith('practice/') for h in r['cnLinks'])): iss.append(f"consult links {r['cnLinks']}")
      if r['overflow']>0: iss.append(f"overflow {r['overflow']}")
      if r['broken']: iss.append(f"broken {r['broken']}")
      if r['dup']: iss.append(f"dup {r['dup']}")
      if r['hidden']: iss.append(f"hidden {r['hidden']}")
      if r['numBad']: iss.append(f"nums {r['nums']}")
      if r['chk']: iss.append(f"checks {r['chk']}")
      if 'INVALID' in r['ld']: iss.append('ld invalid')
      if r['ph']: iss.append('placeholder')
      if r['bar']: iss.append(f"bar words {r['bar']}")
      if r['ldBar']: iss.append(f"ld bar words {r['ldBar']}")
      if r['old']: iss.append('old address')
      if r['stBad']: iss.append('status unset')
      if r['offBtns']: iss.append(f"btn off {r['offBtns']}")
      if r['ring']: iss.append('cursor element')
      if not r['disc']: iss.append('no disclaimer')
      if not r['pill'] and not r['page'].startswith('nope'): iss.append('no pill')
      if r['errs']: iss.append(f"errs {r['errs'][:3]}")
      for k in ('consult','egg','form','pre'):
        if k in r and not r[k]: iss.append(k)
      if 'cnkey' in r and r['cnkey']!='cn-t-injury': iss.append(f"cnkey {r['cnkey']}")
      if 'menu' in r and r['menu']!='visible': iss.append('menu')
      if 'is404' in r and not r['is404']: iss.append('404 page broken')
      bad+=bool(iss)
      print(f"{r['page']:32} {r['w']} {r['rm']:13} h={r['h']:6} ld={r['ld']} {'OK' if not iss else iss}")
    print('ISSUES' if bad else 'ALL CLEAN')
asyncio.run(run())
