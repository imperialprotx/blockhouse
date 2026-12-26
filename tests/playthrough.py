import os
GAME='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
os.makedirs('shots',exist_ok=True)
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    await pg.goto(GAME);await pg.wait_for_timeout(1500)
    sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    await sh('01_title')
    await pg.click('#bPlay');await pg.wait_for_timeout(300);await sh('02_intro')
    await pg.click('#bUp');await pg.wait_for_timeout(300)
    await pg.evaluate("__api.tap(180,320)");await pg.wait_for_timeout(400);await sh('03_claim')
    await pg.click('#bHere');await pg.wait_for_timeout(300)
    # chop
    await pg.evaluate("__api.tap(206,235)");await pg.evaluate("__api.step(400)");await pg.wait_for_timeout(200);await sh('04_chop')
    print(await pg.evaluate("JSON.stringify({s:__g().state,logs:__g().logs,hour:__g().hour.toFixed(2),act:__g().act&&__g().act.type})"))
    await pg.evaluate("__api.give(5,40,20);__api.tap(178,310)");await pg.evaluate("__api.step(240)");await pg.wait_for_timeout(300);await sh('05_build')
    print(await pg.evaluate("JSON.stringify({menu:__g().menu,state:__g().state,day:__g().day})"))
    # build shelter, walls via menu clicks
    for i in range(3):
      btn=await pg.query_selector('#bList .bitem.main')
      if btn: await btn.click()
      await pg.evaluate("__api.step(400)")
      await pg.evaluate("__api.tap(178,310)");await pg.evaluate("__api.step(200)")
    await sh('06_built')
    print(await pg.evaluate("JSON.stringify({built:__g().built,hp:__g().hp,day:__g().day,food:__g().food,st:__g().state})"))
    await pg.click('#bClose')
    # fishing
    await pg.evaluate("__api.fish();__api.fishPress()");await pg.evaluate("__api.step(220)")
    await pg.evaluate("__api.fishPress()");await pg.evaluate("__api.step(30)");await sh('07_fish')
    print(await pg.evaluate("JSON.stringify(__g().fish&&{ph:__g().fish.ph,k:__g().fish.kind&&__g().fish.kind.id})"))
    await pg.evaluate("if(__g().fish){__g().fish=null;__g().act=null}")
    # flood wave
    await pg.evaluate("__api.startWave()");await pg.evaluate("__api.step(500)");await pg.wait_for_timeout(100);await sh('08_flood')
    await pg.evaluate("__api.step(700)");await pg.wait_for_timeout(200);await sh('09_clear')
    print(await pg.evaluate("JSON.stringify({st:__g().state,hp:__g().hp|0})"))
    await pg.evaluate("__api.buildAll();__api.give(20,20,20)")
    for s,n in [(1,'10_fire'),(2,'11_storm'),(3,'12_freeze')]:
      await pg.evaluate(f"__api.season({s});__api.startWave()");await pg.evaluate("__api.step(480)");await pg.wait_for_timeout(100);await sh(n)
    await pg.evaluate("__api.step(1200)");await pg.wait_for_timeout(200)
    print(await pg.evaluate("__g().state"))
    await pg.evaluate("__api.step(400)");await pg.wait_for_timeout(500);await sh('13_won')
    await pg.click('#bVisit');await pg.wait_for_timeout(200);await sh('14_hist')
    print('ERRORS',errs)
    await b.close()
asyncio.run(main())
