---
title: "Rebuilding a level in Blender"
description: "The order of work that rebuilt the Super Destroyer, and the usual mistakes."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-30
picture: pictures/ship-from-above.jpg
sources:
  - "The Super Destroyer assembled in Blender 4.5: 340 meshes, 1,823 placed copies"
---
# Rebuilding a level in Blender

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Rebuilding a level in Blender**{ .infobox-title }

![](../assets/pictures/ship-from-above.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A level is mostly the same few hundred objects placed thousands of times. Load each once, then place linked copies.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="photo" markdown="span">![The ship seen from above with the roof cut away](../assets/pictures/ship-from-above.jpg)<figcaption>The assembled ship from above, roof removed.</figcaption></figure>

## Steps

1. **Read the placements** into one table: unit, matrix, tags, material swaps, layer. Follow [prefabs](../formats/prefab.md) inside prefabs all the way down.
2. **Load each unit once,** with only [the meshes that should show](mesh-roles.md).
3. **Place linked copies.** One object per placement, sharing the mesh.
4. **Put swaps on the object.** In Blender, set the material slot's link to Object.
5. **Drive visibility from the tags,** for example with one control object holding a value per upgrade.
6. **Add materials.** See [Rebuilding materials in Blender](../rendering/blender.md).

## What to expect

| The ship | |
|---|---|
| Placements read | 2,025 |
| Shown as models | 1,823, sharing 340 meshes |
| Triangles | 2.45 million unique, 5.75 million placed |
| Lights | 156 |
| Time to assemble, parts already exported | 7 seconds |

Other levels, with 1024-pixel textures. Triangles count every placed copy:

| Level | Models | Triangles | Memory in Blender |
|---|---|---|---|
| Ship with both hangars | 1,689 | 5.9 million | 2.0 GB |
| Tutorial | 2,565 | 17.0 million | 2.2 GB |
| A bot base | 490 | 2.9 million | 0.8 GB |
| City park on Super Earth | 176 and 190 plants | 0.6 million | 0.3 GB |

Smaller textures save the most memory. A whole mission is not a file you can load, see [How a mission map is built](mission-maps.md).

## How to check the result

- **Positions:** compare your matrices with another tool's level export. On 1,969 placements the largest difference was 0.0000033.
- **Floors:** the visible floor should sit on the [collision](../formats/physics.md) floor. The bridge was within 0.5 cm at the median.
- **Upgrades:** run each one from 0 to 6 and look for pieces that overlap.

## Problems you will meet

| What you see | Cause |
|---|---|
| Stretched white walls through the scene | Meshes the unit does not list |
| Several versions of one object together | Distance levels, or every upgrade shown at once |
| Every copy turns the same wrong colour | A material swap put on the shared mesh |
| White floors | Vertex colours not divided by 255 |
| Missing small pieces | Prefabs followed only one level deep |
| Light cones twice too wide | A half angle used as a full angle |
| Black, flickering floor plates | Two faces in the same place, facing opposite ways. Move one by 0.4 mm |
| Black hedges, invisible flags | [Vertex colours](../formats/mesh-data.md#vertex-colours-are-masks) used as paint |
| Shiny metal rocks | Wetness read as metal |
| Several bases on top of each other | [Layers](level-layers.md) for every enemy loaded at once |

<!-- page-foot:start -->
## Sources

1. The Super Destroyer assembled in Blender 4.5: 340 meshes, 1,823 placed copies

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · **Loading a level in Blender** · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
