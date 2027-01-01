---
title: "Colour tables"
description: "How armour and weapons get colour, metallic, roughness and wear from a 23-pixel-wide table."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2027-01-01
picture: pictures/helmet.jpg
sources:
  - "Recipe for base shader `20ae4503d874818e`: 6 runs, 24,576 random pixels, largest difference 0.00004"
  - "Same table columns read by five sister shaders: checked by listing them, not by running them"
  - "Community guide this agrees with on nearly every column: [LUT and Cape Modding Guide](https://docs.google.com/document/d/1A_bsjh-wc6nhuxYodRk5LURugD0mQd2kyctkOqZysks)"
  - "Clear coat: 6 runs next to the game's shader. Amount and roughness within 0.000002, normal within 0.001"
  - "Light on iridescence, and the lens cut-out: read from the shaders, not run"
---
# Colour tables

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Colour tables**{ .infobox-title }

![](../assets/pictures/helmet.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

Armour and weapons are painted by a tiny texture called `material_lut`. It is 23 pixels wide. Each **row** is one paint slot, and each **column** is a setting: main colour, metallic, roughness, wear colours and more. Change one pixel and every part using that slot changes.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="diagram" markdown="span">![A mask picks a row in the colour table; the columns give the settings](../assets/colour-table.svg)</figure>

!!! warning "Counting from 0"
    This site counts columns from 0. The community guide counts from 1, so its column 17 is column 16 here.

## Who uses it

| Base shader | Materials | Adds to the core |
|---|---|---|
| `9e0a4db5c90ed6d3` | 532 | Camo, patterns, dirt, blood, frost |
| `6b9f33361b025760` | 338 | The same, plus markings and lens cut-out |
| `f5ebd93181fdf00c` | 181 | The same, plus markings |
| `b517ae22eafc19a5` | 142 | Patterns, markings |
| `20ae4503d874818e` | 98 | Nothing: this is the core |
| `2659a0b89d51d5a8` | 96 | Camo, dirt, blood, lens |

## Textures

| Slot | Channels |
|---|---|
| `id_masks_array` | Each channel of each layer is one paint slot. Slot = layer × 4 + channel |
| `base_data` | Red, green: normal. Blue: ambient occlusion. Alpha: curvature, where 0.5 is flat |
| `customization_material_detail_tiler_array` | Red, green: fine normal. Blue, alpha: two wear patterns. Uses the second UV set |

**Picking the row:** a slot is on where its mask is 0.496 or more. The highest layer wins, and inside a layer the first channel wins. Read the table with exact pixel reads, never with smoothing.

## Columns

| Column | Holds |
|---|---|
| 0 | Main colour. Alpha: kind of surface (0 plain, 1 cloth, 2 and 3 with a clear coat, 4 woven fabric, which can have a coat too) |
| 1 | Red: detail layer. Green: detail normal strength. Blue, alpha: where wear 1 and wear 2 start |
| 2 | Colour of wear 1. Alpha: detail normal strength there |
| 3, 4 | What drives wear 1 and wear 2 |
| 5 | Colour of deep wear 2. Alpha: detail normal strength there |
| 6 | Colour of wear 2. Alpha: base metallic |
| 7 | What drives metallic |
| 8 | Specular level. Alpha: base |
| 9 | What drives roughness |
| 10 | Red: base roughness. **Clear coat:** green: its detail layer, blue: amount, alpha: detail normal strength |
| 11 | Clear coat roughness: what drives it. Alpha: base |
| 12 | Cloth fuzz colour. Alpha: its strength |
| 13 | Red: glow strength, or on cloth how much fuzz takes the main colour. Green: cloth amount. Blue, alpha: iridescence start and end |
| 14, 15 | Iridescence thickness and strength |
| 16 to 21 | [Camo](camo-and-patterns.md) |
| 22 | Red: detail tiling. Green: roughness of wear 1. Blue: how strongly it applies. Alpha: how strongly camo roughness applies |

## Recipe

1. **Four signals.** Detail blue minus 0.5, detail alpha minus 0.5, curvature minus 0.5, and cavity = 0.4 × (1 - AO).
2. **Driver columns.** Multiply the four signals by the column's four numbers, add them up, add the base, and keep the result between 0 and 1. The first two numbers grow on raised edges, by 1 + 4 × max(0, curvature × third number). That is why wear gathers on edges.
3. **Colour.** Start with column 0. Mix toward column 2 by wear 1, toward 6 by wear 2, then toward 5 by wear 2 squared. **Only then** convert from sRGB to linear.
4. **Metallic** from column 7 with base 6 alpha. **Specular** from column 8. **Roughness** from column 9 with base 10 red, then mixed toward 22 green by wear 1 × 22 blue.
5. **Normal.** Turn both normals into slopes, n / √(1 - x² - y²), add them with the detail strength, then normalise. Do not flip green.
6. **Ambient occlusion** = 1 - cavity, so it never drops below 0.6.
7. **Glow** = final linear colour × (1 - roughness) × column 13 red × 1000. Never on cloth.

Two exceptions. Roughness uses "curves outward" and "curves inward" as its third and fourth signals. For wear 1, the cavity signal is also scaled by the detail pattern.

### Clear coat

Kinds 2, 3 and 4 have a coat where column 10 blue is above 0. It is a second, glossy layer with bumps of its own. The fine detail picture is read once more for it, from layer 10 green with the same tiling.

```text
amount    = 10 blue × (1 - pattern strength)
roughness = 11 alpha
          + 11 red   × (detail blue - 0.5)
          + 11 green × (detail alpha - 0.5)
          + 11 blue  × max(curvature - 0.5, 0)      keep between 0 and 1
normal    = base slopes + 10 alpha × detail slopes
```

In Blender these go into Coat Weight, Coat Roughness and Coat Normal.

!!! warning "Corrected on 2027-01-01"
    This page used to call columns 10 and 11 a "second fine layer" of unknown use.

### Iridescence

The rainbow sheen comes from one 64 × 64 picture, `content/art_shared/shading_global_lookups/ibl_iridescence_generic_lut`. Across is the thickness, down is how steeply you look at the surface, with the edge of view in the top row.

```text
t      = (start + (1 - start) × end × thickness)²
F0     = specular × 0.08, or the colour for metal, at least 0.01
F      = F0 + (1 - F0) × (1 - N·V)⁵
k      = 1 - brightness of the colour
new F0 = F0 × mix(1, picture(t², N·V) / F × k, thickness × strength)
```

In Blender, multiply Specular Tint by that factor, or Base Color for metal.

### Lens cut-out

Pixels are dropped only where your line of sight passes through the shape of a lens. It is an aiming effect. Leave it out in Blender.

!!! tip "The table holds display colours"
    Colours are mixed as they appear on screen and converted afterwards. Load the table as raw data and convert at the end. Converting first gives wrong mixes.

## Which surface kinds are common

Across 1,380 readable tables: 8,445 plain slots, 2,178 cloth, 246 of kind 3, 49 of kind 2 and 13 fabric. Glow is on in 94 materials.

## Not known

- Iridescence: which column does what comes from a sister shader with named settings. Neither that nor the formula was compared with the game.

<!-- page-foot:start -->
## Sources

1. Recipe for base shader `20ae4503d874818e`: 6 runs, 24,576 random pixels, largest difference 0.00004
2. Same table columns read by five sister shaders: checked by listing them, not by running them
3. Community guide this agrees with on nearly every column: [LUT and Cape Modding Guide](https://docs.google.com/document/d/1A_bsjh-wc6nhuxYodRk5LURugD0mQd2kyctkOqZysks)
4. Clear coat: 6 runs next to the game's shader. Amount and roughness within 0.000002, normal within 0.001
5. Light on iridescence, and the lens cut-out: read from the shaders, not run

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | **Colour tables** · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
