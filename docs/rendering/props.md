---
title: "Prop materials"
description: "Which texture channel goes where for the plain, layered, glass and lamp materials."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-29
picture: pictures/eagle-bay.jpg
sources:
  - "Super Destroyer materials: 224 materials on 43 base shaders"
  - "Plain and layered recipes: run next to the game's shader on random textures, largest difference 0.000008"
  - "Glass, lamps and projected decals: read only, not run"
---
# Prop materials

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Prop materials**{ .infobox-title }

![](../assets/pictures/eagle-bay.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Seven small recipes, plus the [colour tables](colour-tables.md), cover every material on 95% of the objects placed in the Super Destroyer. The same shaders appear all over the game.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

Load base colour, tint and glow pictures as sRGB, and everything else as raw data.

## Hide these first

| Base shader | What it is |
|---|---|
| `5990e5efbca8ae21`, `75f87ad2ae08e9c2` | Meshes that only cast a shadow. They draw flat cyan if shown |
| `84b327056baf1c6d` | Collision meshes |
| `957a9c8bb4b8d77d` | A flat white marker, probably a lamp marker |

## Plain

`9fc2c6b713891a3b`, `d3701fc725106c09`, `3f8549c59ce6d71d`, `e6c456c92bb7380a`, `c6042e3403385d40`, `d84d04634a1e2f60`

| Texture | Channels |
|---|---|
| `base_color_metal_map` | RGB: base colour. Alpha: **metallic** |
| `normal_xy_ao_rough_map` | Red, green: normal. Blue: ambient occlusion. Alpha: **roughness** |
| `opacity_clip_map` | Red below `opacity_threshold` is cut away. Last two shaders only |

The lamps (`d3701f…` and `c6042e…`) glow with `emissive_f_stop_10_intensity_map` × `temporary_emissive_remap_range`. In `d3701f…` the third UV set holds a lamp group number, so groups can be switched separately.

## Layered

`dfbaf36114e49b30`, `29238a857efb2bd3`, `a991793474328c30`: the plain recipe plus switches, where 1 means on.

| Switch | Adds |
|---|---|
| `use_colortint` | Mixes the base colour toward one pixel of `color_tint_lookup`, by the red of `color_tint_mask_map` × that pixel's alpha |
| `use_vertexao` | Ambient occlusion × vertex colour red |
| `use_spec_iridescence_map` | Red: specular. Green: iridescence strength. Blue: its thickness |
| `use_clearcoat_map` | Red, green: coat normal. Blue: coat amount. Alpha: coat roughness |
| `use_parallax` | A depth effect from `parallax_map` |

The tint pixel is found by position: across is vertex colour blue, down is one of two numbers in `color_tint_indices`. Most ship materials of this kind have the tint on, so leaving it out gives wrong colours.

`a99179…` also handles fabric. With `metal_contains_packed_fabric_mask` on, metallic below 0.5 means cloth.

## One colour

`70cd11d0bb7dbd9e`, `e1d0e58aa7a28580`, `e8be665b074226d4`, `125d585889a0cfba`, `4dc8eff07a4aaf23`, `c224afe8c959f3c7` use plain numbers for colour, metallic and roughness. `e1d0e5…` adds a glow map. `125d58…` is the engine's own standard material: `use_…_map` switches choose between a picture and a number.

## Light surface

`ef050126eedc3e05`: glow only, `base_color` × `emissive_intensity`.

## Glass

`84e5de1cc6b74ada`: `normal_xy_roughness_opacity` plus base numbers for colour, roughness, specular and opacity. It gets less see-through at a grazing angle. Its lighting is part of the shader.

## Projected decal

`79f6761be6f61772`: a box that throws `color_map` onto whatever is behind it, along the box's own Y axis. Only colour changes.

## Not checked

Parallax, the fabric weave, lamps, glass and projected decals were read but not run with numbers. None of the recipes has been compared with a game screenshot.

<!-- page-foot:start -->
## Sources

1. Super Destroyer materials: 224 materials on 43 base shaders
2. Plain and layered recipes: run next to the game's shader on random textures, largest difference 0.000008
3. Glass, lamps and projected decals: read only, not run

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · **Prop materials** · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
