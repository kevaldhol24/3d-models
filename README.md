# 3D Models

> **Quality bar:** every model must meet [`MODEL_QUALITY.md`](MODEL_QUALITY.md). The current `bike/` and `kid/` folders are code-built **prototypes** and don't yet meet it; the kid in particular is a placeholder.

These models are built entirely in code with Three.js. There are no external model files: every mesh is generated at runtime from curves, lathes, lofts and extrusions.

| Model | Folder | What it is |
|---|---|---|
| 1983 High-Rise Bike | [`bike/`](bike/) | An early-80s kid's bike: candy-paint frame, chrome high-rise bars, sparkle banana seat, sissy bar, 36-spoke wheels with knobby skinwall tyres, a link-by-link animated chain, metal-cage pedals, and a working headlamp. |
| **Kid Bike Ride** | [`kid-bike-ride/`](kid-bike-ride/) | Meshy-generated kid and bike (CC BY 4.0), cleaned up and wired into a ride scene with IK pedalling. Work in progress, see [`kid-bike-ride/HANDOFF.md`](kid-bike-ride/HANDOFF.md). |
| 1983 Kid | [`kid/`](kid/) | An original stylized 80s kid: shaped head, eyes with iris and cornea, blinking lids, swept hair strands, glasses, a colour-block windbreaker, jeans, high-top sneakers and a backpack. He's on a simple joint rig with idle breathing, gaze tracking and a wave. |

## Run

Each folder is a single self-contained `index.html`. Three.js 0.170 loads from the jsDelivr CDN through an import map.

```bash
npx serve .        # or: python3 -m http.server
# open http://localhost:3000/bike/ or /kid/
```

## Controls

- **Both:** drag to orbit, scroll to zoom. Turntable and Night toggles.
- **Bike:** hold `W` (or the Pedal button) to pedal; the cranks, chain, sprockets and wheels are linked. Six paint presets and a headlamp toggle.
- **Kid:** Wave, Backpack toggle, and four jacket colourways. His eyes follow the camera.

## Rig notes (kid)

The joints are plain `THREE.Group`s: `hips → spine → neck → head`, `spine → sh.{L,R} → el.{L,R} → wr.{L,R}`, `hips → hp.{L,R} → kn.{L,R} → an.{L,R}`. He faces +Z and stands about 1.5 m tall. The bike uses metres too, with +X forward, so the two share a scale for a riding pose.

## Previews

| Bike | Kid |
|---|---|
| ![bike](bike/preview.png) | ![kid](kid/preview.png) |
| ![bike night](bike/preview-night.png) | ![kid night](kid/preview-night.png) |
