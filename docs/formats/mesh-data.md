---
title: "Mesh data"
description: "Vertex layouts, number formats, packed normals and bone weights."
type: format
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/modules.svg
sources:
  - "Layout and unpacking: [Filediver, stingray/unit](https://github.com/xypwn/filediver/blob/master/stingray/unit)"
  - "Normal packing idea: [Jeremy Ong, Tangent spaces and diamond encoding](https://www.jeremyong.com/graphics/2023/01/09/tangent-spaces-and-diamond-encoding/)"
  - "Vertex colours: the vertex shaders of build 2026-12-10"
  - "Vertex range trap: own measurement"
---
# Mesh data

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Mesh data**{ .infobox-title }

![](../assets/icons/modules.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Vertices and triangle indices are stored in the graphics part of a [unit](unit.md) or [geometry group](geometry-group.md). A vertex layout record says how to read them.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Vertex layout, 448 bytes

| Offset | Type | Meaning |
|---|---|---|
| `0x008` | 16 × 20 bytes | Items, see below |
| `0x148` | u32 | Number of items used |
| `0x160` | u32 | Number of vertices |
| `0x164` | u32 | Bytes per vertex |
| `0x188` | u32 | Number of indices |
| `0x1A0` | u32 | Offset of the vertices in the graphics part |
| `0x1A4` | u32 | Size of the vertices |
| `0x1A8` | u32 | Offset of the indices |
| `0x1AC` | u32 | Size of the indices |

Index size is not stored. Divide the index block's size by the number of indices: 2 or 4 bytes.

An item is meaning (u32), format (u32), layer (u32) and 8 unknown bytes. Items follow each other inside the vertex in the order listed.

| Meaning | | Meaning | |
|---|---|---|---|
| 0 | Position | 5 | Vertex colour |
| 1 | Normal, often with the tangent packed in | 6 | Bone numbers |
| 2 | Tangent | 7 | Bone weights |
| 3 | Bitangent | 8 to 11 | Tree data |
| 4 | UV coordinates | 12 | Ignore |

| Format | Type | Format | Type |
|---|---|---|---|
| 0 to 3 | 1 to 4 × f32 | 29 | 10/10/10/2 bits, used for weights |
| 4 | 4 × u8 | 30 | 10/10/10/2 bits, 0 to 1, used for normals |
| 21 to 24 | 1 to 4 × u32 | 32 to 35 | 1 to 4 × f16 |
| 25 to 28 | 1 to 4 × 8 bits | | |

The layer separates several sets of the same meaning, such as a second set of UVs.

## Vertex colours are masks

Most vertex colours in the game are **not colours**. The shaders read them as masks: how much a plant sways, how a flag flaps, where snow lies, which column of a tint picture to use. Of 121 vertex shaders looked at, 10 read them, and none paints with them. Many meshes have zeros there.

!!! warning "Black plants and invisible flags"
    glTF multiplies `COLOR_0` with the picture, and so does Blender's importer. A mask full of zeros then turns a hedge black and a flag see-through. Export them under a name of your own that starts with an underscore, such as `_MASKS`.

## Packed normal

Format 30 packs a full tangent frame into 32 bits:

| Bits | Holds |
|---|---|
| 0 to 9 | Normal, first octahedral coordinate |
| 10 to 19 | Normal, second octahedral coordinate |
| 20 to 29 | Angle of the tangent around the normal |
| 30 to 31 | Whether the tangent frame is mirrored |

To unpack the normal, bring both coordinates `x`, `y` to the range -1 to 1, then:

```text
z = 1 - |x| - |y|
if z < 0:
    x, y = (1 - |y|) * sign(x), (1 - |x|) * sign(y)
normal = normalise(x, y, z)
```

## Bone weights and numbers

- Three weights sit in the lowest 30 bits of format 29, each divided by 1023. Ignore the top two bits: using them as a fourth weight gives wrong skinning.
- Bone numbers in a vertex are not node numbers. Pass them through the mesh's **skeleton map**: look up the group's remap list, then the map's list of bones.

## Traps

!!! warning "A group can use more vertices than it says"
    Some groups share a vertex range and index past their own vertex count. Read the group's indices first and take the highest one. Trusting the count produces huge stretched triangles.

!!! warning "Skeleton maps moved"
    The order of skeleton maps changed between the builds of 2024-02-12 and 2024-03-06. Always use the map number in the mesh record. Never assume map 0.

!!! warning "Meshes have their own bind pose"
    On recent builds a skinned mesh can be bound in a pose that differs from the skeleton's rest pose. Skin with the matrices stored in that mesh's skeleton map. In the 2026-12-08 build, using the rest pose stretches the player's body into noodles.

<!-- page-foot:start -->
## Sources

1. Layout and unpacking: [Filediver, stingray/unit](https://github.com/xypwn/filediver/blob/master/stingray/unit)
2. Normal packing idea: [Jeremy Ong, Tangent spaces and diamond encoding](https://www.jeremyong.com/graphics/2023/01/09/tangent-spaces-and-diamond-encoding/)
3. Vertex colours: the vertex shaders of build 2026-12-10
4. Vertex range trap: own measurement

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · **Mesh data** · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
