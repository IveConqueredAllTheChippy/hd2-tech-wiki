---
title: "Effect materials"
description: "Smoke, fire and glows: when the colour is in the effect, and when it is in the material."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/smoke.svg
sources:
  - "Read from the base shaders and the effects of build 2026-12-10"
  - "76 effects drawn in our own viewer. Not compared side by side with the game"
---
# Effect materials

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Effect materials**{ .infobox-title }

![](../assets/icons/smoke.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A [particle effect](../formats/particles.md) says where the particles are. Its materials say what they look like. The first question is always where the colour lives.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Where the colour is

| Effect | Colour comes from |
|---|---|
| Glows, sparks, liquids, tracers, lights, models | The colour track in the effect file |
| Smoke and explosions | The material and a small ramp texture |

For smoke and explosions the three colour numbers in the effect are **data**: red = heat, green = share of the second colour, blue = brightness. This holds for `master_smoke_frameblend`, `master_explosion_frameblend` and `master_explosion_frameblend_mv`, unless the material sets `use_particle_color` to 1. It also holds for any material that sets `particle_color` or `use_particle_color` to 0.

There the real colours are `smoke_color`, `color_tint` and `emissive_mult`, plus a ramp called `lut_emissive`, `color_lut` or `gradient_map`, mostly 128 × 1 pixels.

## Smoke

`ded20067e81bfc4f` (182), `b88ddc33f146169f` (110), `27ce460c446378f0` (55), `5ff67fb45152be81` (45)

- `texture_rgba_map`: red and green are the normal, blue is light and shade, alpha is thickness.
- It is a sheet of frames. The frame is life ^ `lifetime_exponent` × the number of frames, and neighbours are blended.
- Opacity = alpha ^ `alpha_exp` × `alpha_mult`.
- Colour = `smoke_color`, moving to `smoke_color_secondary` where the smoke is thick.
- Glowing kinds read `lut_emissive` as a heat ramp.

## Glows

`7ed43ec819a9da83` (77), `fb1830299604fb59` (45), `0277cb1a8cd00773` (36), `47fca629906e36ea` (34), `ebdf5b983592c10a` (22): a picture × colour × `intensity`, fading out near surfaces. In Blender, mix Emission and Transparent by the alpha.

`aae6d28d0f5fbc03` (59) has no picture at all. It draws a soft box or ellipse from numbers.

## Projected decals

`3d6366f721edd623` (57), `bb44ea174c658f52` (22), `4fefbf76aca7496b` (16): a box that throws `color_map` along its own Y axis.

## Traps

- **Opacity place:** `b_is_alpha` = 0 means opacity is in alpha. Otherwise it is in blue.
- **Sheet size:** `rows_and_columns`, `columns_and_rows` and `Frames` all give columns first, whatever the name says. `rows_columns` and the liquids' `frames` give rows first.
- **`subtract_alpha`** eats the picture away from its thin parts instead of fading it.
- Base shaders whose name ends in `_screen` stick to the player's view.

## Recolouring an effect

Every current effect can be changed in place without changing its size. Materials and ramps are shared, so give your copies new names and point the effect at them. Otherwise other effects change too. This works on the files. It has not been tried in the game yet.

<!-- page-foot:start -->
## Sources

1. Read from the base shaders and the effects of build 2026-12-10
2. 76 effects drawn in our own viewer. Not compared side by side with the game

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · **Effect materials** · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
