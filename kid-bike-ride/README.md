# Kid Bike Ride

> **Work in progress. Start with [`HANDOFF.md`](HANDOFF.md)**: full history, the owner's feedback (`feedback/`), open issues and next steps. `index.html` is v2 (WIP); `index-v1.html` is the previous version.

An original 1983 kid riding an early-80s high-rise bike, built with Three.js. The bike coasts on its own; hold **W** (or the Pedal button) to pedal.

| File | What it is |
|---|---|
| `models/kid.glb` | Meshy character, remeshed to ~41.5k faces and auto-rigged (Mixamo skeleton, Walking and Running clips). Textures are 2K WebP and the mesh is meshopt-compressed (2 MB, down from 50.8 MB) |
| `models/bike.glb` | Meshy bike, split by Meshy and then regrouped in Blender into `frame`, `wheel_front`, `wheel_rear` and `crank` (chainring plus both pedals), each pivoted at its own hub or bottom bracket. Handlebars straightened 28°, about 191k triangles (2.7 MB, down from 87.7 MB) |
| `index.html` | Ride scene. Two-bone IK puts the kid's feet on the pedals and his hands on the grips every frame; the wheels and crank (on pivots at their real hubs) are linked to speed. The rig has no finger bones, so a closed grip is baked into the hand mesh at load: finger vertices past the knuckle line wrap around a 17 mm cylinder |

**Scale:** the bike is shown at ×9 (16" kid's bike). The character's stylized legs are only 0.41 m long, so a 20" bike puts the pedals out of reach.

**Known gaps against `MODEL_QUALITY.md`:**
- The pedals turn with the crank rather than staying level.
- The grip is baked into the mesh, so the fingers are curled in any other pose too. For walking or other clips, load the kid without `curlHands`.
- The bike is ~191k tris, above the 80k mobile budget. It needs a manual retopo or LODs for a mobile game.
- AI meshes show small surface artefacts up close.

**Credits:** Models created with Meshy – CC BY 4.0 (generated on the free plan, so attribution is required).
