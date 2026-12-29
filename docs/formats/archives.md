---
title: "Archives"
description: "The container that holds game files: header, type table and file table."
type: format
confidence: confirmed
builds: "2024-02-08, 2026-12-08"
verified: 2026-12-29
picture: icons/supply-pack.svg
sources:
  - "Layout: [Filediver, stingray/archive.go](https://github.com/xypwn/filediver/blob/master/stingray/archive.go)"
  - "Sorting, alignment and size rules: own measurement over every archive of both builds (164,575 of 164,575 entries match)"
---
# Archives

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Archives**{ .infobox-title }

![](../assets/icons/supply-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08<br>2026-12-08 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

An archive is a table of contents followed by file data. Its own file name is the full hash of a package name, written as 16 hex digits with no extension.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="diagram" markdown="span">![An archive split into a main file, a stream file and a graphics file](../assets/archive-layout.svg)</figure>

## Three files, one archive

| File | Holds |
|---|---|
| `<hash>` | The table of contents and the main part of every file |
| `<hash>.stream` | Data loaded on demand, such as large texture levels and audio |
| `<hash>.gpu_resources` | Data for the graphics card, such as vertices and shader code |

A file can have any mix of the three parts. The table of contents gives an offset and size for each.

On current builds these files are not lying loose on disk. They are cut up inside [bundles](bundles.md), and the layout below applies once they are put back together.

## Header, 72 bytes

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 4 bytes | `11 00 00 F0` |
| `0x04` | u32 | Number of types |
| `0x08` | u32 | Number of files |
| `0x0C` | 20 bytes | Mostly unknown: 4 zeros, a number shared by some archives, 4 zeros, 8 bytes unique to the archive |
| `0x20` | u64 | Sum of all main sizes, each rounded up to 256 |
| `0x28` | u64 | Sum of all graphics sizes, each rounded up to 256 |
| `0x30` | 24 bytes | Zero |

## Type entry, 32 bytes each

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 8 bytes | Unknown |
| `0x08` | u64 | Type (full hash) |
| `0x10` | u32 | Number of files of this type |
| `0x14` | u32 | Unknown |
| `0x18` | u32 | Alignment of main parts |
| `0x1C` | u32 | Alignment of graphics parts |

## File entry, 80 bytes each

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Name (full hash) |
| `0x08` | u64 | Type (full hash) |
| `0x10` | u64 | Offset of the main part |
| `0x18` | u64 | Offset in `.stream` |
| `0x20` | u64 | Offset in `.gpu_resources` |
| `0x28` | u64 | Running total of the rounded main sizes before this file |
| `0x30` | u64 | Running total of the rounded graphics sizes before this file |
| `0x38` | u32 | Size of the main part |
| `0x3C` | u32 | Size of the stream part |
| `0x40` | u32 | Size of the graphics part |
| `0x44` | u32 | Main alignment |
| `0x48` | u32 | Graphics alignment |
| `0x4C` | u32 | Index, usually the position in the table |

## Rules every shipped archive follows

- Entries are sorted by type hash, then by name hash. The type table uses the same order.
- Most types align to 16 (main) and 64 (graphics). `shader_library` and `flow` use 256 for both.
- The first main part starts on a multiple of 256.
- Graphics parts start on multiples of 64, or 256 for the two types above. Stream parts use 16.

Follow these when writing an archive. Whether the game needs all of them has not been tested one by one.

## Not known

- The meaning of the 20 bytes at `0x0C`. Tools that write patches copy them from an existing archive.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/archive.go](https://github.com/xypwn/filediver/blob/master/stingray/archive.go)
2. Sorting, alignment and size rules: own measurement over every archive of both builds (164,575 of 164,575 entries match)

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | **Archives** · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
