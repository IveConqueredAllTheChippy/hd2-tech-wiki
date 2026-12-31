---
title: "Format changes by build"
description: "The updates that broke tools, and what changed in the files."
type: format
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-31
picture: icons/warp-pack.svg
sources:
  - "Comparison of saved builds with [Norftech-HD2-Archive](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Archive)"
  - "Bundle support: [Filediver](https://github.com/xypwn/filediver/blob/master)"
---
# Format changes by build

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Format changes by build**{ .infobox-title }

![](../assets/icons/warp-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Only changes somebody has checked are listed. For the official notes of each build, see [Patch by patch](patches.md). A build that is missing here may still have changed something.

| Build | What changed | Effect on tools |
|---|---|---|
| 2024-02-12 to 2024-03-06 | The order of the skeleton map in [units](../formats/unit.md) | Models from the very first builds need the old order |
| 2026-01-22 | The slim install: `bundles.NN.nxa` files | Readers of plain archives find nothing. See [Slim bundles](../formats/bundles.md) |
| 2026-03-17 | Videos from `bik` to `bk2` | Players for Bink 1 no longer work. See [Bink video](../formats/bink.md) |
| 2026-04-28 | First XAML menus | See [Menus](../formats/xaml.md) |
| 2026-10-20 | [Lua](../concepts/lua.md) from LuaJIT 2.1 to Lua 5.1 (kind 2 to kind 1), and the script `wwise_flow_callbacks` removed | Readers of compiled Lua need the other format |
| 2026-12-08 | Player skeleton from 90 to 91 bones, new bone `attach_utility_slot`. 3,186 clips exported again | Animation mods made for 90 bones no longer fit |

## Changes without an exact build

| What | Before | Now |
|---|---|---|
| [Bink video](../formats/bink.md) | Bink 1 at launch, sound inside some files | Bink 2, sound in Wwise |
| [Material](../formats/material.md) version | 287 and 288 | 290, repeated shaders stored once |
| [Particle effects](../formats/particles.md) | Version `0x68` before launch | `0x73`, longer header and some longer instructions |
| Light record in a [level](../formats/level.md) | 96 bytes before launch | 112 bytes |
| [City streets](../concepts/cities-and-colonies.md) | About 12 m wide, up to 2026-11-11 | 24 m with a planted strip, seen on 2026-12-10 |
| Row in [geleta](../formats/placed-object-roles.md) | 52 bytes before launch | 68 bytes |
| Many surface names | `ice` | Many end in `_gameplay` |

## Check an update in ten minutes

1. Count files per type and compare with the [last list](file-types.md). A type that jumps or vanishes shows you where to look.
2. Read the version number at the start of a few materials, units and particle files.
3. Open one diver, one weapon, one animation and one level.
4. Write down the build even if nothing changed. "Still fine on this build" is useful.

Please [add what you find](../contribute/index.md).

<!-- page-foot:start -->
## Sources

1. Comparison of saved builds with [Norftech-HD2-Archive](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Archive)
2. Bundle support: [Filediver](https://github.com/xypwn/filediver/blob/master)

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | **Format changes** · [Patch by patch](../history/patches.md) · [Ragdolling over time](../history/ragdolls.md) · [File types by count](../history/file-types.md) · [The Backgammon playtest](../history/backgammon.md) · [Traces of older plans](../history/traces.md) · [Helldivers 1](../history/helldivers-1.md) |

</div>
<!-- page-foot:end -->
