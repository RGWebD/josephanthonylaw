import asyncio
from playwright.async_api import async_playwright
B='https://rgwebd.github.io/josephanthonylaw/';O='/workspace/lead9/qa/shots/'
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    # intro moment
    c=await b.new_context(viewport={'width':1440,'height':900});pg=await c.new_page()
    await pg.goto(B,wait_until='domcontentloaded');await pg.wait_for_timeout(1500);await pg.screenshot(path=O+'final_intro_1440.png');await c.close()
    for w,h,tag in [(1440,900,'desktop'),(390,844,'mobile')]:
      c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1 if w>500 else 2);await c.add_init_script("try{sessionStorage.setItem('ja_lamp','1')}catch(e){}")
      pg=await c.new_page();await pg.goto(B,wait_until='domcontentloaded');await pg.wait_for_timeout(3500)
      await pg.screenshot(path=O+f'final_hero_{tag}.png')
      y=0
      while y<await pg.evaluate('document.body.scrollHeight'):
        await pg.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})');await pg.wait_for_timeout(100);y+=500
      await pg.wait_for_timeout(1500)
      top=await pg.evaluate('document.querySelector(".consult").getBoundingClientRect().top+scrollY')
      await pg.evaluate(f'scrollTo({{top:{top}-{140 if w>500 else 90},behavior:"instant"}})');await pg.wait_for_timeout(300)
      await pg.click('#cn-t-dui');await pg.wait_for_timeout(2200)
      await pg.screenshot(path=O+f'final_signature_consult_{tag}.png')
      top=await pg.evaluate('document.querySelector(".nums").getBoundingClientRect().top+scrollY')
      await pg.evaluate(f'scrollTo({{top:{top}-260,behavior:"instant"}})');await pg.wait_for_timeout(1500)
      await pg.screenshot(path=O+f'final_numbers_{tag}.png')
      for p_ in ['about','contact']:
        await pg.goto(B+p_+'.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2500);await pg.screenshot(path=O+f'final_{p_}_{tag}.png')
      await c.close()
    await b.close()
asyncio.run(run())
