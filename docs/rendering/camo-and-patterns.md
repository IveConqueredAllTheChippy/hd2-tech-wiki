---
title: "Camo and patterns"
description: "Camouflage and stripes are table settings plus two shared mask pictures."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-28
picture: icons/shield-pack.svg
sources:
  - "Base shader `9e0a4db5c90ed6d3`: 12 runs, 49,152 random pixels, largest difference 0.000005"
  - "Usage counts over 1,380 readable tables"
---
# Camo and patterns

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Camo and patterns**{ .infobox-title }

![](../assets/icons/shield-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-28 |

</div>
<!-- page-info:end -->

Camo and patterns are not painted on the model. Their colours are pixels in the [colour table](colour-tables.md), and their shapes come from shared mask pictures.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Camo

Columns 16 to 21 of `material_lut`, separately for each paint slot. The shapes come from one sheet, `customization_camo_tiler_array`: 256 × 256 pixels, five layers.

| Column | Holds |
|---|---|
| 16 | First colour. Alpha: camo roughness |
| 17, 18, 19 | Colours for the sheet's red, green and blue. The three alphas say where camo wears off |
| 20 | Alpha: how hard it is to wear off |
| 21 | Red: contrast. Green: brightness. Blue: tiling. Alpha: sheet layer. **Below 0 means no camo** |

1. Mask = (sheet - 0.5) × contrast + brightness, kept between 0 and 1. High contrast gives hard edges.
2. Colour = column 16, mixed toward 17 by red, then 18 by green, then 19 by blue.
3. Worn areas follow the detail pattern and curvature, weighted by the three alphas, minus column 20 alpha. The slot's normal colour shows through there.
4. Intact paint also lowers metallic and hides the strongest wear. Cloth takes the camo everywhere, with no wear.

## Pattern

`pattern_lut` is three pixels for the whole material. The shape comes from `pattern_masks_array` on the first UV set.

| Pixel | Holds |
|---|---|
| 0 | Colour. Alpha: mask layer, **-1 means off** |
| 1 | Where the pattern wears off. Alpha: base strength |
| 2 | Alpha: roughness |

The pattern goes over the camo with a hard edge at 0.5. Surface kind 3 skips it.

## Order

Base colour, camo, pattern, wear 1, wear 2, then the conversion to linear.

## How common are they?

71 of the readable materials have camo on and 94 have a pattern. There are 30 different camo colour sets. These are the settings stored in the files. Skins that swap the table while you play are not counted.

<!-- page-foot:start -->
## Sources

1. Base shader `9e0a4db5c90ed6d3`: 12 runs, 49,152 random pixels, largest difference 0.000005
2. Usage counts over 1,380 readable tables

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · **Camo and patterns** · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
