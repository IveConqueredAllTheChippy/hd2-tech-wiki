---
title: "Editing a level safely"
description: "What must stay in order when a tool adds, moves or removes placed objects."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/engineering.svg
sources:
  - "Own reader and writer: 1,927 levels, 643 prefabs and 3,417 prefabs stored in levels are written back byte for byte"
  - "Edited levels tested in the live game, solo, on build 2026-12-10: a moved object, two added units and an added prefab all worked"
---
# Editing a level safely

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Editing a level safely**{ .infobox-title }

![](../assets/icons/engineering.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A level is full of lists that refer to units by number. Moving an object is easy. Adding or removing one shifts numbers that other lists rely on.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Rules

1. **Keep the layers in one piece.** Units of a layer lie next to each other, there is one range per layer, and together they cover every unit. An empty list is one range {0, 0, 0}.
2. **Background units come last.** They are always the last layer.
3. **Do not renumber units that others point at.** The [geleta file](../formats/placed-object-roles.md) names units by number. So do the level's own flow links, light overrides and path-finding lists.
4. **Mind the ground mode.** An object can store its height above the terrain instead of a height in the world. See [Levels](../formats/level.md#placed-objects).

Adding to the layer `Default` breaks nothing in geleta for 720 of 1,152 levels. In 210 it does, and 204 have no units in `Default`.

## A way around the numbers

- **Add** an object as a prefab with one unit. Prefabs are a separate list, so no unit number changes. The game does this itself for single units.
- **Remove** an object by moving it far below the ground.

## Tried in the game

On the ship, each on its own, with build 2026-12-10:

| Change | Result |
|---|---|
| A unit moved | Works |
| Two crates added as units at the end of `Default` | Works |
| A crate added as a stored prefab that geleta does not list | Works |

Added crates block your way. A copied fire extinguisher does not, because that model has no [physics file](../formats/physics.md#no-file-no-collision) in the game at all.

**A model the level did not have** needs more than a placement. Its files must be loaded too. See [Adding files](patch-files.md#adding-files-the-level-did-not-have).

## Not known

- What other players in the lobby see.
- Whether mission levels take edits as well as the ship does.

<!-- page-foot:start -->
## Sources

1. Own reader and writer: 1,927 levels, 643 prefabs and 3,417 prefabs stored in levels are written back byte for byte
2. Edited levels tested in the live game, solo, on build 2026-12-10: a moved object, two added units and an added prefab all worked

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · **Editing a level safely** · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
