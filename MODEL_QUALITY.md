# Model Quality Standard

**Every model in this repo must hit this bar.** Whenever a model is requested, this file is the spec.

**Target tier:** premium collectible-figure / AAA stylized character quality. Think sculpted vinyl collectibles or a modern stylized game hero, studied up close in a product render. If it would look out of place next to a licensed collectible figure, it isn't done.

> Code-only primitive builds (spheres, tubes, lathes stitched together) are **not** acceptable for characters. They are fine for quick prototypes and blockouts only, and must be labelled as such.

---

## 1. Form and anatomy (characters)

- Stylized but believable proportions; the silhouette has to read clearly from every angle.
- **Face:** sculpted planes (brow, cheekbones, nasolabial folds, chin, jaw); eyelids with thickness and a crease; tear ducts; lips with volume and a defined corner; nostrils with depth; ears with full cartilage detail.
- **Eyes:** separate eyeball with an iris that has real depth, a pupil, a wet cornea layer that catches a highlight, and a lid line that casts a shadow.
- **Hands:** knuckles, finger pads, nails, tendons on the back of the hand, and natural curl in a relaxed pose.
- **Expression:** the face carries emotion (worry, joy, surprise). A neutral mannequin face is a fail.

## 2. Hair

- Sculpted in clumps with primary, secondary and tertiary strands: big shapes, then sub-clumps, then a few stray strands.
- Curls and waves follow a clear flow; the hair has volume and casts self-shadow.
- No visible scalp gaps, no flat "feather" cards, no uniform noise.

## 3. Clothing and fabric

- Every garment has **real thickness** (visible edges at hems, cuffs and openings).
- **Folds driven by the pose and gravity:** compression folds at elbows and knees, drape on hoods, tension lines at straps.
- Fabric-specific surface detail:
  - quilted / puffer: stitched channels with puffed volume between them
  - hoodies / knit: rib cuffs and a soft, heavy drape
  - denim: twill texture, seams with double stitching, slightly worn edges
  - nylon: subtle sheen, crinkle
- **Construction details:** seams, topstitching, piping, a zipper with modelled teeth and a pull tab, pockets with welts, patches and pins, drawstrings with aglets.
- Layering reads clearly: an undershirt under a hoodie under a vest, each with its own edge.

## 4. Props and accessories

- Straps with buckles, adjusters and stitched edges; bags with panels, zips and visible fabric thickness.
- Hard-surface props (bikes, gadgets): bevelled edges everywhere, no razor-sharp CG edges, correct mechanical construction (welds, bolts, cable routing).

## 5. Materials and texturing

- PBR set per material: base colour, normal, roughness, AO, plus metalness where needed.
- High-poly detail is **baked** into normal and AO maps for the game mesh.
- Skin uses subsurface scattering (or an approximation), with subtle colour variation (cheeks, nose and ears warmer) and pore/roughness breakup up close.
- Each material reads differently under the same light: plastic vs nylon vs cotton vs denim vs metal vs rubber.
- Textures at 2K–4K for hero assets; consistent texel density; no stretching or visible seams.

## 6. Topology, rig, delivery

| Item | Requirement |
|---|---|
| Sculpt | High-poly master (millions of polys is fine) kept as the source |
| Game mesh | Hero character for web/mobile: 30k–80k triangles; props 2k–20k; LOD1/LOD2 for game use |
| Topology | Clean quads, edge loops around eyes, mouth and joints for deformation |
| UVs | Non-overlapping, packed, with seams hidden |
| Rig | Humanoid skeleton with Mixamo-compatible bone names; clean skin weights (no candy-wrapping at wrists or shoulders) |
| Face | Blendshapes: blink L/R, smile, frown, jaw open, brows up/down, basic visemes |
| Format | `.glb` (glTF 2.0), Meshopt or Draco compression, KTX2 textures |
| Preview | Three.js viewer (`index.html`) with studio lighting, orbit controls and animation toggles |

## 7. Pipeline

1. **Concept:** an original front/side/back turnaround (T- or A-pose) plus a hero pose sketch.
2. **Base mesh:** blockout in Blender, **or** an AI image-to-3D base (Meshy, Tripo, Rodin, Hunyuan3D) generated from the original concept sheet.
3. **Sculpt:** Blender sculpt or ZBrush for face, hair clumps, folds and stitching.
4. **Retopology and UVs:** game mesh.
5. **Bake:** normal and AO from the sculpt.
6. **Texture:** Substance Painter or Blender.
7. **Rig and skin:** Rigify/Mixamo, plus face blendshapes.
8. **Export** a GLB and wire it into a Three.js viewer in this repo.

AI generators are acceptable for **step 2 only**. Their raw output needs cleanup, retopology and texture passes before it meets this standard.

## 8. Acceptance checklist

- [ ] Silhouette reads from front, side, back and three-quarter views
- [ ] Face holds up in a close-up render (eyes, lids, lips, ears)
- [ ] Hair has clumped, layered volume with no scalp gaps
- [ ] Every garment has thickness, seams and pose-driven folds
- [ ] Each material is distinguishable under neutral studio light
- [ ] Mesh is within its triangle budget; textures are compressed
- [ ] Rig deforms cleanly at shoulders, elbows, wrists, hips and knees
- [ ] Viewer loads without console errors on desktop and mobile

## 9. IP rule

All designs are **original**. Reference images set the *quality bar* (detail, finish, materials), never the *likeness*. Do not recreate existing characters, actors, logos or branded products.
