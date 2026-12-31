---
title: "Units"
description: "The model file: header, skeleton, mesh list, material slots, lights and visibility."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/exosuit.svg
sources:
  - "Layout: [Filediver, stingray/unit/unit.go](https://github.com/xypwn/filediver/blob/master/stingray/unit/unit.go)"
  - "Named values: read from all 8,138 units of build 2026-12-10 without an error, 3,301 have some"
  - "Visibility groups and hidden meshes: own check on 681 units of build 2026-12-10"
  - "Mesh flags `0x100`, `0x80`, `0x20` and the list at `0x54`: read from the August 2023 build. The files of 2026-12-10 agree with them"
---
# Units

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Units**{ .infobox-title }

![](../assets/icons/exosuit.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `unit` is a model: a tree of named nodes, a list of meshes hung on those nodes, the materials each mesh uses, and lights. Vertices live in the unit's graphics part or in a shared [geometry group](geometry-group.md).

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Header

| Offset | Type | Meaning |
|---|---|---|
| `0x08` | u64 | [Bones](bones.md) file |
| `0x10` | u64 | [Geometry group](geometry-group.md), 0 if the unit has its own vertices |
| `0x18` | u64 | The unit's own default material. Terrain units take their material from here |
| `0x20` | u64 | [State machine](state-machine.md) |
| `0x28` | u8 | Kind: 1 = light static unit, 2 = full unit |
| `0x30` | u32 | Offset of the LOD groups |
| `0x34` | u32 | Offset of the node list |
| `0x38` | u32 | Offset of the lights |
| `0x3C` | u32 | Offset of the cameras |
| `0x40` | u32 | Offset of a flow graph. Rare |
| `0x44`, `0x48` | u32 | Offsets of a whole [animation](animation.md) inside the unit and its bone groups. Rare |
| `0x4C` | u32 | Offset of the named values, see below |
| `0x50` | u32 | Offset of the visibility groups |
| `0x54` | u32 | Offset of the joints that can be cut off, see below |
| `0x58` | u32 | Offset of the skeleton maps |
| `0x5C` | u32 | Offset of the vertex layouts |
| `0x60` | u32 | Offset of the hidden-at-spawn mask |
| `0x64` | u32 | Offset of the mesh list |
| `0x68` | u32 | Offset of the terrain list |
| `0x70` | u32 | Offset of the material slots |

An offset of 0 means the unit has no such list. The rest of the header is not named.

## Mesh record

| Offset | Type | Meaning |
|---|---|---|
| `0x08` | f32 × 6 | Bounding box: lowest corner, highest corner |
| `0x20` | f32 | Radius |
| `0x24` | u32 | Flags, see below |
| `0x28` | u32 | Name (short hash) |
| `0x2C` | u32 | Node the bounding box follows |
| `0x30` | u32 | Node the mesh hangs on |
| `0x38` | i32 | Skeleton map, for skinned meshes |
| `0x3C` | i32 | Vertex layout |
| `0x68`, `0x6C` | u32 | Material slots: count, offset |
| `0x78`, `0x7C` | u32 | Groups: count, offset |

A group is one draw call, 24 bytes: material slot, first vertex, number of vertices, first index, number of indices, group number. All are u32.

**Flags** are bits:

| Bit | Meaning |
|---|---|
| `0x1` | Drawn in the normal view. This bit alone says if a mesh is visible |
| `0x2` | Drawn in shadow maps |
| `0x20` | A shadow mesh that ordinary shadow passes skip. Rare |
| `0x80` | Drawn for bounce light and reflections. Rocks, debris, planes |
| `0x100` | Tramples grass, snow and ground, and stirs the wind. Body shapes such as `torso_culling` |
| `0x4`, `0x8` | Stored, but nothing was found that reads them |

!!! warning "Corrected on 2026-12-31"
    This page used to say that `0x100` marks a mesh that only hides things behind it. That was wrong, and the word "culling" in the mesh names is misleading.

## Hidden at spawn

The list at `0x60` starts with the number of meshes, then has one bit per mesh. A set bit means the mesh starts hidden.

Check: the count equals the unit's mesh count in 632 of 632 units that have the list.

## Visibility groups

The list at `0x50` names sets of meshes the game can switch together, such as `whole`, `destroyed`, `destruction_volume` and `debris`. It holds a count, the names (short hashes), then an offset and count per group that point to lists of mesh numbers.

Check: all 2,510 mesh numbers in 400 units are in range.

See [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) for how to choose what to draw.

## Joints that can be cut off

The list at `0x54` is a count, then 12 bytes per joint: its name (short hash), 0, and a number 0, 2 or 4. The game keeps one switch per entry and uses it when a limb is lost. The joint is hidden and foot placement stops on that leg. 33 units have the list on 2026-12-10. The meaning of the last number is not known.

## Named values

The block at `0x4C` starts with its size and the place of the first entry. An entry is a name (short hash), the next entry (-1 = last), a type, a size, and the value.

| Type | Value |
|---|---|
| 1, 2, 3 | Whole number, decimal, text |
| `0x6B` | 64-bit number |
| -1 | Group. Its inside is not decoded |

They are useful for sorting models. 1,810 units say which **armour** slot they fill, for which body (Slim, Stocky, Any), weight and kind. Markers say which task they stand for and which enemies may use them.

## Material slots

The list at `0x70` maps a slot name (short hash) to a material (full hash). Meshes name slots, and the unit says which material fills each. A [level](level.md) or [prefab](prefab.md) can override a slot for one placed copy.

## Lights

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Name (short hash) |
| `0x04` | u32 | Node |
| `0x08` | f32 × 3 | Colour |
| `0x14` | f32 | Intensity |
| `0x18`, `0x1C`, `0x20` | f32 | Falloff start, end, exponent |
| `0x24`, `0x28` | f32 | Spot inner and outer angle |
| `0x30` | f32 | Shadow bias |
| `0x48` | u32 | Flags |
| `0x4C` | u32 | Type: 0 point, 1 spot, 2 box, 3 directional |

## Not known

- Header fields not listed above, and the exact meaning of mesh flags `0x4` and `0x8`.
- Two of the vertex streams some units carry. They may be extra colour or UV data.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/unit/unit.go](https://github.com/xypwn/filediver/blob/master/stingray/unit/unit.go)
2. Named values: read from all 8,138 units of build 2026-12-10 without an error, 3,301 have some
3. Visibility groups and hidden meshes: own check on 681 units of build 2026-12-10
4. Mesh flags `0x100`, `0x80`, `0x20` and the list at `0x54`: read from the August 2023 build. The files of 2026-12-10 agree with them

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | **Units** · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
