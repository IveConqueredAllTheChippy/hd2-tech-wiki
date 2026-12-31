---
title: "Markings and dirt"
description: "Printed numbers and logos, and the dirt layers that are empty in the files."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-29
picture: icons/gas-strike.svg
sources:
  - "Base shader `b517ae22eafc19a5`: 8 runs, and `6b9f33361b025760`: 6 runs. Colour, metallic and roughness exact"
  - "Dirt weights: read from 50 materials of the Super Destroyer"
---
# Markings and dirt

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Markings and dirt**{ .infobox-title }

![](../assets/icons/gas-strike.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

## Printed markings

Numbers and logos come from a sheet (`decal_sheet`) on the marking's own UV set.

1. **Find the cell.** Position in the sheet = UV + number × (`decal_id_offset_x`, -`decal_id_offset_y`), in sheet pixels. The object supplies the number. Only the area inside `decal_size_x` and `decal_size_y` counts.
2. **Strength** = (alpha - `decal_alpha_offset`) × `decal_alpha_sharpness`, kept between 0 and 1.
3. **Wear eats the marking.** Subtract the strong wear from the [colour table](colour-tables.md). What is left mixes colour toward the sheet and metallic toward 0, and pulls roughness toward 0.4. That last pull is weaker where wear 1 is.
4. **Mix before converting.** The sheet holds display colours, so mix first and convert to linear after. Load the sheet as raw data.

One shader differs. `6b9f33361b025760`, used on weapons, also divides by 1 - `decal_normal_offset`, and does so only inside the area given by `decal_scalarfield_end`.

Markings go on after camo and pattern.

## Dirt, blood and frost

The game switches these on while you play. In all 50 of the Super Destroyer's materials that have them, every weight in the file is 0. With the weights at 0, the full shader gives exactly the clean result.

So a tool can leave them out and still match a clean item.

Each layer has six weights, one per direction (left, right, front, back, up, down), picked by which way the surface faces. The weight is compared with a tiling texture, so dirt starts from its high spots and spreads.

<!-- page-foot:start -->
## Sources

1. Base shader `b517ae22eafc19a5`: 8 runs, and `6b9f33361b025760`: 6 runs. Colour, metallic and roughness exact
2. Dirt weights: read from 50 materials of the Super Destroyer

<div class="navbox" markdown>

**[Rendering](../rendering/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Colour tables](../rendering/colour-tables.md) · [Camo and patterns](../rendering/camo-and-patterns.md) · **Markings and dirt** · [Capes](../rendering/capes.md) · [Skin tones](../rendering/skin.md) · [Prop materials](../rendering/props.md) · [Rocks, plants and ground](../rendering/world.md) · [Effect materials](../rendering/effects.md) · [Skies and shields](../rendering/skies-and-shields.md) · [Light, exposure and the frame](../rendering/light-and-frame.md) · [Fog and water](../rendering/fog-and-water.md) · [Planets](../rendering/planets.md) · [The war table](../rendering/war-table.md) · [Rebuilding materials in Blender](../rendering/blender.md) |

</div>
<!-- page-foot:end -->
