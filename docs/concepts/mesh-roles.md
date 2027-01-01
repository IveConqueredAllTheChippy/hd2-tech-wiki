---
title: "Whole, wrecked and hidden meshes"
description: "Choosing which meshes of a unit to draw."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/patrol-vehicle.svg
sources:
  - "Visibility groups of 400 units in build 2026-12-10"
  - "Unlisted meshes: found while assembling the Super Destroyer"
---
# Whole, wrecked and hidden meshes

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Whole, wrecked and hidden meshes**{ .infobox-title }

![](../assets/icons/patrol-vehicle.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A unit often holds more meshes than you ever see at once: the intact version, the wreck, far-away versions, shadow helpers and collision shapes. Drawing all of them gives a mess.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Rules, in order

1. **Only meshes the unit lists.** A shared [geometry group](../formats/geometry-group.md) also holds meshes the unit does not use. In 98 of the ship's units, drawing those put stretched white walls through the room.
2. **One distance level.** Take the nearest from the unit's distance table. Do not guess from mesh names, because many are unknown.
3. **Leave out helpers.** Shadow and collision meshes have [their own base shaders](../rendering/props.md#hide-these-first). Material names such as `m_shadow`, `m_collision` and `deformable_terrain_prevention` mean the same. A normal mesh can have one such group, so leave out the group and keep the mesh. The [flags](../formats/unit.md#mesh-record) help too: `0x1` is drawn, `0x2` casts a shadow, and a mesh with only `0x100` just tramples the grass.
4. **Choose whole or wrecked** by the name of the visibility group.

## Do not trust the hidden flag for wrecks

Wreck groups are often marked hidden at the start, but not always:

| Group | Marked hidden at the start |
|---|---|
| Whole | 0 of 1,951 |
| Wrecked | 319 of 425 |

So a quarter of the wreck meshes would show if you went by the flag. Go by the group's name instead.

## Units with no meshes

A few units list no meshes at all. They are anchors, or something else fills them in while the game runs. An empty result can be correct.

<!-- page-foot:start -->
## Sources

1. Visibility groups of 400 units in build 2026-12-10
2. Unlisted meshes: found while assembling the Super Destroyer

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · **Intact, wrecked and helper meshes** · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
