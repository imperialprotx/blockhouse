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
    await pg.goto(GAME);await pg.wait_for_timeout(1000)
    sh=lambda n:pg.screenshot(path=f'shots/{n}.png')
    await sh('v3_title')
    await pg.evaluate("__api.start();__api.claim(178,320);__api.step(600)");await sh('v3_map')
    print(await pg.evaluate("JSON.stringify({garden:__g().garden,animals:__g().animals.map(a=>a.k)})"))
    # garden plant
    await pg.evaluate("const gd=__g().garden;__api.tap(gd.x,gd.y);__api.step(400)")
    print('garden',await pg.evaluate("__g().garden.st"))
    await pg.evaluate("__g().garden.h=29.9;__api.step(10)");await pg.evaluate("const gd=__g().garden;__api.tap(gd.x,gd.y);__api.step(400)")
    print('after harvest',await pg.evaluate("JSON.stringify({st:__g().garden.st,food:__g().food})"))
    # hunt
    await pg.evaluate("__g().hour=0;__api.hunt();__api.step(40)");await sh('v3_hunt')
    # force hit
    await pg.evaluate("const h=__g().hunt;h.cx=h.ax;h.cy=nearY(h);__api.huntPress();__api.step(20)");await sh('v3_hit')
    await pg.evaluate("__api.step(120)")
    print('hunt',await pg.evaluate("JSON.stringify({food:__g().food,hides:__g().hides,hunt:!!__g().hunt})"))
    # sickness and trade
    await pg.evaluate("__api.sick();__g().hides=2;__api.step(30)");await sh('v3_sick')
    await pg.evaluate("__api.trade()");await pg.wait_for_timeout(200);await sh('v3_trade')
    await pg.click('#trList .bitem.main');await pg.evaluate("__api.step(30)")
    print('sick after',await pg.evaluate("JSON.stringify({sick:__g().sick,hides:__g().hides})"))
    await pg.click('#bHist1') if False else None
    print(errs);await b.close()
asyncio.run(main())
