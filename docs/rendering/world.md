---
title: "Rocks, plants and ground"
description: "How the world is textured: sides of a box, plant normals, ground layers and the planet tint."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: pictures/background.jpg
sources:
  - "Read from the base shaders of build 2026-12-10, in our own words"
  - "Rocks (steps 1 to 5 and 7) and the main plant shader: run next to the game's shader, 9 cases, largest difference 0.00001"
  - "Ground, scenery, props and enemies: read only, not run"
---
# Rocks, plants and ground

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Rocks, plants and ground**{ .infobox-title }

![](../assets/pictures/background.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Most of a planet's surface uses a few base shaders. This page says which texture goes where and how they combine. Numbers in brackets are how many materials use that shader.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! warning "Why exported rocks and plants look grey"
    Their final colour comes from the planet. `grading_group_id` picks a **planet tint**, a colour matrix that the planet fills in while the game runs. It is not in the material. In Blender, add a hue and value control instead.

In the formulas, `sat` keeps a number between 0 and 1.

## Rocks, cliffs and buildings

`5a5677966cb2bc29` (560), `54ce16582dcaed5c` (104, adds glow), `ce26b2eb7900a51a` (96)

| Texture | Placed by | Holds |
|---|---|---|
| `base_normal_ao_dirt` | Mesh UV | Red, green: normal. Blue: ambient occlusion. Alpha: dirt |
| `detail_mask_` | Mesh UV | Red, green: amount of fine layers 1 and 2 |
| `triplanar_detail_albedo`, 3 layers | Object position | RGB: colour. Alpha: height |
| `triplanar_detail_data`, 3 layers | Object position | Red, green: normal. Blue: ambient occlusion. Alpha: roughness |

1. **Pick a side.** Use the box side the surface faces most, with a hard switch and no blending. X side: UV = (z, y). Y side: (z, x). Z side: (x, y). In metres, Z up, times `triplanar_detail_tiler_0`, `_1` and `_2`.
2. **Stack the layers by height.** With mask m: `s = 4m³ - 6m² + 4m`, `k = sat(1.5 × (2s - 2 + h1 - h0) + 0.5)`. For layer 2, the height below is `h0 + m × (h1 - h0)`, with m from the first mask.
3. Multiply the colour by `albedo_intensity`.
4. **Dirt** is the strongest of four: the dirt mask, the holes in the fine and in the base occlusion, and a ramp by height. It mixes toward `dirt_color` to the power 2.2, and toward `dirt_roughness`.
5. Multiply by a mix from `bottom_color_tint` to `top_color_tint`, by `sat(height / up_fade_distance) ^ up_fade_curve`.
6. Planet tint, then the planet's snow or sand.
7. Occlusion is base × fine, each with its own strength. The fine normal is added straight on the object's axes.

**Rocks are never metal.** The shader always writes "no metal". `material_wetness` goes to the specular level, where 0.5 is ordinary. The golden veins of some bug rocks are in the picture. The scenery on the horizon does the same. In 38 more shaders we only searched for the wetness, and it goes to the specular level there too.

The snow version of a rock is probably used only on planets with arctic cover. Otherwise it is moss.

## Wall and platform kits

`98f5b0b542f2f356` has no texture layout of its own. The kit parts are drawn as concrete that is laid on in world space, so the pattern runs on from one part to the next.

## Plants

`49a661628044c9bc` (284), `4f52682e0bb9ecc0` (76), `6a87761102399672` (50), `be9c3eff15f8a39c` (27, adds glow), `1d977ed38bef17c6` (15), and `8e821845fa7135ae` (78) for flat cards far away

| Texture | Holds |
|---|---|
| `tex0` | RGB: colour. Alpha: cut-out |
| `tex1` | Red, green: normal, packed differently, see below |
| `tex2` | Red: specular. Green: roughness. Blue: ambient occlusion. Alpha: how much light passes through |

**The normal map is turned by 45 degrees.** With `a = 2 × RG - 1`: x = (a.r + a.g) / 2, y = (a.r - a.g) / 2, z = 1 - |x| - |y|, then normalise. Loaded as an ordinary normal map, every leaf leans the wrong way.

Where no light passes through (alpha of `tex2` is 0) the surface is wood, and it uses its own planet tint, `grading_group_id_trunk`.

## Ground

- The 1,880 terrain materials on `972691f0d6cab16b` hold **no colours**. Each point names up to 3 of 32 layers with weights. How the numbers are packed is on [Renderer setup](../formats/renderer-setup.md#how-the-ground-picks-its-layers).
- The 350 materials on `fb8c5ec0882a9c43` are **one ground layer** each, and those are the useful ones. `albedo_blend_tex`: colour, and height in alpha. `nar_tex`: normal, occlusion, roughness. `displacement_tex`: blue and alpha are amounts of planet tint.
- A layer repeats every **5.33 m**. To hide that, the ground is cut into patches by a smooth noise, and each patch turns the picture differently.

## Mountains on the horizon

`0ecdd1942ca919f8` (69) also textures from the sides, but blended: rock, then ground, then a fine layer. `6cb27627a9d3f55e` (23) are flat cards with baked pictures. Use the real model instead.

## More props

These add to [Prop materials](props.md).

| Shader | Recipe |
|---|---|
| `7712ee7808e0ec50` (44) | `mra`: red metallic, green roughness, blue occlusion |
| `e2cc05a4988b951d` (49) | Concrete and tiles: 5 layers. Red, green, blue and alpha of `mask` put on layers 1 to 4 |
| `a7f433e6b7310e9f` (30) | No textures: mixes from `color_base` to `color_rim` toward the edge |
| `12f527bf409108d4` (21) | Two-sided, cut out below 0.4. `mra` red is light passing through |
| `2f8279894fea04c5` (21) | A dirty screen. The picture is added in the glow pass |
| `91a22239f138be0f` (17) | Alpha of `metallic_intensity_map` says how much of the object's own colour is used |
| `b3567213c20d45f7` (17) | A worn sticker: blue of `normal_opacity`, minus `wear` |
| `003d470b90c839f0` (16) | `grayscale` picks the column in `Lut_Texture` |
| `821c885a4b6c2081` (15) | Colour × `color_tint` × a value that grows toward the edge |
| `56a6752fe9ef48db` (14) | Cloth and flags, with their own `backside_color` |

## Enemies

- `54ae9ce1a8fafe8b` (26), Illuminate skin: `clearcoat_roughness_ao_spec` holds clear coat, roughness, occlusion and specular in that order. Alpha of `albedo_iridescence` is the strength of the rainbow sheen.
- `e8c000d39f88c573` (15), eyes: alpha of the base picture marks the iris, which is multiplied by `eye_lut`.
- `816ad0c293a4dbbb` (65), `43865ef50d88395e` (22) and `fb0fbac67bc4afa3` (16) use the armour [colour tables](colour-tables.md), with tiled damage and no camo.

## Not known

- Whether the rocks' colour pictures count as linear. The rock shader reads as if they did. The ground shader converts the same pictures itself, which speaks against it. One screenshot of a mossy rock, or of the bug rock `m_bug_rock_medium_01`, would settle it.
- The planet tints themselves, and the planet's weather map that places snow and sand.
- How any of this compares with a screenshot.

<!-- page-foot:start -->
## Sources

1. Read from the base shaders of build 2026-12-10, in our own words
2. Rocks (steps 1 to 5 and 7) and the main plant shader: run next to the game's shader, 9 cases, largest difference 0.00001
3. Ground, scenery, props and enemies: read only, not run

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · **Rocks, plants and ground** · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
