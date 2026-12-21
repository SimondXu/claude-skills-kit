---
name: threejs-realism
description: "Build or critique realistic, interactive Three.js scenes using actual rendered views, physically plausible scale, material response, contact, lighting and camera evidence. Use for 3D visual work, not ordinary page layout."
---

# Three.js realism

Respect the requested art direction. For critique alone, return findings without editing. Determine the supported renderer, asset rules, browser, drawing buffer and viewing distance from the project. Preserve documented interaction, labels and framing constraints.

## Find the source of the miniature effect

1. Establish a reference view at the intended viewport and pixel ratio. Save a clean baseline if authorized. Inspect one working-distance view, one grazing close-up of a contact or joint, and one moving view. Choose comparable camera poses and settled states for subsequent checks.
2. Use a familiar object with known dimensions to check world scale, eye height, lens, repetition and clearance. Verify local axes, parent transforms and pivot locations before changing materials. Align the visible mesh to the contact geometry.
3. Rank up to three visible defects by impact. For each, identify the frame, region, symptom and a discriminating experiment. If the renderer cannot run, label the review static and specify the missing capture.

| Symptom | First experiment | Look for |
| --- | --- | --- |
| Toy-like subject | Compare silhouette and familiar scale cues at a plausible eye height, varying camera distance and field of view together | Correct perspective with readable foreground and depth |
| Floating equipment | Inspect side and low views through a movement cycle, then isolate contact shadows | Stable actual ground contact and a shadow that stays attached |
| Flat or plastic surfaces | Rotate the view across a broad light source, isolate environment response and roughness | Moving highlights on coated surfaces and broader response on rough ones |
| Black, washed out or glowing materials | Check renderer version, color texture interpretation, data maps, exposure and output conversion | Consistent midtones and a single display conversion |
| Sliding detail or ghost trails | Move one assembly at a time and stop, then change viewpoint | Local details follow their parent and settled samples reset after motion |

## Make the smallest visible improvement

- Fix silhouette, thickness, bevels, seams, hinges and support points before adding surface noise. Use wear only at credible contact areas. Reuse meshes or instances for repeated objects when it helps.
- Separate painted surfaces from exposed metal, glass, rubber and porous surfaces. Keep roughness and normal maps in data space. Verify local asset provenance. Avoid unapproved downloads and runtime network dependencies.
- Establish motivated key light, fill and reflection sources. Inspect shadow coverage, bias and map density at relevant distances. Preserve sight lines and readable controls. Keep post-processing subordinate to task visibility.
- Check motion as well as stills. Test clipping, occlusion, texture shimmer and contact through a meaningful action. Compare moving and resting render cost with the same camera path when performance matters. A recorded video's frame rate does not measure runtime frame rate.

Repeat the matched captures after an authorized edit. Report evidence paths, the visible difference, any trade-off, and which perspectives or hardware remain untested.
