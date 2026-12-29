---
title: "Geometry groups"
description: "Mesh data shared by several units."
type: format
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-29
picture: icons/modules.svg
sources:
  - "Layout: [Filediver, stingray/unit/geometry_group](https://github.com/xypwn/filediver/blob/master/stingray/unit/geometry_group/geometry_group.go)"
  - "Unlisted meshes: own count over the Super Destroyer's units"
---
# Geometry groups

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Geometry groups**{ .infobox-title }

![](../assets/icons/modules.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A `geometry_group` stores vertices for many units in one file. A [unit](unit.md) names its group at header offset `0x10`, and then its own graphics part is empty.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Header

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Unknown hash |
| `0x08` | u32 | Number of units, n |
| `0x0C` | u32 | Offset of the vertex layout list |
| `0x10` | 16 bytes × n | Unknown hash, then the unit (full hash) |
| then | u32 × n | Offset of each unit's mesh list |

The vertex layout list has a count, then offsets counted from the start of that list. Each layout is the same [448-byte record](mesh-data.md) units use.

## A unit's mesh list

Count, mesh names (short hashes), then one offset per mesh, counted from the start of this list. Each mesh record:

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Vertex layout |
| `0x18`, `0x1C` | u32 | Material slots: count, offset |
| `0x28`, `0x2C` | u32 | Groups: count, offset |

Offsets count from the start of the mesh record. Groups have the same 24 bytes as in a unit.

## Draw only what the unit lists

!!! warning "Stray meshes"
    A geometry group can hold collision shapes and leftovers that the unit does not list. In the Super Destroyer 98 units are like that. Drawing everything puts white walls through rooms.

Match by mesh name against the unit's own mesh list, and take the node and skeleton map from there. If a unit lists no meshes at all, treat what you find as a helper and hide it by default.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/unit/geometry_group](https://github.com/xypwn/filediver/blob/master/stingray/unit/geometry_group/geometry_group.go)
2. Unlisted meshes: own count over the Super Destroyer's units

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · **Geometry groups** · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
