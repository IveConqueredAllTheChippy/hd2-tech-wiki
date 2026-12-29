---
title: "Materials"
description: "Textures, settings, inheritance and embedded shaders."
type: format
confidence: confirmed
builds: "2026-12-10 (version 290)"
verified: 2026-12-28
picture: pictures/walker.jpg
sources:
  - "Layout: [Filediver, stingray/unit/material](https://github.com/xypwn/filediver/blob/master/stingray/unit/material/material.go)"
  - "Counts and shader part: own reading of all 10,412 materials of build 2026-12-10"
---
# Materials

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Materials**{ .infobox-title }

![](../assets/pictures/walker.jpg){ .infobox-photo }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 (version 290) |
| Last checked | 2026-12-28 |

</div>
<!-- page-info:end -->

A `material` lists textures and settings by name. Most materials contain no shader of their own: they inherit from a **base shader** and only fill in its slots.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Header

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Version. 290 in every material of build 2026-12-10 |
| `0x0C` | u32 | Size of the main body |
| `0x10` | u32 | Size of the graphics part. 0 = no shaders of its own |
| `0x18` | u64 | Parent material, 0 if none |
| `0x40` | u32 | Number of texture slots, t |
| `0x68` | u32 | Number of settings, s |
| `0x78` | u32 | Size of the settings values |
| `0x88` | | Data, in the order below |

| Data | Size |
|---|---|
| Slot names (short hash) | 4 × t |
| Textures (full hash), same order | 8 × t |
| Setting records | 20 × s |
| Setting values | as given at `0x78` |

A setting record is five u32: type, element count, name (short hash), offset into the values, and stride.

| Type | Value |
|---|---|
| 0 | One number |
| 1, 2, 3 | 2, 3 or 4 numbers |
| 12 | Array of matrices |

## Inheritance

Follow the parent until you reach a material that has shaders. That one is the base shader. Values set lower down win.

| Build 2026-12-10 | Count |
|---|---|
| Materials | 10,412 |
| With their own shaders | 542 |

Few base shaders matter in practice. In a survey of 3,418 materials used by models, the 10 most used covered 59% and the top 25 covered 75%. Support those and most of the game looks right. The [rendering](../rendering/index.md) pages explain the most common ones.

## The graphics part

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Version |
| `0x04` | u32 | Name (short hash) |
| `0x08` | u32 | Size |
| `0x0C`, `0x10` | u32 | Offset, count: names of the renderer setups it works with |
| `0x14`, `0x18` | u32 | Offset, size: programs |
| `0x1C`, `0x20` | u32 | Offset, size: conditions |
| `0x24`, `0x28` | u32 | Offset, size: descriptions |

What those blocks hold is the same as in a shader library. See [Shader containers](shaders.md).

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/unit/material](https://github.com/xypwn/filediver/blob/master/stingray/unit/material/material.go)
2. Counts and shader part: own reading of all 10,412 materials of build 2026-12-10

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | **Materials** · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
