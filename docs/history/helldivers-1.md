---
title: "Helldivers 1"
description: "What the first game's files share with Helldivers 2, and what differs."
type: format
confidence: confirmed
builds: "Helldivers 1, current Steam version"
verified: 2026-12-29
picture: icons/precision-strike.svg
sources:
  - "Own reader: 1,191 units, 2,399 textures, 1,236 animations and 324 levels opened. All units export"
  - "Names: 5,695 of 11,294 recovered"
---
# Helldivers 1

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Helldivers 1**{ .infobox-title }

![](../assets/icons/precision-strike.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | Helldivers 1<br>current Steam version |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

The first game (2015) runs on an earlier generation of the same engine. Much of its layout reads like an older draft of today's, which makes it a good place to compare.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

| Thing | Helldivers 1 | Helldivers 2 |
|---|---|---|
| Archives | zlib-packed bundles in `contents` | [Archives](../formats/archives.md) and [slim bundles](../formats/bundles.md) |
| Name hash | The same | [Hashes and names](../formats/hashes.md) |
| Sound | Timpani: Ogg Vorbis or 16-bit PCM | [Wwise](../formats/wwise.md) |
| Shaders | Keep the names of textures and settings | Names removed, only hashes left |

## Differences that trip a reader

- **Unit:** one file can hold materials for several looks. Meshes sit in the space of their own node, and rigid parts have no weights.
- **Bones:** like today's file, but without the list of floats after the two counts. Missing this shifts every bone by one.
- **Animation:** one packing mode for all bones, and no scale. Clips that add to another clip are marked only in the state machine.
- **Level:** the header is 0x98 bytes. A placed unit is 72 bytes: id, unit, material override, position, rotation, scale.
- **Specular setup:** materials use specular and gloss, not metallic and roughness. In `material_map`, red is gloss and green is specular strength.
- **Font:** version 5, 32 bytes per character from `0x40`. The picture is a texture with the same name.

## Colour of an ordinary material

Colour = picture × `tint_rgb` × 2 × (1 + `fresnel_intensity` × (1 - n·v) ^ `fresnel_power`)

## Diver animations

The game animates one invisible unit, `characters/helldiver_private_01/helldiver_private_01`, with 83 bones. Body, helmet and cape are linked onto it. They have the same bones in another order and no state machine of their own.

## Vertex colours

- Shaders with a tint multiply by them **twice**.
- Glow shaders multiply by colour × alpha.
- Others use them as data, for example to blend ground textures.

## Levels pick one set of objects

Objects are grouped in named sets. The game skips names that start with `_`, and picks one set for the time of day and one for the enemy, or else a plain one at random. Draw them all and you get several versions on top of each other.

## Ground decals

A decal is a box that throws its picture along its own Y axis: u = 0.5 + x / width, v = 1 - (0.5 + z / depth), then `uv_scale` and `uv_offset`. On vehicles these are the burn marks of the wreck, so keep them hidden.

## Getting into a vehicle

The seats are in the vehicle's settings. With t going from 1 to 0 over the time it takes, the diver's place is a blend from the seat to (a blend from the entry point to the starting place, by t²), by t. Getting out is a straight slide.

## Not known

- Level flow and the path-finding map.

<!-- page-foot:start -->
## Sources

1. Own reader: 1,191 units, 2,399 textures, 1,236 animations and 324 levels opened. All units export
2. Names: 5,695 of 11,294 recovered

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Format changes](../history/format-changes.md) · [Patch by patch](../history/patches.md) · [Ragdolling over time](../history/ragdolls.md) · [File types by count](../history/file-types.md) · [The Backgammon playtest](../history/backgammon.md) · [Traces of older plans](../history/traces.md) · **Helldivers 1** |

</div>
<!-- page-foot:end -->
