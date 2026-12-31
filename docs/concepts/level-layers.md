---
title: "Layers and biome tags"
description: "How one level holds several versions of the ground and dressing."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/list.svg
sources:
  - "Layer table and ranges: own check on 1,152 levels, 4,130 of 4,130 ranges match"
  - "Choice of layers: how our own importer does it, looked at on 15 scenes, not compared with the game"
  - "Tag names: recovered by hash. The meaning of tags is read from their names and use"
---
# Layers and biome tags

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Layers and biome tags**{ .infobox-title }

![](../assets/icons/list.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Open a level tile and draw everything in it, and you get four kinds of ground on top of each other. Each level is split into **layers**, and only some are meant to be shown together.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What a layer is

A layer is a named slice of the [level's](../formats/level.md#layer-table) objects. Because objects are stored in layer order, a layer needs only a start and an end.

- `Default` always comes first. It holds what is always there.
- `Background` holds distant scenery.
- Others carry **tags**, such as `terrain`, `desert`, `arctic`, `forest`, `swamp`, `bugs`, `cyborg` or `illuminate`.

When a mission is built, layers whose tags fit the planet, the enemy and the difficulty are added to `Default`. Difficulty tags look like `min_difficulty_4` or `max_difficulty_9`. `cyborg` means the Automatons.

Some layers have tags of another kind, such as loot or events. They stay off until game code asks for them.

## What a viewer should do

1. Draw `Default`.
2. Draw **one** layer tagged `terrain`. Offer the others in a list named by their tags.
3. Leave the rest off until the user asks for them.

Without this, ground layers fight for the same space and flicker.

## What a full importer should do

Choose a planet, an enemy and a difficulty first, then load every layer without a tag and every layer whose tags all fit. With one enemy chosen, a bot base shows one set of walls instead of three.

## The ship uses layers too

In the Super Destroyer, layers hold upgrade levels (`hangar_lvl_1` to `hangar_lvl_6`) and event decorations. See [How the Super Destroyer is built](super-destroyer.md).

## Not known

- Which tags must all match, and which are only a preference.
- Whether the engine loads other untagged layers by itself. It surely loads `Default`.
- A few tag names that are still bare numbers.

<!-- page-foot:start -->
## Sources

1. Layer table and ranges: own check on 1,152 levels, 4,130 of 4,130 ranges match
2. Choice of layers: how our own importer does it, looked at on 15 scenes, not compared with the game
3. Tag names: recovered by hash. The meaning of tags is read from their names and use

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · **Layers and biome tags** · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
