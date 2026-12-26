# Plays full years at several skill levels and home spots and prints how many are won.
# skill = chance each tenth of a second that the player reacts to the fish, or taps while the swing meter is in the gold. Pass another html path to compare.
import asyncio,os,sys
from playwright.async_api import async_playwright
BOT=r"""([sx,sy,skill,seed])=>{
 let s=seed;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296};
 __api.start();__api.claim(sx,sy);const log=[];let lastS=0,maxIdle=0,secs=0,built={},fails=0;
 const need={foundation:[0,6,0],walls:[10,0,0],roof:[6,0,0],door:[2,0,0],chimney:[0,4,4],cannon:[2,2,0]},P=Object.keys(need);
 const act=()=>{const g=__g();
  if(g.menu){const b=[...document.querySelectorAll('#bList .bitem')].find(b=>!b.disabled);if(b)b.click();else document.querySelector('#bClose').click();return}
  if(g.fish){const f=g.fish;if(f.ph==='cast')__api.fishPress();else if(f.ph==='dive'){if(Math.random()<skill)f.pull=f.fight?null:1}
    if(f.ph==='cast'&&g.food>=5){g.fish=null;g.act=null}return}
  if(g.hunt){g.hunt=null;g.act=null;return}
  if(__api.inGold&&__api.inGold()!==null){const on=__api.inGold();if(on?Math.random()<skill:Math.random()<(1-skill)*.03)__api.swing();return}
  if(g.act||g.tx!=null)return;
  if(g.state==='wave'){const c=g.crit.find(c=>!c.flee);if(c)__api.tap(c.x,c.y);else if(g.hp<g.max-20&&g.logs>=2)__api.tap(g.site.x,g.site.y);return}
  if(g.crit.some(c=>!c.flee)){const c=g.crit.find(c=>!c.flee);__api.tap(c.x,c.y);return}
  if(g.sick&&g.food>=4){__api.trade();const b=[...document.querySelectorAll('#trList .bitem')].slice(0,2).find(b=>!b.disabled);if(b){b.click();return}}
  if(g.garden&&(g.garden.st==='ripe'||(g.garden.st==='empty'&&g.season<3))){__api.tap(g.garden.x,g.garden.y);return}
  if(g.food<3){__api.tap(310,300);return}
  const np=P.find(p=>!g.built[p]);
  const tree=()=>{const t=g.trees.filter(t=>t.logs>0).sort((a,b)=>Math.hypot(a.x-g.px,a.y-g.py)-Math.hypot(b.x-g.px,b.y-g.py))[0];if(t)__api.tap(t.x,t.y-14)};
  if(!np){if(g.logs<6)tree();else if(g.hp<g.max-20)__api.tap(g.site.x,g.site.y);else __api.tap(310,300);return}
  const n=need[np];if(g.paid[np]||(g.logs>=n[0]&&g.stone>=n[1]&&g.clay>=n[2])){__api.tap(g.site.x,g.site.y);return}
  if(g.logs<n[0])tree();else if(g.stone<n[1])__api.tap(46,186);else __api.tap(__clay().x,__clay().y);};
 for(let i=0;i<60000;i++){act();__api.step(6);secs+=.1;const g=__g();
  for(const b in g.built)if(!built[b]){built[b]=1;log.push(b+' S'+(g.season+1)+'D'+g.day)}
  if(g.state==='clear'){log.push('CLEAR'+(g.season+1)+' hp'+(g.hp|0)+'/'+g.max+' food'+g.food+' hearts'+g.hearts+' t'+(secs|0)+'s');document.querySelector('#bNext').click()}
  if(g.state==='lost'){fails++;log.push('LOST S'+(g.season+1)+' '+document.querySelector('#lMsg').textContent);break}
  if(g.state==='won'||g.state==='victory'){log.push('WON hp'+(g.hp|0)+'/'+g.max+' food'+g.food+' hearts'+g.hearts+' fish'+g.stats.fish+' gar'+g.stats.gar+' t'+(secs|0)+'s');break}}
 return log}"""
GAME='file://'+os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','index.html'))
SITES=[(178,320),(100,470),(265,330)]
async def one(b,site,skill,seed):
    pg=await b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(GAME);r=await pg.evaluate(BOT,[*site,skill,seed]);await pg.close();return skill,r,errs
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--no-sandbox']);sem=asyncio.Semaphore(4)
    async def job(*a):
      async with sem:return await one(b,*a)
    res=await asyncio.gather(*[job(s,k,n) for k in (.9,.3,.12,.05) for s in SITES for n in range(1,9)])
    for k in (.9,.3,.12,.05):
      rs=[r for q,r,_ in res if q==k];won=[r for r in rs if r[-1].startswith('WON')]
      print('skill',k,'won',len(won),'of',len(rs),'| lost:',sorted({r[-1] for r in rs if r[-1].startswith('LOST')}))
      print('   example:',' | '.join(rs[0]))
    print('ERRORS',[e for _,_,x in res for e in x]);await b.close()
asyncio.run(main())
