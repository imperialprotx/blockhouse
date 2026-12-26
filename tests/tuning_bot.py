import os
GAME='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','index.html'))
os.makedirs('shots',exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
BOT="""(()=>{const g=__g();if(g.state!=='play'||g.night>0)return;
 if(g.menu){const b=document.querySelector('#bList .bitem.main');if(b&&!b.disabled)b.click();else document.querySelector('#bClose').click();return}
 if(g.act||g.tx!=null)return;
 const PARTS=['foundation','walls','roof','door','chimney','cannon'];
 const need={foundation:[0,6,0],walls:[10,0,0],roof:[6,0,0],door:[2,0,0],chimney:[0,4,4],cannon:[2,2,0]};
 const np=PARTS.find(p=>!g.built[p]);if(!np)return;
 if(g.paid[np]||(g.logs>=need[np][0]&&g.stone>=need[np][1]&&g.clay>=need[np][2])){__api.tap(g.site.x,g.site.y);return}
 if(g.logs<need[np][0]){const t=g.trees.filter(t=>t.logs>0).sort((a,b)=>Math.hypot(a.x-g.px,a.y-g.py)-Math.hypot(b.x-g.px,b.y-g.py))[0];if(t)__api.tap(t.x,t.y-14)}
 else if(g.stone<need[np][1])__api.tap(46,186); else __api.tap(__clay().x,__clay().y);})()"""
async def run(site,bot,label):
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':390,'height':844})
    await pg.goto(GAME);await pg.wait_for_timeout(500)
    await pg.evaluate("__api.start()");await pg.evaluate(f"__api.claim({site[0]},{site[1]})")
    for i in range(4000):
      if bot: await pg.evaluate(BOT)
      await pg.evaluate("__api.step(6,1/60)")
      st=await pg.evaluate("__g().state")
      if st!='play': break
    for i in range(200):
      st=await pg.evaluate("__g().state")
      if st!='wave':break
      await pg.evaluate("__api.step(30,1/60)")
    print(label,await pg.evaluate("JSON.stringify({st:__g().state,day:__g().day,built:Object.keys(__g().built),hp:__g().hp|0,max:__g().max,food:__g().food,hearts:__g().hearts,logs:__g().logs,stone:__g().stone,e:__g().site.e.toFixed(2)})"))
    await b.close()
async def main():
  await run((178,320),False,'idle-high')
  
  await run((178,320),True,'bot-high')
  await run((178,320),True,'bot-high-full')
asyncio.run(main())
