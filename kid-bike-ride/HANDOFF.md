# Kid Bike Ride: Handoff for the Next Session

**Read this whole file first, then `../MODEL_QUALITY.md` and `../CLAUDE.md`.** It captures everything from the 28 Nov 2026 session: goal, history, decisions, current state, the owner's latest feedback, and exact next steps.

---

## 1. Who / what / the bar

- **Owner:** Keval Dhol (KDIT Labs, an indie game studio in India; GitHub `kevaldhol24`). He builds games for Google Play, mostly Three.js and Godot.
- **He doesn't know Blender or any 3D software and can't install software.** All 3D processing happens in the session's cloud workspace (Blender's `bpy` installs via pip, see §7). He drives Meshy in his own Chrome.
- **Quality bar:** premium collectible-figure / AAA-stylized production quality. His exact words: *"I am not gonna be satisfied with bad or low quality. I need really top-notch production quality. I'll keep giving feedback until I think it is perfect."* Don't present anything as done that has visible defects. Check every change with close-up renders from several angles before showing him.
- **Style:** concise, direct, honest. Say plainly when something can't reach the bar and why.
- **Goal:** an original 1983 kid riding an early-80s high-rise kid's bike, in Three.js. The bike coasts at a decent speed by default; holding **W** makes the kid pedal (cranks, chain, wheels and legs all in sync). It will feed into his games (see the horror BMX game *Night Ride* in his other repo).

### Reference for detail level (not committed: third-party IP)
He shared a promo image of a **licensed collectible figure of a famous TV-show kid character** (a stylized 3D vinyl-figure render: curly hair, cap, puffer vest, holding blue BMX handlebars). It was **only a reference for detail level**: sculpted hair clumps, fabric thickness and stitching, zipper teeth, quilted puffer volume, believable hands gripping bars. **Do not copy that character's likeness.** Everything we make is original. The image isn't in this public repo because it's someone else's copyrighted product art.

---

## 2. History (what was tried and why it changed)

1. **Prototype v0** (not committed): a Three.js scene with a CC0 Kenney kid on a Poly Pizza bike. Rejected as too low quality.
2. **Procedural bike** (`../bike/`): built entirely from Three.js code (tubes, lathe, laced spokes, link chain). He liked the bike quality.
3. **Procedural kid** (`../kid/`): built from code primitives. **Rejected**: nowhere near the reference. That led to `MODEL_QUALITY.md` and the rule that code-primitive characters are prototypes only.
4. **Meshy route (current):** he can't use Blender, and no connector does 3D generation, so we use **Meshy.ai** (web, nothing to install). I drove Meshy in his Chrome via the Claude in Chrome extension.
   - **Licence:** both assets were generated on the **free plan → CC BY 4.0, attribution required** ("Models created with Meshy – CC BY 4.0"). He **upgraded to a paid plan** afterwards (about 3,022 credits) so he could download. Models made *after* the upgrade are privately owned with no attribution needed. These two stay CC BY, so regenerating the final assets now would remove the attribution requirement.
   - Meshy projects (his account): **"Original 1983 Kid Collectible Figure"** and **"Original Early 1980s Kids High Rise Bicycle"** (plus an empty "1983 High-Rise Kid Bike").
   - **Kid:** text → concept image → 3D (about 1.6M faces) → remeshed to about 41.5k faces → auto-rigged (I moved the groin marker down to the leg split) → exported as GLB with the Mixamo skeleton, rigged character, all animations, single file.
   - **Bike:** text → concept (9 credits) → 3D with Meshy 7.5, 4K PBR (30 credits) → "Split into parts" with **Add Connectors OFF** (10 credits) → GLB.
   - Prompts used are in §9.
5. **ride v1** (`index-v1.html`, `models/bike-v1.glb`): the bike regrouped in Blender, two-bone IK legs and arms. Feedback round 1 → fixes (see §4).
6. **ride v2** (`index.html`, `models/bike.glb`, **work in progress**): circle-fitted pivots, the Meshy crank replaced with a **procedural drivetrain** (chainring, arms, level rattrap pedals, chain), and a better grip bake. Feedback round 2 is **still open** (see §5).

---

## 3. Files in this folder

| Path | What |
|---|---|
| `index.html` | **v2 scene (current WIP).** Loads `models/bike.glb` + `models/kid.glb` (meshopt). Buttons: Side cam, Slow-mo, Pedal; drag to orbit, scroll to zoom |
| `index-v1.html` + `models/bike-v1.glb` | v1 scene, kept for comparison |
| `models/kid.glb` | Kid, web-ready: 2K WebP textures + meshopt, 2.0 MB (from 50.8 MB). Mixamo bones (`mixamorig:` prefix stripped at runtime), 24 bones, **no finger bones**, clips `Walking` and `Running` |
| `models/bike.glb` | v2 bike: nodes `frame`, `wheel_front`, `wheel_rear` (the Meshy crank and chain were removed; the drivetrain is procedural in `index.html`). About 2.6 MB |
| `models/pivots.json` | v2 measurements in **raw glTF units** (multiply by S = 9 for metres): hub centres and radii (circle fits), BB centre and chainring radius, grip centres, axes and radii (PCA), chain plane |
| `source/kid_meshy_raw.glb` | Untouched Meshy kid download (50.8 MB) |
| `source/bike_meshy_raw_split.glb` | Untouched Meshy bike download (87.7 MB, about 1.6M verts, 7 parts `model_part0..6`) |
| `source/bike_simplified_webp.glb` | Input to the Blender scripts: raw bike simplified (`gltf-transform simplify --ratio 0.08 --error 0.0004`), resized to 2K, WebP |
| `pipeline/bl_rebuild2.py` | **v2 Blender rebuild** (see §6) |
| `pipeline/bl_rebuild.py` | v1 Blender rebuild |
| `pipeline/bl_parts.py` | Renders each part in a flat colour (Cycles emission; Workbench and EEVEE need GL, which the workspace lacks) |
| `pipeline/bl_tex.py` | Textured close-up render of chosen objects (`args: glb objs cx cz size out yaw`) |
| `pipeline/bl_centers.py`, `bl_pts.py`, `bl_pieces.py`, `bl_frag.py`, `bl_inspect.py` | Measurement and debug helpers |
| `pipeline/shot_scene.py` | Playwright screenshot harness for the Three.js scene (see §7) |
| `feedback/round1-front-view.png` | **His round-1 feedback** (marked) |
| `feedback/round2-side-view-marked.png` | **His round-2 feedback** (purple boxes): **open issues** |
| `wip-renders/` | My debug renders: `v2_side`/`v2_front` = current state; `m_all` = chainring/crank close-up; `n_tex` = frame near the BB after removing the crank (shows leftover fragments) |

---

## 4. Round-1 feedback (front view): fixed in v1

![round 1](feedback/round1-front-view.png)

- **Chest jacket crumpled:** I had left and right swapped (the kid faces −X, so **his left is +Z**). The arms crossed to the opposite grips. Fixed.
- **Hands flat and palms up:** fixed by baking a closed grip into the hand mesh (no finger bones) and orienting the hand palm-down.
- **Feet not on the pedals:** the same left/right swap, plus the crank spinning about the wrong point (meshopt quantization re-centres each node on its bounding box, so moving parts now hang on pivot groups at measured hubs).

---

## 5. Round-2 feedback (side view): OPEN, start here

![round 2](feedback/round2-side-view-marked.png)

His words: *"Rotating wheels or pedal disks are not rotating from the center point, so they are wobbly. I have marked issues. Feet are not on the pedals; in fact the pedals are not in the right Z position, check it. Hands are merged with the handle."*

The marked boxes, one by one:

| # | Box | Problem | Status in v2 / what to do |
|---|---|---|---|
| A | Front hub | Wheel wobbles, not spinning around its true centre | v2 fits a circle to the tyre's outer ring (`wheel_center` in `bl_rebuild2.py`). **Verify:** spin the wheel in Slow-mo and check the tyre outline stays fixed relative to the fork in a side close-up. If it still wobbles, the Meshy wheel itself may not be round, so fit the rim/hub too and compare centres; worst case, rebuild the wheel procedurally (the `../bike/` code makes perfect wheels) and keep only Meshy's textures/tyre look |
| B | Chainring and crank area (large box) | Chainring wobbles; **feet not on the pedals; pedals at the wrong Z** (lateral) | v2 removed the Meshy crank and builds a **procedural** chainring, arms and **level rattrap pedals** (`buildDrive()` in `index.html`). **Verify:** front close-up showing each sole flat on its pedal at the right Z; pedal spindles must stick out from the crank arms, clear of the frame and chainstays. Feet: `twoBone` targets the ankle above the pedal; the foot bone also needs orienting so the sole is parallel to the pedal (not done yet) |
| C | Both grips | **Hands merged into the handlebar**: the fingers intersect the grip | v2 sizes the curl from the measured grip radius (`CR`, `palm` in `HANDS`) and aligns to the grip axis (PCA). **Still not right**: the curl is a cylinder bend of a flat hand mesh and the fingers clip. The real fix: give the rig **finger bones**. Options: (1) re-rig the kid in Blender here: add finger bones to the Mixamo skeleton, auto-weight just the hand region, pose a real fist; (2) a hand-made "grip" shape key on the hand; (3) ask Meshy for a re-rig with fingers, if Meshy supports it now. Verify with macro renders from 4 angles: no finger may enter the grip, the thumb wraps under |
| D | Headlamp under the bars | Marked: check intersection or a floating piece | Inspect the lamp: it may intersect the crossbar or be partly in the wrong part after the bar straightening (bars rotated 28° about the steering axis; the lamp moved with them) |
| E | Small piece on the ground ahead of the front wheel | **A stray fragment** detached from the mesh | Likely a leftover from the split (a kickstand or fork fragment, or a bit that ended up in the wrong group). Find it with connected-component analysis on `frame` / `wheel_front` and delete it or reattach it |

Also from my own v2 inspection (`wip-renders/n_tex.png`):
- **Jagged leftover fragments at the bottom bracket** after removing the Meshy crank (spiky shards and a floating sliver above the BB). Clean these off `frame` and add a proper BB shell / cups.
- The chain is procedural now. Check that it sits on the chainring teeth and the rear cog; Meshy's cog stays part of `wheel_rear`.

**Before showing him anything:** render side, front, back, three-quarter, and macro close-ups of the hands, pedals/feet, hubs and BB. Check for intersections, floating bits and wobble (Slow-mo). Fix everything you can see first.

---

## 6. Technical notes (hard-won, don't relearn)

- **Coordinates:** the bike faces **−X** in glTF; up is +Y; **the kid's left is +Z** once rotated to face −X (`kid.rotation.y = -π/2`). Blender → glTF is `(x, y, z)_blender → (x, z, −y)_gltf`.
- **Scale:** raw bike units × **S = 9** gives a 16" kid's bike. The kid is 1.45 m tall but his **legs are only 0.41 m** (stylized), so a 20" bike (S = 11.1) puts the pedals out of reach. Seat point (raw) `(0.019, 0.0645, 0)`; hips are placed at `seat + (−0.045, 0.012, 0)` m.
- **Meshy split problems** (raw parts): `part0` = front wheel + fork; `part4` = crank + one pedal + chain; `part5` = frame + seat + sissy bar + the other pedal; `part1` = bars + lamp (rotated about 28° about the steering axis); `part6` = rear wheel; `part2`/`part3` = tiny bits. `bl_rebuild2.py` regroups these by position (connected components are useless: thousands of fragments).
- **Blender export split the vertices** (custom normals): clear custom split normals, remove doubles, shade smooth, then decimate (wheels 0.35, frame 0.6). Export with `export_image_format='WEBP'`.
- **Meshopt quantization** re-centres nodes and puts a scale on them. So pivots must be added in three.js (`pivot()` in `index.html`), and for the skinned kid, positions are not in metres. Do hand edits in **bone-local space** (`boneInverses[h] · bindMatrix · v`); Mixamo bones are in **cm** (armature scale 0.01), so divide metres by the hand's world scale.
- **IK:** analytic two-bone with a pole vector, aiming bones by applying world-space rotations (`aim()` / `setWorldQ()`). Legs: pole forward-up. Arms: pole out-down.
- **Skin weights:** fingers are 100% on the hand bone. The baked curl wraps vertices past the knuckle line (≈ 0.5 × hand length) around a cylinder.

---

## 7. Environment and tools (cloud workspace)

- **Blender:** `pip install --break-system-packages bpy` (Blender 5.x as a Python module). Run scripts as `python3 script.py args`. Rendering: **Cycles CPU only** (no GPU; Workbench/EEVEE fail without GL).
- **glTF tooling:** `npm i @gltf-transform/cli@4`, then `npx gltf-transform optimize|simplify|resize|webp|meshopt|inspect`.
- **Scene screenshots:** serve the folder (`python3 -m http.server 8768`), point the import map at local `node_modules/three` (`npm i three@0.170.0`), then `python3 pipeline/shot_scene.py out '[["name","js-to-eval",holdW_or_ms]]'` using Chrome + SwiftShader. `window.__view(yaw, pitch, radius)` positions the camera.
- **Network:** the workspace **can't reach meshy.ai** (allowlist). Assets come in by Keval downloading from Meshy and attaching the files to chat. Driving Meshy: **Claude in Chrome** (his real Chrome, already signed in). The cloud browser hits a Cloudflare check.
- **Publishing:** the Claude artifact can't serve `.glb`, so the published page inlines both GLBs as base64 in a `models.js` module (`export const BIKE/KID`). The repo version loads the `.glb` files directly.

---

## 8. Next steps (in order)

1. Reproduce v2: run `index.html`, take the renders from §5 and confirm each open item.
2. **Pivots / wobble (A, B):** verify the circle fits; if Meshy's wheels aren't round, rebuild the wheels procedurally.
3. **Pedals and feet (B):** procedural level pedals at the correct Z; orient the foot bone so the sole is flat on the pedal; clean the BB fragments; add a BB shell.
4. **Hands (C):** add finger bones in Blender and pose a real grip, or use a shape key. No intersections.
5. **Lamp (D) and stray fragment (E):** inspect and fix.
6. **Mobile budget:** the bike is about 190k tris versus the 80k budget in `MODEL_QUALITY.md`. Make LODs or retopo before it goes into a Play game.
7. Optional: regenerate the final assets on the paid plan to drop the CC BY attribution.
8. Republish the artifact, update this file and the README, commit.

---

## 9. Meshy prompts used

**Kid:**
> Original 1983 kid, age 12, stylized collectible-figure quality. A messy chestnut-brown wavy mop of hair with sculpted clumps; big warm hazel eyes, freckles, a slightly gap-toothed grin; round wire glasses. A teal-and-mustard colour-block windbreaker with piping and a chunky zipper, a grey striped tee underneath, rolled cuffed jeans, scuffed red high-top sneakers, a canvas backpack with patches and enamel pins, and a digital wristwatch. T-pose, full body, clean PBR materials.

**Bike:**
> Original early-1980s kid's high-rise bicycle, stylized collectible-figure quality, same art style as a Pixar-like toy figure. 20-inch wheels, real-world scale (about 1.0 m wheelbase) to fit a 1.45 m tall 12-year-old rider. Candy-apple red glossy steel frame with a curved top tube, chrome high-rise handlebars with crossbar and black ribbed grips, a black sparkle-vinyl banana seat with white piping, a tall chrome sissy bar, chrome fork, 36-spoke chrome wheels with tan-sidewall knobby tyres, chainring and chain, metal cage pedals with amber reflectors, a red rear reflector, a folded kickstand and a small round chrome headlamp on the bars. Clean bevelled edges, no brand logos or text. Upright, side-on, isolated on plain background, clean PBR materials. If possible, keep the wheels, crank and handlebars as separate parts.

**Credits:** Models created with Meshy – CC BY 4.0.
