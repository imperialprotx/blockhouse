# SINGLE FILE BROWSER GAME BUILD FRAMEWORK

You are building a complete browser game as ONE self contained HTML file, using the same framework that built "Why a Shark?" (whyashark.com/game). The theme and mechanics of this game will be different and will be described by Neil. This document is the engineering playbook: architecture, patterns, code skeletons, and the build process. Follow the framework exactly; invent the game inside it. If the theme brief conflicts with a rule here, ask Neil.

════════════════════════════════════════
1. THE DELIVERABLE
════════════════════════════════════════

One file, game.html. All CSS, JavaScript, art, and sound inline. No frameworks, no build step, no libraries, no image files, no audio files. The only external requests allowed are Google Fonts. Keep the finished file under 200 KB. Include <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">, a real <title>, <meta name="robots" content="noindex, follow">, and <meta name="theme-color"> matching the background. Deliver the file to Neil ready to copy; do not deploy anywhere. After delivering, summarize the controls, the scoring, and anything you consciously left out in a few short sentences.

════════════════════════════════════════
2. CORE ARCHITECTURE (this is the skeleton that worked)
════════════════════════════════════════

CANVAS FOR GAMEPLAY, DOM FOR MENUS. The game simulation draws to one <canvas>. Title screen, level clear screen, win screen, and any dialog are HTML overlay divs (class .ov, shown with a .on class) positioned absolutely over the canvas. DOM overlays give you crisp scalable text, real buttons, and screen reader labels for free. Never draw menus on the canvas.

FIXED LOGICAL RESOLUTION. Pick a portrait logical size such as W=400, H=720 and write ALL game code in those units. One fit() function scales the wrapper to the window and the canvas to devicePixelRatio (cap dpr at 2.5), and publishes the scale as a CSS variable so overlay text scales with the canvas:

```js
const W=400,H=720; let S=1;
function fit(){
  const dpr=Math.min(devicePixelRatio||1,2.5);
  S=Math.min(innerWidth/W,innerHeight/H);
  wrap.style.width=W*S+'px'; wrap.style.height=H*S+'px';
  wrap.style.setProperty('--s',S);
  cv.width=Math.round(W*S*dpr); cv.height=Math.round(H*S*dpr);
  ctx.setTransform(cv.width/W,0,0,cv.height/H,0,0);
}
addEventListener('resize',fit); fit();
```

Every overlay font size and padding in CSS uses calc(var(--s)*Npx) so the UI scales identically to the game.

ONE STATE OBJECT, ONE CONFIG ARRAY. All mutable game state lives in a single object g, rebuilt from scratch by newGame(levelIndex, state, carriedScore). The game's difficulty lives in a LEVELS array of plain config objects (spawn rates, speeds, thresholds, win conditions, intro lines). Levels differ by NUMBERS in config, never by new code paths. This is what makes tuning fast: every knob is in one array at the top of the file.

STATE MACHINE BY STRING. g.state is one of 'title', 'play', 'victory' (a short scripted win animation), 'won'. update(dt) branches on it at the top. The title screen runs the same engine with a scripted idle animation so the game is alive behind the menu.

THE LOOP. One requestAnimationFrame loop. Clamp dt to 0.05 so a background tab does not explode the simulation on return. Pause on visibilitychange and also suspend or resume audio there:

```js
let last=performance.now(),paused=false;
document.addEventListener('visibilitychange',()=>{paused=document.hidden;last=performance.now();});
function loop(now){const dt=Math.min(.05,(now-last)/1000);last=now;
  if(!paused)update(dt); draw(); requestAnimationFrame(loop);}
```

════════════════════════════════════════
3. ART: PIXEL SPRITES FROM TEXT GRIDS
════════════════════════════════════════

Characters are defined as arrays of strings, one character per pixel cell, with a color map. Prerender each sprite once to an offscreen canvas, then drawImage it every frame. Variants (open mouth, blink, alternate walk frame) are made by transforming rows of the grid, not by drawing new art:

```js
const HERO=["..##..",".####.","######","..##.."];
const COL={"#":"#00C2FF"};
function sprite(map,px){const c=document.createElement('canvas');
 c.width=map[0].length*px;c.height=map.length*px;const x=c.getContext('2d');
 map.forEach((row,j)=>[...row].forEach((ch,i)=>{if(COL[ch]){x.fillStyle=COL[ch];x.fillRect(i*px,j*px,px,px)}}));
 return c;}
```

Always ctx.imageSmoothingEnabled=false before drawing sprites. Flip a character by ctx.scale(-1,1) inside save and restore; never author a mirrored grid. Secondary art (vehicles, props, people) can be drawn with primitive shapes and roundRect, but ALWAYS include the fallback: ctx.roundRect?ctx.roundRect(...):ctx.rect(...). Give the hero a soft ellipse glow underneath and a sin(t) bob so it feels alive even when idle. For the title screen, render the hero sprite large into a small DOM canvas and bob it with a CSS keyframe.

════════════════════════════════════════
4. SOUND: SYNTHESIZED, MUTED BY DEFAULT
════════════════════════════════════════

No audio files. WebAudio oscillators and filtered noise, built lazily on first user gesture (browsers block audio before interaction). Start MUTED with a visible speaker toggle at the top corner. Two helpers cover everything:

```js
function tone(type,f0,f1,dur,vol,delay=0){/* osc + gain envelope, freq ramps f0 to f1 */}
function noise(dur,vol,freq){/* buffer of random samples through a lowpass */}
```

Build a small SFX object of named one liners (chomp, win arpeggio of 4 rising notes, lose of 4 falling notes, pop, thud). Short envelopes, exponentialRampToValueAtTime to .001, volumes around .1 to .3. A win is an arpeggio of triangle tones; a thud is a 140 to 60 Hz sine plus low noise.

════════════════════════════════════════
5. INPUT: ONE FINGER, FULLY PLAYABLE
════════════════════════════════════════

The game must be beatable with one finger on a phone and with keys on a desktop. Pattern: pointer events on the canvas, mapped into logical coordinates, with drag to steer and pointer capture; keyboard arrows plus WASD set a direction vector and cancel the touch target. Detect touch with matchMedia('(pointer:coarse)') and swap the instruction text on the title screen accordingly (never show "arrow keys" to a phone). preventDefault on pointerdown, touch-action:none and overscroll-behavior:none on html and body so the page never scrolls or zooms mid game. Movement uses a max speed plus smoothing (velocity eases toward target with k=min(1,8*dt)) so steering feels like swimming, not teleporting.

════════════════════════════════════════
6. GAME FEEL: THE CHEAP TRICKS THAT MATTER
════════════════════════════════════════

- Particles: one puff(x,y,n,color,speed,up,gravity,size) helper spraying small squares with lifetimes. Use it for every hit, eat, break, and celebration. Confetti on the win screen is 70 particles falling from the top in 5 colors.
- Banners and hints: a queue of timed messages drawn at the top of the canvas, plus a hint(key,text) wrapper that fires each tutorial message only once per run. Teach the whole game through timed hints in the first 10 seconds of level 1 instead of a tutorial screen.
- Speech: characters say short things in little white bubbles with a timer. Enemies taunt, then yelp when beaten. Comedy carries small games.
- Reactive world: whatever the game's central meter is (a level bubble, a health bar, a balance gauge), draw it in the HUD and make the world visibly respond to it (cracks grow, colors shift from green through amber to red).
- Win condition held, not touched: require the win state to hold for 2 continuous seconds (a winHold accumulator that drains twice as fast as it fills) and show it as a thin progress bar. Prevents flickery accidental wins.
- Scripted victory: when the player wins, switch to a 'victory' state where the game briefly plays itself (the hero does a lap, cleans up remaining objects) before the score screen. It feels like a reward, not a popup.
- Escalation: three levels is the sweet spot. Level 1 teaches, level 2 adds a second pressure source plus a weather or environment twist, level 3 doubles spawn pairs and speed. Each level clear screen shows one short themed lesson line.

════════════════════════════════════════
7. SAFETY RAILS (every one of these bit us or almost did)
════════════════════════════════════════

- localStorage ONLY inside try catch, with an in memory fallback. Private browsing must not break the game.
- No alert, confirm, or prompt anywhere. They freeze automation and look broken.
- Cap dt, cap entity counts (prune particle and object arrays every frame), keep 60fps on a mid phone.
- roundRect fallback everywhere it is used.
- prefers-reduced-motion: kill CSS animations in a media query.
- Audio context may be suspended; resume it on the start button, and guard every SFX call behind the muted flag and a null check.
- External links (if the brief includes any) open with target _blank and rel noopener. No forms, no payments, no data collection, no analytics.

════════════════════════════════════════
8. TEST HOOKS: MAKE THE GAME DRIVABLE WITHOUT PLAYING IT
════════════════════════════════════════

Expose a dev API at the bottom of the script. This is how the game gets verified programmatically and how future sessions debug it:

```js
window.__g=()=>g;
window.__api={start,spawnEnemy,startVictory,step:(n,dt)=>{for(let i=0;i<n;i++)update(dt)}};
```

step(n,dt) advances the simulation without rendering, so a headless browser can fast forward three minutes of play in milliseconds, assert the win fires, assert scores accumulate, and screenshot any state.

════════════════════════════════════════
9. THE BUILD PROCESS (do these steps in this order)
════════════════════════════════════════

1. Read the theme brief. Restate the core loop in two sentences and the win condition in one. Get a yes before writing code.
2. Write the LEVELS config and the g state shape first, then the loop, then input, then drawing, then sound, then overlays.
3. Extract the inline script and run node --check on it. Fix syntax before anything else.
4. Open the file in a headless browser. Screenshot the title screen, start the game via __api.start(), step() the simulation, screenshot mid game, force the win, screenshot the win screen. Look at the screenshots; do not assume.
5. Playtest tuning questions against the config: can level 1 be lost by doing nothing? Can it be won inside 60 seconds by playing well? Does level 3 feel meaningfully faster than level 1? Adjust numbers only.
6. Check file size, check the no alert rule, check localStorage guards, check touch instructions versus keyboard instructions.
7. Deliver the single file with the controls and scoring summary.

════════════════════════════════════════
10. WHAT THE THEME BRIEF SUPPLIES (ask Neil if missing)
════════════════════════════════════════

The framework above is theme neutral. From Neil's brief, extract: the hero (and its pixel sprite direction), the goal that maps to the win meter, the good things to collect or balance, the enemies or pressure sources and their taunts, the setting drawn behind the action, the color palette and fonts, the title and tagline for the title screen, any links allowed on the win screen, and the tone of the copy. Visible game text follows Neil's standing copy rules: no hyphens, no em dashes, no bullet points, short plain sentences, family friendly. Mechanics are yours to invent inside the one finger rule; make the message the mechanic, so playing the game teaches whatever the theme is about.
