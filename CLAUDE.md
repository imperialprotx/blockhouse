# The Blockhouse

A free browser game from Imperial Pro Inspection ("Rule Your Home", ruleyourhome.com), owned by Neil Arnold in Fort Bend County, Texas. It is a thank you clients get after their inspection. It should be fun first. The home tie-in sits underneath: build a home step by step, pick a good spot, protect it from nature.

Neil is not a programmer. Keep explanations short and practical, and end each reply with a short "what's done / what's next" list.

## Files

- `index.html`: the whole game in one self-contained file (HTML, CSS, JS, pixel art, synthesized sound). No libraries, no build step, no image or audio files, no external requests. Keep it under 200 KB.
- `docs/game-brief.md`: Neil's original game brief (history, guardrails, look and feel).
- `docs/build-framework.md`: the engineering playbook used for Neil's earlier game "Why a Shark?" (whyashark.com). Follow it.
- `tests/`: Playwright scripts that drive the game through `window.__api` without playing it by hand. Screenshots go to `shots/` (gitignored).

## Current game (Version 3)

- Title screen, then a short intro (the schooner Lively lands at the wrong river, New Year's Day 1822), then you claim land on a map of the Brazos bend. Austin rates the spot for flood safety, tree safety and water nearby.
- Four seasons of 4 days each (about 17 seconds a day). The clock runs at about half speed while fishing or hunting. A whole year takes 7.5 to 8 minutes (Neil agreed to 7 or 8, it was 10.4). Change `hourSec`, `walk`, `fishClock` or `huntClock` only with tests/balance.py runs before and after.
- Swing meter (round 2; `JOBS`, `swing`, `swingUpdate`, `drawSwing`): chopping, digging and building show a meter at the bottom of the map with a big button. Tap while the marker is in the gold; the pale middle is PERFECT. Each hit in a row makes it faster and the gold smaller. A miss breaks the streak and costs about half a second, so mashing is far slower than not tapping. Not tapping still works at the old speed, so nobody gets stuck. Every 5 in a row gives a bonus piece. Skilled hits sometimes turn up a lucky find (honey, pecans, an old silver coin). Finished oaks fall with TIMBER! No screen shake with reduced motion. Tap the button, the thing he is working on, or press Space.
- Materials: logs (oaks), stone (gray rocks), clay (red riverbank patch).
- The cabin goes up in 6 visible steps, in order: stone foundation (6 stone), log walls (10 logs), roof (6 logs), door (2 logs), stone chimney (4 stone, 4 clay), cannon (2 logs, 2 stone). A goal bar at the top of the map shows the next step and the materials still needed. Austin gives one true line when each step finishes.
- Helper guide: a pulsing yellow ring and bouncing arrow with a label ("Get stone", "Get clay", "Chop logs", "Build here!", "Fish for food", "Harvest", "Medicine here") always points at the next thing to do. It hides while the player is already doing that job. Stone and clay spots carry small labels. Added after Neil's daughter playtested: new players didn't recognize the resource spots.
- Food: fishing mini game (perch, bass, catfish, rare alligator gar), hunting mini game (deer, turkey, rabbit; one shot, no blood, a hit pops +food and the animal bounds off; deer give a hide), and a corn garden (plant, grows about 30 game hours, faster in rain, harvest 6 food; nothing grows in winter). The family eats 2 food a night. A hungry night costs a heart, and an empty pantry halves work speed.
- Forgiving food (round 1). Fishing (`startFish` to `drawFish`) is a slide bar fight, Neil's design. The bobber goes under; the bar on the right is level with the water and its handle follows the bobber. Slide it up (drag anywhere in the box, or hold Space) to haul the fish to the surface. Green up arrows mean SLIDE UP, red down arrows mean the fish is fighting, LET GO, or the line strains and snaps. It always makes one last run near the surface (`ran`), so holding the bar up never beats the bigger fish. Sinking to the bottom also loses it. The water is three equal bands (Neil's rule) that feel different: green pulls easy, yellow is normal, red is heavy and sinks faster (`DEEP`, `LIFTZ`, `SINKZ`). Losing a fish that was half done still nets a sunfish. Numbers: `hauls`, `lift`, `sink`, `dash`, `snap`, `calm`, `fight` in `FISH`, and `fishSink` in `LEVELS` (higher is easier). Difficulty is set on purpose: Neil liked the original challenge and called an easier version "preschool level". Clear is not the same as easy. Perch are dependable, bass and catfish take skill, the gar is a trophy, slow hands lose the big ones. Doing nothing never lands a fish. Hunting is hold, steer, let go (Neil's design): drag anywhere in the box to steer the sight, let go to shoot (keyboard: arrows aim, Space shoots). The player is always in control; the game must never pull the sight away from the player (an automatic sweep was tried and was frustrating). The sight always sways a little, like real hands (`sway` in `LEVELS`, more in winter). Green means on target, gold means the bonus animal. A quick tap never wastes the shot. One shot per hunt. Bonus animal (Neil's idea): in about two hunts in three a small fast one dashes across the back, up to twice; it pays its food plus 2 and 30 score. Long shots (Neil's idea): in 4 of 10 hunts the animal stands far off on the horizon, 60% size with a 60% sight and target, and pays 2 extra food (`longOdds`, `longFood`, `longSize`); the fast bonus animal never comes on those hunts. Up to 3 animals roam the map, 2 in winter (`game`, `gameWinter`, `gameEvery`). Until the first hunt ever on a phone, animals glow with a yellow ring and "Tap to hunt" (`drawHuntGlow`, saved under `HUNTED`). Deer are the easy shot, turkeys and rabbits take care, the bonus is a gamble (`run`, `go`, `stop` in `ANIM`, target boxes in `onNear` and `onFar`, `bonusOdds` and `bonusFood` in `CFG`). Two fed nights in a row with nobody sick win back a heart. When hunger leaves the family on its last heart, a kind neighbor leaves 4 food, once per season. "Try this season again" starts with at least 2 hearts and 4 food.
- Neil's decision: a family that plays badly should still usually finish the year, with fewer stars (star ratings not built yet).
- Fever event (summer, sometimes winter): trade 2 hides or 4 food at the Tonkawa camp for willow bark tea within 2 days, or lose a heart. A hide also trades for 3 dried meat any time.
- Each season ends with a nature wave tied to a visible piece of the house: spring flood (foundation and high ground), summer wildfire (oaks near the house make it worse), fall hurricane (roof, nearby oak limbs), winter blue norther (chimney). Critters taunt in speech bubbles and are shooed by tapping them or firing the cannon. The door halves critter damage. Tap the house during a wave to patch it with logs.
- Win screen (must fit a small phone without cutting off the headline; check it when adding anything): "Rule Your Home!", the Austin quote, score, Share, Play again, a "Book your inspection" link to https://www.ruleyourhome.com, and a tease that the family is growing and a bigger new home comes in Chapter 2.
- Game logo: the title is a pixel art blockhouse built out of letter blocks (`LOGO`, `drawLogo`, `playLogo`). The blocks drop in from the ground up in about 1.5 seconds: stone course, HOUSE, BLOCK, then the roof with THE and the chimney. The O of HOUSE is the front door. Neil asked for it so the building blocks and the digital blocks become one idea. A new name needs new letters in `LOGO`. Reduced motion shows it finished.
- Sponsor sign: a wooden "Powered by Imperial Pro" sign on the title and win screens (`LION`, `drawSign`), linking to https://www.ruleyourhome.com/. The lion and star are traced to 40 by 40 pixels from the real seal in the imperial-pro-assets repo. The red square leans about 10 degrees on purpose. Never straighten it. Neil asked for this because the smooth seal looked out of place. Pixel font `F3` holds only the letters used so far, `F5` has all capitals but no digits.
- Neil sometimes forgets the name of the art style: it is "8 bit pixel art".
- Everything on screen is 8 bit, boxes and words too (Neil's rule), as long as it stays easy to read. No round corners, smooth circles, emoji or system fonts. Text uses `px8`, a cut down Jersey 10 font embedded in the file (license in docs/font-license.txt). It has basic keyboard characters only, already enlarged by 1.25. Canvas helpers: `rr` (notched box), `pel` (pixel oval), `brk` (corner brackets that mark a target), `pxText` with `F5` (big capital labels).
- Buttons must look like buttons and start with a verb. The build menu's main choice is a glowing `goBtn` ("Build the foundation!"). If materials are short it becomes "Chop logs!" and walks him there.
- Fish: two schools swim in the river (`SCHOOLS`, `drawSchool`) with a label and a leaping fish, so players know to fish there. Tapping them starts fishing. The canoe going by is a Karankawa neighbor paddling (`PADDLER`), friendly scenery.
- Critter lines must be plain words anyone understands at once (Neil's rule). `yelp` lines play when a critter is scared off, by the cannon or on foot, so they must fit both.
- Alerts (`alertNow`, `drawAlert`): one blinking bar at the top of the map, most urgent first: house breaking, critter, fever, ripe corn, low food, part ready to build. Red is trouble, orange is good news. Tapping the bar does the job (`goDo`). It beeps when it appears, and red ones repeat every 8 seconds. Low food turns the food chip orange, empty turns it red. The blink is slow on purpose (safe for eyes) and stays still with reduced motion.
- About the History page: fun, positive local history. The Blockhouse on the Brazos (the Lively, the Fort, Fort Bend, Richmond), Stephen F. Austin, famous Richmond neighbors (Jane Long, Mirabeau B. Lamar, Deaf Smith, Morton Cemetery), the first people of the river (Karankawa and Tonkawa, described positively), and a "Go see it for yourself" section (Neil's idea) with buttons to Downtown Richmond (developrichmondtx.com), the Old Sugar Land walking tour (visitsugarlandtx.com) and the Fort Bend Museum; the win screen button `bVisit` jumps to it. The museum is at 410 South 5th Street, Richmond, fortbendmuseum.org. Neil's decision: keep this page positive and about the blockhouse. Leave out slavery and the conflict details; the museum covers the full story. This overrides the History page guidance in docs/game-brief.md.
- Progress saves to localStorage at the start of each season, with an in-memory fallback.

Tune with the numbers in `CFG`, `LEVELS`, `PARTS`, `FISH`, `ANIM` and `CRIT` at the top of the script. Levels differ by config numbers, never by new code paths.

## Art style (Neil's direction)

Keep the retro throwback look: 8-bit style pixel art like 1980s computer games (the Apple II era that classics like The Oregon Trail came from). Neil considers this look essential. Everything is drawn from text-grid sprites with smoothing off. To push it further toward "professional retro," consider a limited 16-color palette, chunkier and consistent pixel sizes, a bitmap pixel font drawn in code (no external font requests), retro chiptune music and sound effects, and an optional scanline effect. The genre and era look are fine. Never copy The Oregon Trail's specific art, screens, wagon or party UI, fonts, characters or famous lines.

## Guardrails (must follow)

- The slogan is always "Rule Your Home!" on its own. Never put "You" in front of it, because the "you" is implied (Neil's rule). This overrides the wording in docs/game-brief.md.
- No Native people, Mexican soldiers or any real group as enemies. Threats are nature and animals only. The cannon is used only against nature and critters, never people.
- The Karankawa are the Native people most closely tied to Fort Bend County's early history. In the game they appear only as peaceful background: round lodges with smoke and a beached dugout canoe across the river, a canoe that paddles down the river now and then, and an early Austin line ("The Karankawa have lived on this river for generations, long before we came."). Neil chose not to make them the trading partners, because Austin's colony and the Karankawa were in conflict by 1823 and 1824. The History page describes them positively as the first people of the river. The Tonkawa camp is the friendly trading partner. That is historically grounded, since the Tonkawa traded with and scouted for Austin's settlers. Draw the trader as an ordinary person with no headdress clichés, speaking plain English ("Welcome, neighbor.").
- Don't use the Oregon Trail name, look, characters or famous lines. All art and characters are original. Austin is drawn as a friendly original cartoon.
- No gore. Cartoony, warm, family friendly.
- Not an inspection game. No inspection jargon in gameplay. The only business tie-ins are the logo, the "Rule Your Home" wording and the booking link.
- No ads, no tracking, no analytics, no data collection, no forms. External links use target _blank and rel noopener.
- Visible game text: no hyphens, no em dashes, short plain sentences.
- No alert, confirm or prompt anywhere. localStorage only inside try/catch. roundRect always has a rect fallback. Respect prefers-reduced-motion. Sound starts muted.

## Testing

```
pip install playwright && python -m playwright install chromium
python tests/playthrough.py      # every screen through to the win screen; prints ERRORS []
python tests/build_stages.py     # cabin build steps
python tests/food_and_trade.py   # garden, hunting, fever, trade
python tests/balance.py        # 96 simulated years at 4 skill levels; clumsy (.12) should win most, skilled nearly all
python tests/tuning_bot.py       # idle player should lose spring; a builder on the bluff should survive it
```

Also run `node --check` on the extracted script after edits. Look at the screenshots; don't assume.

## Deploy

- Live on Netlify: project "blockhousegame" (Pierless team; there is also a newer, empty Pier less Foundation team, which is the wrong one), at https://blockhousegame.netlify.app. The "Powered by Netlify" badge is turned off so it can't cover the game's buttons.
- Domain: blockhousegame.com, registered at Dynadot. DNS uses Dynadot DNS with an A record @ to 75.2.60.5 and a CNAME www to blockhousegame.netlify.app. Netlify shows blockhousegame.com as the primary domain, and www redirects to it. HTTPS turns on once the DNS has spread.
- The first deploy was a manual upload of index.html. Automatic deploys are left off on purpose, see Netlify credits below.

- Pushing does not deploy. Publish once per finished round with the Netlify connector: deploy-site for site bc660a70-a603-4257-8423-9a763853147a, run from a clean folder holding only index.html, share.png, icon.png, robots.txt, sitemap.xml, google2c7d441af82bce53.html and netlify.toml, with NODE_USE_ENV_PROXY=1 in cloud sessions.
- `netlify.toml` sets the publish folder and keeps CLAUDE.md, docs and tests off the public website.

## Still to do

- Status: Neil called the game good enough to be live on Dec 26, 2026 and paused new work. Rounds 1 (food, fishing, hunting) and 2 (swing meter, 8 minute year) are live. Playtest reports from Neil and his daughter come first when work starts again.
- Round 3 when Neil is ready: cabin piece celebrations, livelier disasters with season stars. After that a full retro pass (music, limited palette), then a journal, daily goals and unlockables.
- Neil to make the GitHub repo private.
- Short intro journey up the Brazos (optional, skippable).
- Later: Chapter 2 (a bigger new home on the same land as the family grows), then more chapters jumping forward in time. A possible "Alamo: What If?" bonus chapter, clearly labeled as a what if.

## Netlify credits (watch these)
The Netlify team is on the Free plan: 300 credits a month with a hard limit, and each successful live publish costs 15. The team also holds whyashark.com and rpoint.app, so all share the same credits. Batch changes: finish and test a whole round, then publish once. Never publish for a single small tweak without asking Neil. Pushing to GitHub does not publish and costs nothing on Netlify; do not link the repo for auto publishing, because then every push would cost credits.

## Share pictures
`docs/share/` holds the animated logo (wide and square; png, gif, mp4), built from the game's own logo and sprites by `docs/share/make_share.py`. Run it again if the logo changes. `share.png` in the repo root is only the link preview picture (og:image); the game itself never loads it and stays one self contained file.

## Google
Neil wants the game found on Google, tied to Imperial Pro Inspection LLC (use that exact name). The head of index.html holds the title, description, canonical address, link preview tags and structured data; the business there points to the same `#business` id ruleyourhome.com uses. Never put `noindex` back, and never add ratings or reviews to the game's structured data. `robots.txt`, `sitemap.xml` and `icon.png` (made by `docs/share/make_share.py`) go live with the game. Search Console is Neil's, verified by the file `google2c7d441af82bce53.html`. Never delete it or leave it out of a publish, or Google drops the verification.

## Moving to Cloudflare (in progress, Dec 26, 2026)
Neil chose to move the game from Netlify to Cloudflare, because plain files are free and unlimited there. Until the domain moves, blockhousegame.com is still served by Netlify.
- Test copy: https://blockhouse.neil-182.workers.dev, Worker `blockhouse` (files only, no code) in account 182c07729181aa2d311994fcfc996bea.
- To publish: put index.html, share.png, icon.png, robots.txt, sitemap.xml and google2c7d441af82bce53.html in a clean folder (never netlify.toml, notes or tests). With the Cloudflare connector, POST `/workers/scripts/blockhouse/assets-upload-session` with a manifest of path to {hash: first 32 hex of the sha256, size}. Send the files with `docs/deploy/cloudflare_upload.py`. Then PUT `/workers/scripts/blockhouse` with the finished token and assets config `html_handling: none`, `not_found_handling: none`, `_redirects: "/ /index.html 200"`. Those settings keep the Google file at its exact address. If no buckets come back, nothing changed and the first token is already the finished one.
- Next: add blockhousegame.com to Cloudflare, Neil changes the nameservers at Dynadot, attach the domain and www to the Worker, check everything, then retire the Netlify project only when Neil says so.
