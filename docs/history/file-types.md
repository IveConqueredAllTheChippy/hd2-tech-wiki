---
title: "File types and counts"
description: "The main file types in the current build, how many there are, and what can read them."
type: format
confidence: confirmed
builds: "2026-12-08"
verified: 2026-12-30
picture: icons/crates.svg
sources:
  - "Own count of build 2026-12-08: 83,866 files in 47 types"
  - "Support as of December 2026 in [Filediver](https://github.com/xypwn/filediver/blob/master) and [our fork](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition)"
---
# File types and counts

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**File types and counts**{ .infobox-title }

![](../assets/icons/crates.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-08 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Build 2026-12-08 holds 83,866 files in 47 types. Use the counts to spot what an update moved.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Readable, and exports to common formats

| Type | Files | Page |
|---|---|---|
| `texture` | 17,664 | [Texture](../formats/texture.md) |
| `wwise_stream` | 17,008 | [Wwise audio](../formats/wwise.md) |
| `material` | 10,412 | [Material](../formats/material.md) |
| `unit` | 8,138 | [Unit](../formats/unit.md) |
| `level` | 1,927 | [Levels](../formats/level.md) |
| `prefab` | 643 | [Prefabs](../formats/prefab.md) |
| `speedtree` | 563 | No page yet |
| `wwise_bank` | 466 | [Wwise audio](../formats/wwise.md) |
| `strings` | 265 | [Strings](../formats/strings.md) |
| `xaml` | 132 | [Menus](../formats/xaml.md) |
| `geometry_group` | 12 | [Geometry group](../formats/geometry-group.md) |
| `ttf`, `otf` | 21 | Ordinary fonts |

## Readable as data

| Type | Files | Page |
|---|---|---|
| `animation` | 11,286 | [Animation](../formats/animation.md) |
| `package` | 3,759 | [Packages](../formats/packages.md) |
| `bones` | 706 | [Bones](../formats/bones.md) |
| `state_machine` | 470 | [State machine](../formats/state-machine.md) |
| `shading_environment` | 67, mappings included | [Skies and shields](../rendering/skies-and-shields.md) |

## Only a few tools

Most tools skip these. [Our fork](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) reads most of them since version 43 of December 2026.

| Type | Files | What is known |
|---|---|---|
| `physics` | 4,901 | [Collision shapes](../formats/physics.md) |
| `particles` | 3,176 | [Particle effects](../formats/particles.md) |
| `shader_library` | 912 | [Shaders](../formats/shaders.md) |
| `bk2` | 191 | [Bink video](../formats/bink.md) |
| `camera_shake` | 122 | [Camera shake](../formats/camera-shake.md) |
| `ragdoll_profile` | 85 | [Ragdolls](../formats/ragdoll.md) |
| `font` | 22 | [Fonts](../formats/font.md) |
| `ik_skeleton` | 12 | [Open question](../open-questions/index.md) |
| `cloth` | 3 | [Cloth](../formats/cloth.md) |
| `texture_atlas` | 3 | [Texture atlases](../formats/texture-atlas.md) |

The rest are small helper types with a handful of files each. Several are on [Small helper tables](../formats/small-tables.md).

<!-- page-foot:start -->
## Sources

1. Own count of build 2026-12-08: 83,866 files in 47 types
2. Support as of December 2026 in [Filediver](https://github.com/xypwn/filediver/blob/master) and [our fork](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition)

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Format changes](../history/format-changes.md) · [Patch by patch](../history/patches.md) · [Ragdolling over time](../history/ragdolls.md) · **File types by count** · [The Backgammon playtest](../history/backgammon.md) · [Traces of older plans](../history/traces.md) · [Helldivers 1](../history/helldivers-1.md) |

</div>
<!-- page-foot:end -->
