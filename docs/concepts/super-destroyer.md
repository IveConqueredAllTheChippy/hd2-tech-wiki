---
title: "How the Super Destroyer is built"
description: "The ship is three big levels and a small one, with upgrades switched by tags."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-30
picture: pictures/hangar.jpg
sources:
  - "Own reading of the ship's level files"
  - "Assembled in Blender: 2,025 placements, all six upgrade tracks run through levels 0 to 6"
---
# How the Super Destroyer is built

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**How the Super Destroyer is built**{ .infobox-title }

![](../assets/pictures/hangar.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

The ship is not one model. It is a stack of [levels](../formats/level.md) in one shared coordinate frame: +Y toward the bow, Z up, in metres.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="photo" markdown="span">![The bridge of the Super Destroyer](../assets/pictures/bridge.jpg)<figcaption>The bridge, rebuilt in Blender from the level files.</figcaption></figure>

| Level | Units | Holds |
|---|---|---|
| `content/levels/ship_hub`, which holds both hangars as levels inside it | 647 | Spawn points, cameras, sound, guns, the lower vehicle deck, event decorations |
| `content/env_ship/prefabs/hangar_static` | 732 | Walls, signs, lights, bridge upgrades |
| `content/env_ship/prefabs/hangar_dynamic` | 590 | Doors, crew spots, flags, most other upgrades |
| `content/levels/ship_hub_customization/stratagem_hero` | One prefab | The arcade machine |

A viewer has to follow the placement of the hangars inside `ship_hub`. It moves them 4 m back.

Two of them sit in a folder called `prefabs` and are levels all the same.

## Upgrades

**Every version of every upgrade is always placed.** Tags on the placed object decide what shows.

<figure class="photo" markdown="span">![The Eagle bay with crates, bombs and forklifts](../assets/pictures/eagle-bay.jpg)<figcaption>The Eagle bay with every upgrade shown.</figcaption></figure>

| Tag | Meaning |
|---|---|
| `ship_module_visibility_on` = `hangar;3` | Shown from hangar level 3 up |
| `ship_module_visibility_off` = `hangar;3` | Hidden from hangar level 3 up |
| `rank_show`, `rank_hide` | Shown or hidden from a player level |
| `prog_show`, `prog_hide` | Probably: shown or hidden once a stratagem is owned |

The modules are bridge, hangar, guns, engineering, robotics and logistics.

!!! note "The misspellings are real"
    `ship_modulle_visibility_off` and `ship_module_visible_off` also appear in the files. They look meant the same way, so a reader should accept all three.

With no upgrades, 1,121 meshes are visible. With all of them, 1,495.

## Events

`liberty_day` and `festival_of_reckoning` are layers in the level files. They are off unless the event runs.

## Material swaps

161 material slots are swapped on placed objects. About 40 of the ship's 224 materials appear only as swaps, so a list made from the units alone misses them.

<!-- page-foot:start -->
## Sources

1. Own reading of the ship's level files
2. Assembled in Blender: 2,025 placements, all six upgrade tracks run through levels 0 to 6

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · **The Super Destroyer** · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
