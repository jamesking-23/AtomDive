# Poster pipeline (sales posters v3)

1. `sites/` holds five fictional sample websites: Ember & Salt (restaurant), Lumière (salon), Hillside Academy (school), Kira Bay (hotel) and duka.fresh (shop). Each has a desktop page and an `-m` mobile page. Run `node shot.js` (needs Playwright) to write `out/*.png` screenshots at 1440×900 @1.5 and 390×844 @3.
2. `blender/studio.py` builds procedural laptops and phones in Blender (`pip install bpy`, Python 3.13) and renders each shot in `shots.json` with Cycles. Output is a transparent PNG with a shadow catcher. Set `TEX` in `studio.py` to the screenshot folder. Run it as `python studio.py shots.json [NAME...]`.
3. Trim the renders, save them as WebP and upload them to the canvas artifact. Map them to their blob ids in `gen/blobs3d.json`.
4. `gen/art.py` writes the 12 1080×1350 poster pages (`project/*.dc.html`) for the canvas, using `gen/wrapA.sh`.
