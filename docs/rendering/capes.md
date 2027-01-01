---
title: "Capes"
description: "Two shared meshes, a mask for the shape, a colour table and up to four emblems."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-29
picture: pictures/cape.jpg
sources:
  - "All 129 capes drawn offline and a sample compared with pictures on the [Helldivers Wiki](https://helldivers.wiki.gg/)"
  - "The community guide to colour tables and capes"
---
# Capes

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Capes**{ .infobox-title }

![](../assets/pictures/cape.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Nearly every cape uses the same mesh, `content/fac_helldivers/capes/medium_cape`. A few use `shock_trooper_cape`. The many outlines you see, short, torn or notched, come from the alpha channel of a mask, not from more meshes.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="photo" markdown="span">![Four capes with different colours, outlines and emblems](../assets/pictures/capes.jpg)<figcaption>Four capes drawn from the game files. All use the same mesh.</figcaption></figure>

How the cape moves is in a separate file. See [Cloth](../formats/cloth.md).

## Textures

| Slot | Content |
|---|---|
| `decal_scalar_fields` | Red, green, blue: which colour row. Alpha: the outline |
| `material_lut` | Base colours, same layout as [armour](colour-tables.md) |
| `cape_lut` | Gradient and emblem settings, 16 pixels wide, one row per colour region |
| `cape_gradient` | Top-to-bottom gradient |
| `decal_sheet` | A sheet of emblems |

## Base colour

1. Rows 0 to 3 of `material_lut`, column 0, are the four colours: no mask, red, green, blue. Row 4 is the inside of the cape.
2. Start with row 0 and mix toward rows 1, 2 and 3 by the red, green and blue mask. The masks are soft, so sharpen them around 0.5.
3. Cut away where alpha is low.
4. Colours are display values.

## Gradient and emblems

In `cape_lut`, column 3 is the gradient's colour, with its strength in alpha. A negative strength turns the gradient around.

Emblem layers use three columns each, starting at columns 4, 7, 10 and 13:

| Column of the layer | Holds |
|---|---|
| First | Centre and size on the cape |
| Second | Centre in the sheet (-1 to 1), rotation in radians, zoom. Negative zoom = quarter turn |
| Third | Green: 0 = off, negative = mirrored. The other values are unknown |

An unused layer often still holds leftover placement values. Check the third column before drawing it.

## Not known

- Columns 0 to 2 of `cape_lut`, which seem to control stitching.
- The rest of each layer's third column.

<!-- page-foot:start -->
## Sources

1. All 129 capes drawn offline and a sample compared with pictures on the [Helldivers Wiki](https://helldivers.wiki.gg/)
2. The community guide to colour tables and capes

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · [Markings and dirt](../rendering/markings-and-dirt.md) · **Capes** · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
