---
title: "How a mission map is built"
description: "There is no file with the map. The game cooks it from zones, noise and building blocks."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2027-01-01
picture: icons/battlement.svg
sources:
  - "Own reading of the ground generators and the building blocks of build 2026-12-10"
  - "Rebuilt in [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) as Sample Mission. Every kind of planet gives a map, with no block missing"
  - "No map has been compared with the running game"
  - "Hand-made levels: opened from build 2026-12-10. Size of the map: read from the builds of August 2023 and March 2026"
---
# How a mission map is built

<!-- page-info:start -->
<div class="infobox partly" markdown>

**How a mission map is built**{ .infobox-title }

![](../assets/icons/battlement.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

You will not find a mission map in the files. The game makes one from a recipe while it loads: a planet has zones, a zone has rules for its ground, and ready-made building blocks are put on top. The recipe can be read, so a tool can cook a map of the same kind. [Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) does that under **Tools, Sample Mission**. It cannot give you the exact map you played.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

This page is about countryside. Cities, megafactories and colonies add streets and walls: see [Cities, factories and colony towns](cities-and-colonies.md).

## The steps

1. **Pick zones.** A region of a planet has variants, and a variant has zones with weights. Some zones allow places of interest.
2. **Shape the ground.** Each zone turns noise into height.
3. **Paint the ground.** Each zone paints its ground types in order, one over the other.
4. **Set down building blocks.** Bases, nests, rocks and woods are [levels](../formats/level.md) of their own, put down whole.
5. **Dress the planet.** Plain rocks and plants are swapped for the planet's own.

The ground is worked out on 2048 × 2048 m with one pixel per metre. Paint and height on a finished level piece are finer, one point every half metre.

**How big is it?** The field is always the same, but you play in a circle inside it. The circle starts small, larger on higher difficulties, and grows until every place of the mission fits in.

## Noise

All noise comes from one picture, `content/art_shared/textures/noise_map`, 256 × 256 pixels. `noise_id` picks the channel: 0 red, 1 green, 2 blue, 3 and up alpha. It repeats every `noise_scale` metres. The paint has no seed of its own.

## Height

- `height_noise_landscape`: noise to a power, times a height. It fades out over the 7 m next to the route, so paths stay walkable.
- `height_noise`: the same with a flat bottom and soft steps.
- On top comes a curve of heights by distance from the zone's edge.

## Paint

```
strength = noise * sharpness + mask * bias * sqrt(zone share) * (1 + sharpness) - sharpness
```

Keep it between 0 and 1. What was there before is pushed back by that much. The mask depends on the generator:

| Generator | Mask |
|---|---|
| basic | None, it works everywhere |
| route | Distance to the route |
| slope | Steepness, 0 to 90 degrees, on a softened ground |
| lakebed | A band of heights with soft edges |
| lakebed_simple | Height |
| curvature | How hollow or bulging the ground is |

How three ground types share one point is on [Renderer setup](../formats/renderer-setup.md#how-the-ground-picks-its-layers).

## Building blocks

- The number in a block's name is its **radius** in metres.
- A group of blocks has a grid, a random offset, a fill rate, an allowed overlap, a distance to the route, limits for slope and height, and a difficulty.
- In blocks of nature nearly every object follows the ground. In places of interest most objects keep their place to each other. See [ground mode](../formats/level.md#placed-objects).
- Many blocks are painted right up to their border, so the game has to fade them out.

## Maps that are not cooked

A few places are built by hand, down to the last crate:

| Level | What |
|---|---|
| `content/planet_tutorial/onboarding_tutorial_mission_02` | The whole tutorial course, about 200 m across. Only the land around it is generated |
| `content/levels/ship_hub` | [The Super Destroyer](super-destroyer.md) |
| `content/levels/main_menu` | The scene behind the main menu |
| `content/levels/arrival_travel`, `departure_travel` | The flight to and from a planet |

## What a tool has to make up

| Part | In the files? |
|---|---|
| Building blocks and the rules for placing them | Yes |
| Hills and paint of a zone | Yes |
| Outline of the zones, the paths, the spots for places of interest | No |
| The map of a mission somebody played | No |

## Not known

- How the game draws the outline of a zone and finds its paths.
- How well a cooked map matches a real one. A screenshot of a mission from above, next to a sample of the same kind, would help.

<!-- page-foot:start -->
## Sources

1. Own reading of the ground generators and the building blocks of build 2026-12-10
2. Rebuilt in [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) as Sample Mission. Every kind of planet gives a map, with no block missing
3. No map has been compared with the running game
4. Hand-made levels: opened from build 2026-12-10. Size of the map: read from the builds of August 2023 and March 2026

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · **Mission maps** · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
