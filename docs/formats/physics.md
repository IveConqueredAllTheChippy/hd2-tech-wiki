---
title: "Collision shapes"
description: "Physics files: bodies, shapes and the Havok data inside."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/shield-relay.svg
sources:
  - "Own reading of build 2026-12-10: 3,184 convex hulls and 213 triangle meshes checked"
  - "Shape data is a Havok 2019.1 tagfile, which carries its own type descriptions"
  - "Children of a compound: matrix against Havok data in 357 compounds of August 2023 and 493 of build 2026-12-10"
---
# Collision shapes

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Collision shapes**{ .infobox-title }

![](../assets/icons/shield-relay.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `physics` file is an engine wrapper around Havok data. The wrapper lists bodies (actors) and their shapes. Each shape's geometry is a self-describing Havok block.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Wrapper

The file is divided by four-letter tags:

| Tag | Holds |
|---|---|
| `AR` | Actors |
| `MR` | Movers: the capsules characters walk with |
| `VR` | Vehicle data. Empty for anything that is not a vehicle |
| `SH` | One block of shape geometry |

The name of the resource is a full hash at `0x38` of the file. The offsets of the actor, mover and vehicle blocks are at `0x4C`, `0x50` and `0x54`.

## Actor

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Name (short hash) |
| `0x04` | u32 | Kind (short hash): `static`, `dynamic`, `keyframed`, `grenade` and others |
| `0x08` | u32 | Node it follows |
| `0x0C` | u32 | Flags |
| `0x10` | f32 | Mass |
| `0x34` | u32 | Offset of the path-finding block, see below |
| `0x38` | u32 | Number of shapes |
| `0x3C` | u32 | Offset of the shape offsets |

## Shape

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u8 | 0 sphere, 1 box, 2 capsule, 3 triangle mesh, 4 convex hull, 6 compound, 7 set of shapes by role |
| `0x01` | u8 | Flags: `0x8` part of a set, `0x10` child of a compound |
| `0x04` | u32 | [Surface](surface-properties.md) (short hash) |
| `0x08` | u32 | Collision filter (short hash): what it collides with |
| `0x0C` | u32 | Name (short hash) |
| `0x10` | f32 × 16 | Placement matrix |
| `0x58` | f32 | Sizes. Sphere: radius. Box: half sizes. Capsule: radius, height, axis |
| `0x88`, `0x8C` | u32 | Size and offset of its `SH` block |

Children of a compound have no block of their own. The last parent holds the geometry.

**Where a child goes.** Children are ordinary shape records with flag `0x10`, in the same order as in the Havok data.

- Box, capsule and sphere: use the matrix at `0x10` of the child's own record.
- Points taken from the compound's Havok data: use the placement stored there, and **not** the record's matrix as well. In 89 of 1,753 children that matrix also holds a scale or a mirror that the points already have.

## Geometry

The `SH` block wraps a Havok binary tagfile (`TAG0`). Its sections have big-endian sizes and include a table of types, so a reader can walk it without Havok's own tools.

- **Convex hull:** points, planes, faces and 8-bit indices, reached through the file's `ITEM` table.
- **Triangle mesh:** sections with an offset and a scale. Points are packed in 32 bits (11, 11 and 10 per axis), or in 64 bits (21, 21, 22) when shared between sections. Faces are four 8-bit indices, and a triangle repeats the last one.

## No file, no collision

A unit gets its collision from a `physics` file **with the same name**. If there is none, you walk through it. On the ship that is true for 1,361 of 1,998 placed things. Mark such models in a level editor.

## Path-finding block

Bodies that enemies must walk around carry a block marked `NMOD`. It was read on an older build, in 193 of 193 cases.

| Offset | Meaning |
|---|---|
| after the mark | Flags, then a layer name such as `default`, `obstacle_large` or `danger` |
| then | Box: lowest corner, highest corner |
| `0x30`, `0x40` | Two closed volumes: offset, size, 0, 0 |
| `0x50` | A plain mesh, same form |
| `0x60`, `0x64` | Shape numbers: offset, count |

## How to check a reader

- Every hull point should lie on or inside the hull's own planes. The worst error over 3,184 hulls is 0.0002.
- The unpacked points of a triangle mesh should fill the block's bounding box exactly. That held for 213 of 213.

## Not known

- The vehicle block in detail.

How gravity and pushes use these bodies is on [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md).

Tools made for older Havok games, such as those for Skyrim, expect a different container and will not open these files.

<!-- page-foot:start -->
## Sources

1. Own reading of build 2026-12-10: 3,184 convex hulls and 213 triangle meshes checked
2. Shape data is a Havok 2019.1 tagfile, which carries its own type descriptions
3. Children of a compound: matrix against Havok data in 357 compounds of August 2023 and 493 of build 2026-12-10

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | **Collision shapes** · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
