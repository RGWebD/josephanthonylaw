(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const hero=$('.hero');
/* intro: banker's lamp */
const boot=$('.boot');
function go(){ if(hero) hero.classList.add('go'); }
if(boot){
  let seen=false; try{seen=!!sessionStorage.getItem('ja_lamp')}catch(e){}
  if(RM||seen){boot.remove();go();}
  else{
    try{sessionStorage.setItem('ja_lamp','1')}catch(e){}
    boot.hidden=false;
    let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('out');go();setTimeout(()=>boot.remove(),520);removeEventListener('keydown',end)};
    boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2200);
  }
}else{requestAnimationFrame(()=>go());}
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv,.rise').forEach(el=>io.observe(el));
/* visit steps stay lit */
const vio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');vio.unobserve(e.target)}}),{rootMargin:'0px 0px -25% 0px'});
$$('.vs').forEach((el,i)=>{el.querySelector('.ink-chk path').style.transitionDelay=(i*.15)+'s';vio.observe(el)});
/* scroll meter + mobile bar */
const mbar=$('.mbar');
const onS=()=>{const h=document.documentElement;const p=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);h.style.setProperty('--sp',p.toFixed(4));if(mbar)mbar.classList.toggle('show',h.scrollTop>420)};
addEventListener('scroll',onS,{passive:true});onS();
/* menu */
const bg=$('.burger'),mm=$('#mmenu');
if(bg){const set=o=>{bg.setAttribute('aria-expanded',o);mm.classList.toggle('open',o);mm.setAttribute('aria-hidden',!o);document.body.style.overflow=o?'hidden':''};
 bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});$$('a',mm).forEach(a=>a.addEventListener('click',()=>set(false)));}
/* demo pill */
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
/* office status (America/New_York, Mon–Fri 8:30–17:00) */
function nyNow(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());
 const g=t=>f.find(p=>p.type===t).value;const days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];return {d:days.indexOf(g('weekday')),m:(+g('hour')%24)*60+(+g('minute'))}}
function status(){const n=nyNow();const open=n.d<5&&n.m>=510&&n.m<1020;let txt;
 if(open){txt='Lamp’s on · office open until 5 PM';}
 else{let nd;if(n.d<5&&n.m<510)nd='today';else if(n.d<4)nd='tomorrow';else nd='Monday';txt='Lamp’s off · opens '+nd+' at 8:30 AM';}
 $$('.status').forEach(s=>{s.classList.toggle('on',open);s.classList.toggle('off',!open);s.querySelector('b').textContent=txt});
 const hc=$('.hchart');if(hc){$$('.hc-d',hc).forEach(d=>d.classList.toggle('today',+d.dataset.day===n.d));const now=$('.hc-now',hc);const t=(n.m-480)/600;
  if(t>=0&&t<=1){now.hidden=false;now.style.setProperty('--nt',t.toFixed(3));const col=$$('.hc-d',hc)[n.d];now.style.left=col.offsetLeft+'px';now.style.width=col.offsetWidth+'px';now.style.right='auto'}else now.hidden=true}
}
status();setInterval(status,60000);addEventListener('resize',status);
/* consult notes */
$$('.consult').forEach(c=>{
 const tabs=$$('[role=tab]',c),sheet=$('.cn-sheet',c);
 const sel=(t,focus)=>{if(t.getAttribute('aria-selected')==='true')return;
  tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(on){p.hidden=false;if(!RM){p.classList.remove('write');void p.offsetWidth;p.classList.add('write')}}else p.hidden=true});
  if(!RM&&sheet){sheet.classList.remove('flip');void sheet.offsetWidth;sheet.classList.add('flip')}
  if(focus)t.focus();if(innerWidth<=640)t.scrollIntoView({block:'nearest',inline:'nearest'});};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowDown'||e.key==='ArrowRight')j=(i+1)%tabs.length;if(e.key==='ArrowUp'||e.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();sel(tabs[j],true)}})});
 /* write the first sheet when it scrolls into view */
 const first=$('.cn-p:not([hidden])',c);if(first&&!RM){const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){first.classList.add('write');o.disconnect()}},{threshold:.35});o.observe(c)}
});
/* dust motes in the lamplight */
const cv=$('canvas.motes');
if(cv){const ctx=cv.getContext('2d');let W,H,P=[],run=false,raf;const D=Math.min(2,devicePixelRatio||1);
 const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*D;cv.height=H*D;ctx.setTransform(D,0,0,D,0,0);const n=Math.min(70,Math.round(W*H/22000));P=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.6+.4,vx:(Math.random()-.5)*.12,vy:(Math.random()-.5)*.1-.03,a:Math.random()*.5+.15,t:Math.random()*6}))};
 const lx=()=>W*(innerWidth>1000?.7:.75),ly=()=>H*.12;
 const draw=()=>{ctx.clearRect(0,0,W,H);for(const p of P){p.x+=p.vx;p.y+=p.vy;p.t+=.01;if(p.x<0)p.x=W;if(p.x>W)p.x=0;if(p.y<0)p.y=H;if(p.y>H)p.y=0;
   const dx=(p.x-lx())/(W*.45),dy=(p.y-ly())/(H*.75);const lit=Math.max(0,1-Math.sqrt(dx*dx+dy*dy));if(lit<=0)continue;
   ctx.globalAlpha=p.a*lit*(.7+.3*Math.sin(p.t*3));ctx.fillStyle='#ffe2a6';ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,6.283);ctx.fill()}ctx.globalAlpha=1};
 const loop=()=>{draw();if(run)raf=requestAnimationFrame(loop)};
 size();addEventListener('resize',size);
 if(RM){draw()}else{new IntersectionObserver(es=>{run=es[0].isIntersecting;cancelAnimationFrame(raf);if(run)loop()}).observe(cv)}}
/* intake note (sends nothing) */
const form=$('.note-form');
if(form){const out=$('.note-out'),lines=$('.note-lines');
 const q=new URLSearchParams(location.search).get('topic');if(q){const r=$(`input[data-id="${CSS.escape(q)}"]`,form);if(r)r.checked=true}
 const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 let text='';
 form.addEventListener('submit',e=>{e.preventDefault();const f=new FormData(form);const nm=(f.get('fname')||'').trim();
  if(!nm){form.fname.focus();form.fname.setAttribute('aria-invalid','true');return}
  const rows=[['From',nm],['Phone',f.get('phone')],['About',f.get('topic')||'Not sure yet'],['Good time',f.get('when')],['Court date',f.get('court')],['Notes',f.get('msg')]].filter(r=>r[1]&&String(r[1]).trim());
  lines.innerHTML=rows.map(([k,v])=>`<p><b>${k}:</b> ${esc(String(v).trim())}</p>`).join('');
  text='Note for The Law Office of Joseph D. Anthony III\n'+rows.map(([k,v])=>k+': '+String(v).trim()).join('\n');
  out.hidden=false;out.scrollIntoView({behavior:RM?'auto':'smooth',block:'center'})});
 form._text=()=>text;
 const cp=$('.copy',out);cp.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(text);cp.querySelector('span').textContent='Copied'}catch(e){cp.querySelector('span').textContent='Select and copy'}});}
/* easter egg: pull the lamp chain */
const ch=$('.chain');
if(ch)ch.addEventListener('click',()=>{const on=!document.body.classList.contains('lamp-on');document.body.classList.toggle('lamp-on',on);ch.setAttribute('aria-pressed',on);
 const b=document.createElement('div');b.className='lamp-badge';b.setAttribute('role','status');b.textContent=on?'Click. The lamp’s on.':'Click. Lamp off.';document.body.appendChild(b);
 if(!RM){const f=document.createElement('div');f.className='lamp-flash';document.body.appendChild(f);setTimeout(()=>f.remove(),1700)}setTimeout(()=>b.remove(),2600)});
})();
