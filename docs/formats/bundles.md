---
title: "Bundles (.nxa)"
description: "How current builds pack archives into compressed bundles."
type: format
confidence: confirmed
builds: "2026-01-22 to 2026-12-10"
verified: 2026-12-29
picture: icons/supply-vehicle.svg
sources:
  - "Layout: [Filediver, stingray/slim_edition.go](https://github.com/xypwn/filediver/blob/master/stingray/slim_edition.go)"
  - "Dates: comparison of archived builds"
---
# Bundles (.nxa)

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Bundles (.nxa)**{ .infobox-title }

![](../assets/icons/supply-vehicle.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-01-22 to 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Since 22 January 2026 the main Steam branch stores the game in compressed bundles. The archives inside are unchanged. They are cut into chunks, compressed, and shared between archives, which is why the install shrank so much.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What is in the data folder

| File | Role |
|---|---|
| `bundles.nxa` | The index: which archive is made of which chunks |
| `bundles.NN.nxa` | The chunks |
| `<archive hash>` | A few archives still have a file of their own, in the same compressed container |

All of them use the container described next. Its magic is `DSAR`.

## DSAR container

Header, 32 bytes:

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 4 bytes | `DSAR` |
| `0x04` | 4 bytes | `03 00 01 00` in every file seen |
| `0x08` | u32 | Number of chunks |
| `0x0C` | u32 | Size of the header and chunk table |
| `0x10` | u64 | Total size once unpacked |
| `0x18` | 8 bytes | Padding |

Chunk entry, 32 bytes each:

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u64 | Offset once unpacked |
| `0x08` | u64 | Offset in this file |
| `0x10` | u32 | Unpacked size |
| `0x14` | u32 | Packed size |
| `0x18` | u8 | 0 = stored, 3 = LZ4 block |
| `0x19` | u8 | Flags: 2 marks the start of a resource, 4 one that spans several chunks. Bit 1 is unknown |
| `0x1A` | 6 bytes | Padding |

## The index

Unpack every chunk of `bundles.nxa` and join them. The result starts with `DSAA`:

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 4 bytes | `DSAA` |
| `0x04` | 8 bytes | Unknown |
| `0x0C` | u32 | Number of bundle files |
| `0x10` | u32 | Number of archive files |
| `0x14` | 4 bytes | Padding |

Then one 24-byte record per archive file: size (u64), offset of its name (u32), number of pieces (u32), offset of its piece list (u64). After those come the offsets of the bundle file names. Names end with a zero byte.

A piece is 16 bytes: offset in the archive (u32), 4 bytes padding, unpacked offset in the bundle (u32), 3 bytes padding, bundle number (u8).

## Reading one archive

1. Find its record in the index.
2. For each piece, pick the bundle by number.
3. Find the chunk whose unpacked offset equals the piece's bundle offset.
4. Unpack it and copy it to the piece's archive offset.

`.stream` and `.gpu_resources` files have their own records.

!!! tip "Updates touch every bundle"
    Nearly every patch rewrites all bundle files, even when little inside has changed. To compare two builds, compare assets, not bundle files.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/slim_edition.go](https://github.com/xypwn/filediver/blob/master/stingray/slim_edition.go)
2. Dates: comparison of archived builds

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · **Bundles (.nxa)** · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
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
