"""Builds the share pictures from the game's own title logo and sprites.
Run from the repo root: python docs/share/make_share.py   (needs playwright and ffmpeg)
The wide png is also copied to share.png in the repo root, which is what link previews show.
Makes wide (1200x630, link previews) and square (1080x1080) as png, gif and mp4 in docs/share."""
import base64, os, shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); FPS=20
JS=r"""()=>{
const BUILD=3.2,HOLD=3.3,FIRST=1.2;window.TOTAL=BUILD+HOLD;
const sign=document.createElement('canvas');sign.width=147;sign.height=46;drawSign(sign);
/* extra room above the logo so blocks and roof fall from the top of the picture */
const UP=40,lcv=document.getElementById('lcv'),lx=lcv.getContext('2d');lcv.height=105+UP;lx.translate(0,UP);
window.frame=(W,H,Z,sq,i,n)=>{
 /* the loop starts on the finished logo, so apps that only show the first frame still look right */
 let t=i/n*TOTAL-FIRST;const over=t<0;if(over)t+=TOTAL;
 const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.imageSmoothingEnabled=false;
 const f=Math.min(1,t/BUILD),since=t-BUILD,gy=sq?118:112;
 const shake=since>=0&&since<.22?(Math.floor(since*20)%2?1:-1):0;x.translate(0,shake);
 const sky=['#14213d','#1f2f57','#3a3f6e','#7a4a6b','#c4604a','#e8883f','#f6b45c'];const sh=Math.ceil((gy-6)/sky.length);
 sky.forEach((k,j)=>{x.fillStyle=k;x.fillRect(0,j*sh-2,W,sh+4);if(j){x.fillStyle=sky[j-1];for(let a=0;a<W;a+=2)x.fillRect(a+(j%2),j*sh-2,1,1)}});
 x.fillStyle='#fff0cc';for(let s=0;s<16;s++){const a=(s*67+13)%W,b=(s*23+5)%Math.round(gy*.3);if((s+Math.floor(t*2))%7)x.fillRect(a,b,1,1)}
 for(let a=0;a<W;a++){const h=Math.round(9+5*Math.sin(a*.035+1)+3*Math.sin(a*.09));x.fillStyle='#3d5a3a';x.fillRect(a,gy-h-3,1,h+4)}
 x.fillStyle='#6f9a45';x.fillRect(0,gy-3,W,H-gy+6);x.fillStyle='#8fae58';x.fillRect(0,gy-3,W,1);x.fillStyle='#5c8538';for(let s=0;s<70;s++)x.fillRect((s*41+7)%W,gy+(s*13)%(H-gy+2),2,1);
 const spr=(k,a,b,flip)=>{const m=IMG[k];x.save();x.translate(Math.round(a+(flip?m.width:0)),Math.round(b-m.height));if(flip)x.scale(-1,1);x.drawImage(m,0,0);x.restore()};
 const LX=Math.round((W-155)/2),LY=gy-105;
 spr('TREE',sq?-28:-14,gy+1);spr('TREE',W-(sq?24:38),gy+1);
 lx.clearRect(0,-UP,155,UP);drawLogo(f);
 x.drawImage(lcv,LX,LY-UP);
 /* dust when the roof lands, then chimney smoke */
 if(since>=0&&since<.5){const k=since/.5;x.fillStyle='#e9dcc0';for(let s=0;s<14;s++){const d=s%2?1:-1,r=78+k*(6+s%5*4);if(k<.4+s%4*.18)x.fillRect(Math.round(W/2+d*r),Math.round(gy-3-(s%4)*2-k*7),2,2)}}
 if(since>.3)for(let s=0;s<4;s++){const a=((since-.3)*.55+s*.25)%1;if((since-.3)*.55+s*.25<1&&s)continue;const r=a<.35?2:a<.7?3:4;if(a<.92){x.fillStyle=a<.5?'#f3ead9':'#d9b9a4';x.fillRect(Math.round(LX+129+a*7+Math.sin(a*6+s)*1.5),Math.round(LY-2-a*12),r,r)}}
 if(sq)x.drawImage(sign,Math.round((W-147)/2),gy+10);
 const o=document.createElement('canvas');o.width=W*Z;o.height=H*Z;const y=o.getContext('2d');y.imageSmoothingEnabled=false;y.drawImage(c,0,0,W*Z,H*Z);return o.toDataURL('image/png').split(',')[1]}}"""
def run(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
with sync_playwright() as p, tempfile.TemporaryDirectory() as T:
    q=p.chromium.launch().new_page(); q.goto('file://'+ROOT+'/index.html'); q.evaluate(JS)
    n=round(q.evaluate('TOTAL')*FPS)
    for name,W,H,Z,sq in (('wide',240,126,5,0),('square',180,180,6,1)):
        for i in range(n):
            open(f'{T}/{name}{i:03}.png','wb').write(base64.b64decode(q.evaluate('a=>frame(...a)',[W,H,Z,sq,i,n])))
        out=f'{HERE}/blockhouse-{name}'
        run('-i',f'{T}/{name}000.png','-frames:v','1','-update','1',out+'.png')
        src=['-framerate',str(FPS),'-i',f'{T}/{name}%03d.png']
        gw=W*(3 if name=='wide' else 4)
        run(*src,'-filter_complex',f'scale={gw}:-1:flags=neighbor,split[a][b];[a]palettegen=max_colors=96:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',out+'.gif')
        run(*src,'-c:v','libx264','-pix_fmt','yuv420p','-crf','16','-movflags','+faststart',out+'.mp4')
ICON=r'''()=>{const c=document.createElement('canvas');c.width=c.height=48;const x=c.getContext('2d');
 x.fillStyle='#14213d';x.fillRect(0,0,48,48);x.fillStyle='#24160d';x.fillRect(6,14,36,30);
 x.fillStyle='#8f8f8f';x.fillRect(33,2,6,8);x.fillStyle='#6b4a2e';for(let j=0;j<8;j++)x.fillRect(9-j,6+j,30+j*2,1);x.fillStyle='#3a2716';x.fillRect(2,13,44,1);x.fillRect(5,9,38,1);
 x.fillStyle='#969caa';x.fillRect(4,44,40,2);
 LOGO.big.B.split(',').forEach((row,j)=>[...row].forEach((v,i)=>{if(v!=='1')return;const k=(i+j)%2,q=(j===6?LOGO.stone:LOGO.logs[0])[k],a=14+i*4,b=15+j*4;x.fillStyle=q[2];x.fillRect(a,b,4,4);x.fillStyle=q[0];x.fillRect(a,b,3,3);x.fillStyle=q[1];x.fillRect(a,b,3,1)}));
 const o=document.createElement('canvas');o.width=o.height=192;const y=o.getContext('2d');y.imageSmoothingEnabled=false;y.drawImage(c,0,0,192,192);return o.toDataURL('image/png').split(',')[1]}'''
with sync_playwright() as p:
    q=p.chromium.launch().new_page(); q.goto('file://'+ROOT+'/index.html')
    open(f'{ROOT}/icon.png','wb').write(base64.b64decode(q.evaluate(ICON)))
shutil.copy(f'{HERE}/blockhouse-wide.png',f'{ROOT}/share.png')
