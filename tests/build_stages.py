import os
GAME='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
os.makedirs('shots',exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    await pg.goto(GAME);await pg.wait_for_timeout(1200)
    sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    await sh('01_title')
    await pg.evaluate("__api.start();__api.claim(178,320);__api.step(200)");await sh('02_start')
    await pg.evaluate("__api.tap(46,186);__api.step(500)");await sh('03_stone')
    print(await pg.evaluate("JSON.stringify({stone:__g().stone,act:__g().act&&__g().act.type})"))
    await pg.evaluate("__api.give(10,30,20,10)")
    for k in range(6):
      await pg.evaluate("__api.tap(178,320);__api.step(240)")
      btn=await pg.query_selector('#bList .bitem.main')
      if k==1: await sh('04_menu')
      if btn: await btn.click()
      await pg.evaluate("__api.step(500)")
      await pg.screenshot(path=f'shots/h{k}.png',clip={'x':95,'y':230,'width':200,'height':140})
    print(await pg.evaluate("JSON.stringify({built:Object.keys(__g().built),hp:__g().hp,max:__g().max,st:__g().state})"))
    await sh('05_done')
    await pg.evaluate("__g().food=0;__api.step(30)");await sh('06_hungry')
    await pg.evaluate("__g().food=10;__api.startWave();__api.step(500)");await sh('07_flood')
    print(errs)
    await b.close()
asyncio.run(main())
