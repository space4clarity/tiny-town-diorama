# Tiny Town Diorama (phone / PWA version)

Build a little pixel-art town: place buildings, houses, props and trees on a
diorama board, paint paths, cobblestones and water, and switch between day,
dusk and night.

## Play on your phone (GitHub Pages)

1. Create a new GitHub repository (for example `tiny-town`).
2. Upload **everything in this folder** (`index.html`, `manifest.webmanifest`,
   `sw.js`, `.nojekyll`, and the `icons` folder) to the root of the repo.
3. In the repo go to **Settings → Pages**, set *Source* to **Deploy from a
   branch**, pick `main` and `/ (root)`, and save.
4. After a minute your game is live at `https://<your-username>.github.io/tiny-town/`.
5. Open that link on your phone:
   - **iPhone (Safari):** Share button → **Add to Home Screen**.
   - **Android (Chrome):** menu ⋮ → **Install app** / **Add to Home screen**.

It then opens full-screen like an app and works offline. Your board is saved on
the device automatically.

The game also includes an **Install** button. On Android/Chrome it opens the
browser's install prompt. On iPhone/iPad, open the site in Safari, tap **Share**,
then choose **Add to Home Screen**.

## Controls

| Action | Touch | Mouse |
| --- | --- | --- |
| Place a piece | pick it in the palette, then tap the board (drag before lifting to aim) | click |
| Move a piece | tap it to select it (outlined), then drag it. Dragging a piece that isn't selected just pans the view | drag |
| Remove | tap it, then **Delete** (or use **Eraser**) | right-click / Delete key |
| Pan | drag anywhere (over pieces too, unless the piece is selected) | drag empty ground / middle-drag |
| Zoom | pinch | scroll wheel |
| Paint ground | **Ground** tab, pick a brush, drag | same |
| Add villagers / animals | **People** tab, then tap where they should start | click |
| Random villagers | **People** tab → **Random villager** (the die): every tap adds a new person with their own look and name | same |
| Who's that? | tap a villager or pet to see their name and home | click |
| Who's on the train? | tap a carriage to see the riders, or the engine to see who's driving. The train stops at stations, where villagers get on and off | click |
| Remove a villager / animal | **Eraser**, tap them | right-click |
| Draw fences / walls / hedges | **Fences** tab, pick a style, drag (joins are automatic) | same |
| Make a gate | **Fences** tab → **Gate**, tap a fence (tap again to close) | same |
| Remove a fence | **Eraser**, tap it | right-click |
| Rivers | **Ground** tab → **River**, drag (run it off the front edge for a waterfall) | same |
| Bridges, pier, lighthouse | **Water** tab; bridges snap across a river up to 4 cells wide | same |
| Town square pieces | **Square** tab: clock tower (its hands follow the time of day), bandstand, noticeboard, fountain, five stalls | same |
| Bunting | place two **Lamp Posts** up to ~8 m apart; flags string between them automatically | same |
| Plant crops | **Farm** tab → **Plant Wheat / Cabbage / Carrots / Sunflowers**, drag over **Tilled soil** | same |
| Grow / harvest | tap a crop to grow it a stage; tap a ripe crop to harvest (crops also grow on their own, one stage every 90 s) | click |
| Rail track and train | **Ground** tab → **Rail track**, drag a line or loop; it joins up by itself, and a little steam train appears once there are 4+ track cells | same |
| New buildings | **Buildings** tab: school, museum, train station (clock follows the time of day), cafe, ice-cream kiosk, castle tower, ruins, treehouse | same |
| Save / open towns | **Towns** (or **T**): name the town and **Save**; each slot shows a thumbnail with **Open**, **Save here** and **Delete** | same |
| Move a town to another device | **Towns → Export .town** (share menu on phones, download on desktop), then **Import** on the other device | same |
| Share a link | **Towns → Share link** copies a link with the whole town inside it; opening it loads a copy (Undo goes back) | same |
| Piece menu | press and hold a piece: **Flip**, **Copy**, **Info**, **Delete** | hold the mouse button on it |
| Copy a piece | piece menu → **Copy** | **Ctrl+D** |
| Find a piece | type in the **Search** box; **Recent** tab lists the last 8 things placed | same |
| Photo mode | **⋯ → Photo mode**; tap **✕ Exit photo mode** to leave | **H** / Esc |
| New board | **New**: pick Small / Medium / Large and Rectangle / Island (Undo brings the old town back) | same |
| Sculpt the board's shape | **Ground** tab → **Void (cut away)** removes land (edges get cliff faces); paint any ground back to fill in | same |
| Raise / lower ground | **Ground** or **Terrain** tab → **Raise ground** / **Lower ground**, drag (up to 2 levels; each stroke makes a flat plateau or terrace) | same |
| Stairs, ramps, cave | **Terrain** tab; put stairs or a ramp at the foot of a cliff so villagers can climb (2-level pieces for 2-level cliffs) | same |
| Goals mode | **⋯ → Goals mode**: villagers ask for things one at a time (the card under the toolbar; tap it to fold it), and finishing a goal unlocks more pieces, villagers, animals or the seasons. Turn it off for the full sandbox | same |
| Sound on / off | speaker button in the toolbar (sound starts after your first tap) | **M** |
| Export a picture, reduce motion, vibration, grid, tips | **⋯** menu | same (G = grid, F = fit) |
| Flip a piece | tap it, then **Flip** (shown when the piece can flip) | **R** |

**Palette** hides/shows the piece tray, **Day** cycles day/dusk/night, **Season** (or **S**)
cycles spring/summer/autumn/winter, **Weather** (or **W**) cycles auto/clear/rain/snow/fog, **People**
(or **P**) hides/shows villagers and animals, and
**⋯ → Export picture (PNG)** saves or shares a picture of your diorama.

Placing a house usually brings a villager who lives there (most often a random
newcomer with their own name); a chicken coop
brings two chickens. Villagers stroll the paths, pop into buildings, and go
home at night (a few stay out with lanterns). Ducks need water to swim on.

## Updating

This folder is generated by `build_all.py` in the parent `sprite` folder.
Re-run it after changing any art or code, then upload the new files. The offline cache
updates itself on the next visit.
