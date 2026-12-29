---
title: "Prefabs"
description: "Reusable groups of placed units."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/engineering.svg
sources:
  - "Layout: [Filediver, stingray/prefab/prefab.go](https://github.com/xypwn/filediver/blob/master/stingray/prefab/prefab.go)"
  - "Own reader and writer: 643 prefabs and 3,417 prefabs stored in levels of build 2026-12-10, written back byte for byte"
  - "Nesting: seen while assembling the Super Destroyer"
---
# Prefabs

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Prefabs**{ .infobox-title }

![](../assets/icons/engineering.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A `prefab` is a group of placed units that can be reused in many [levels](level.md). Prefabs can contain other prefabs.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

The header is `0x38` bytes. After the version comes a flag that says "the root is a random choice", then the name and a row of offsets.

| Offset | What | Size of an entry |
|---|---|---|
| `0x08` | Name (full hash) | |
| `0x10` | Units | 112 bytes |
| `0x14` | Effects | 80 |
| `0x18` | Nested prefabs | 72 |
| `0x1C` | Trees | 56 |
| `0x20` | Named values for scripts | |
| `0x24` | Choices | 12: weight, number, kind |
| `0x28` | Groups | 60 |
| `0x2C` | Sets of material swaps | |
| `0x30` | Links | |

The unit list is a count, then one offset per unit, counted from the start of the list. Each record holds an id, the unit, a name, position, rotation and scale, then the up direction and [ground mode](level.md#placed-objects). The other lists are a count, the number 8, and the entries.

## Random prefabs

A prefab can roll dice. If its root is a random choice, the game picks one choice of the first group by weight. A choice is one of six kinds: 0 unit, 1 effect, 2 tree, 3 prefab, 4 group, 5 another random choice. Every prefab stored inside a current level is of this kind.

An importer that places everything shows all the options on top of each other. Roll the dice with a fixed seed, such as the prefab's name, and the scene looks the same each time.

**Trees** in a prefab are 56 bytes: the tree, position, scale, rotation, then [ground mode](level.md#placed-objects) at `0x2C` and up direction at `0x30`.

## Things to know

- **Follow nesting all the way down.** Importers that go one level deep lose pieces.
- **A folder called `prefabs` proves nothing.** Two of the Super Destroyer's main parts live in a `prefabs` folder and are levels. Trust the file type.
- **Editing?** See [Editing a level safely](../concepts/editing-levels.md).

## Not known

- A few numbers in the unit record, and what the links are for.
- Whether the game accepts an edited `prefab` file. A new prefab stored inside a level [works](../concepts/editing-levels.md#tried-in-the-game).

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/prefab/prefab.go](https://github.com/xypwn/filediver/blob/master/stingray/prefab/prefab.go)
2. Own reader and writer: 643 prefabs and 3,417 prefabs stored in levels of build 2026-12-10, written back byte for byte
3. Nesting: seen while assembling the Super Destroyer

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · **Prefabs** · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
