---
title: "Light, exposure and the frame"
description: "The order in which a picture is built, and the formulas for lamps, brightness and colour."
type: concept
confidence: partly
builds: "2023-08"
verified: 2026-12-31
picture: icons/orbital-laser.svg
sources:
  - "Read from the renderer setup, shaders and code of the August 2023 build, in our own words"
  - "Not checked on a current build, and not compared with a screenshot"
---
# Light, exposure and the frame

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Light, exposure and the frame**{ .infobox-title }

![](../assets/icons/orbital-laser.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2023-08 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

If your render has the right materials and still looks wrong, it is the light. These are the game's own steps and formulas, for anybody who builds a viewer or a Blender scene.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "August 2023 only"
    Everything here was read in one old build. The recipe may have changed since.

## The order of a frame

1. Get ready: bending plants, wind, the sun, far shadows, fog volumes, water ripples.
2. Shadows: four slices for the sun, then lamps. Light lists for each part of the screen, and the fog grid.
3. Depth, then the **G-buffer**: four surface pictures plus glow. Decals go on top.
4. Ambient occlusion, bounce light, screen reflections.
5. **One full-screen lighting pass** for the sun, lamps, ambient light, reflections, glow and the look of water.
6. Clouds, sky, planet, then air and [fog](fog-and-water.md).
7. See-through things, distortion, flares, motion blur, depth of field, bloom.
8. Last: anti-aliasing over time, exposure, bloom, vignette, grading, tone curve.

## Lamps

The strength of a lamp is its **total** light. With r = start and R = end of the falloff in metres, A = the full angle of a spot:

```text
point, tube:  I = colour × strength / (4π (1 + r)²)
spot:         I = colour × strength / (2π (1 - cos A) (1 + r)²)
```

Falloff at distance d, with N·L = how much the surface faces the lamp:

```text
near   = clamp((r + |N·L|)(1 + r) / (d² + 1 + 0.1 R), 0..1)
x      = max(d - r, 0) / (R - r)
window = (1 - min(x⁴, 1))²
light  = I × near × window
```

So it is **not** plain 1/d². The "+ 1 + 0.1 R" flattens it close to the lamp, and the window brings it to exactly zero at R.

- **Spot edge:** c = clamp((cos t - cos(A/2)) / (1 - cos(A/2)), 0..1), then × min(10c, 1), then × a light profile picture.
- **The angle slip.** Strength uses the full angle, the edge uses half of it. Wide spots are dimmer than their number says. Probably a mistake, but copy it if you want the same picture.
- **Tubes** shine as a line, not a point.
- **Fade with camera distance:** (1 - s)², where s runs from 0 to 1 over the last stretch before the lamp switches off.

## Surfaces

| Part | How |
|---|---|
| Diffuse | Disney (Burley) |
| Highlight | GGX, roughness never below 0.045 |
| Clear coat | A second highlight with 4 % reflection |
| Reflection of non-metals | Stored value × 0.08 |
| Glow | Stored as e / (1 + e), then × 10 |
| Ambient | A small cube for soft light, a second one for reflections, plus screen reflections |

The sun has a size, so its highlight is wider than that of a point.

## Exposure

- The picture's brightness is sorted into 256 steps on a logarithmic scale. The goal lies between the average and the middle value.
- The exposure moves toward it with one speed up and another down, inside limits that come from the brightness of the sky.
- **Bloom** takes what lies above a threshold, blurs it at 1/4, 1/16, 1/64 and 1/256 of the size, stretches it sideways and mixes the levels.

## Tone curve

It is the **standard ACES film curve**, with grading before it in ACES colours. On a normal screen it uses ACES' own cinema output with 48 nits, a slight correction for a dim room, and a **plain 2.2 power** at the end, not the sRGB curve.

Order of grading: exposure, contrast around 0.18, white balance, channel mixer, shadows, midtones and highlights, hue, saturation.

## Shadows

| Thing | Value |
|---|---|
| Sun slices | 0 to 8, 8 to 19, 19 to 56 and 56 to 80 m |
| Size of a slice | 1024 × 1024 |
| Beyond 80 m | One 512 × 512 map over 40 km, plus cloud shadows |
| Lamps | 128 to 512 pixels each. At most 4 cast a shadow by default |

## In Blender

- Use an ACES 1.x view with a 2.2 power, not Filmic or AgX.
- Blender's lamps have no start radius and no window. Match the brightness at one distance you care about, or build the falloff with nodes.
- Add bloom from bright areas only.

## Not known

- The same for a current build.
- Which of the shadow filters each quality setting uses.

<!-- page-foot:start -->
## Sources

1. Read from the renderer setup, shaders and code of the August 2023 build, in our own words
2. Not checked on a current build, and not compared with a screenshot

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · **Light, exposure and the frame** · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
