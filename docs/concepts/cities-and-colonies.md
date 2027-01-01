---
title: "Cities, factories and colony towns"
description: "Streets drawn by hand, buildings by chance: how built-up maps differ from countryside."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2027-01-01
picture: pictures/city.jpg
sources:
  - "The street plans of build 2026-12-10, read twice by different people and compared"
  - "The steps of the map builder: read from the builds of August 2023 and March 2026, not from today's"
  - "Colony blocks: measured in the level files of build 2026-12-10"
  - "Rebuilt for Sample Mission in [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition). No map has been compared with the running game"
---
# Cities, factories and colony towns

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Cities, factories and colony towns**{ .infobox-title }

![](../assets/pictures/city.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

A Super Earth city is halfway between a hand-made level and a random one. **The streets are drawn by hand. The buildings are drawn by chance.** An Automaton megafactory works the same way. A colony has no such plan: it is a normal countryside map with walled towns in it.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

<figure class="photo" markdown="span">![A few city blocks with towers, billboards and wide streets](../assets/pictures/city.jpg)<figcaption>City blocks made from the game's own plan and buildings with Sample Mission in [Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition). Not a screenshot of the game.</figcaption></figure>

## Five kinds of map

Each region of a planet can hold several recipes side by side:

| Kind | Map |
|---|---|
| Nature | The [normal mission map](mission-maps.md) |
| Colony | Countryside with walled towns |
| City | Super Earth city |
| Cave | Underground |
| CyborgFactory | Automaton megafactory |

The names are from the game. That each belongs to the recipe we think it does follows from their order and was not proven.

## The street plan

There are 7 city plans and 8 factory plans in use. A plan is only a list: the **middle of each block**, and for many blocks the width of the street around it. A small second picture says which district lies where.

A block is all the ground that is nearer to its own middle than to any other middle, less half a street on every side. Mathematicians call this a **Voronoi diagram**. That is why the blocks are neat squares where the middles stand in a grid, and odd shapes where they don't.

<figure class="photo" markdown="span">![Seven street plans with blocks in the colours of their districts](../assets/pictures/city-plans.jpg)<figcaption>The seven city plans, north up, 2048 m on each side. Each colour is a district, the darkest ground belongs to none. Names are the game's own.</figcaption></figure>

<figure class="photo" markdown="span">![Eight factory plans](../assets/pictures/factory-plans.jpg)<figcaption>The eight megafactory plans. A mission only uses part of the field.</figcaption></figure>

To build the blocks yourself, for a point P with nearest middle A:

```text
for every other middle B:
    distance to the border = (|P - B|² - |P - A|²) / (2 × |A - B|)
P is street if the smallest of these is less than half the street width
```

### Streets grew wider

| Build | Super Earth city | Megafactory |
|---|---|---|
| Up to 2026-11-11 | About 12 m | About 12 m |
| 2026-12-10 | 24 m, with a planted strip down the middle | About 12 m |

A few blocks differ. Older plans had no width per block.

## What chance decides

1. Each district has its own groups of buildings. Large ones are set down first, small ones fill the gaps.
2. A group says how its buildings are turned: toward the nearest street, or along the longest side of the block.
3. In a city that has been fought over, some districts are swapped for damaged ones. Which ones depends on the enemy.

So two missions on the same plan share their streets but not their buildings.

<figure class="photo" markdown="span">![Factory halls, chimneys and towers between straight roads](../assets/pictures/megafactory.jpg)<figcaption>Part of a megafactory, made the same way.</figcaption></figure>

## Colony towns

A town is a patch laid round a colony place. Everything in it stands on a **grid of 32 m tiles**.

<figure class="photo" markdown="span">![A colony town from above, with houses, parked cars and marked roads](../assets/pictures/colony.jpg)<figcaption>A colony town made with Sample Mission and drawn in Blender.</figcaption></figure>

| Piece | Size in metres | Goes where |
|---|---|---|
| Wall, gate | 64 × 32 or 32 × 32, gate 64 × 32 | One side of the tile faces outside |
| Outer corner | 64 × 64 or 32 × 32 | Two sides face outside |
| End of a wall | 64 × 64 | Three sides face outside |
| Inner corner | 32 × 32 | No side, only a corner touches the outside |
| Houses | 96 × 64, 64 × 32, 32 × 32 | Inside |
| Road markings | One tile | On the streets |

- The origin of a block is the middle of a tile, and the outside is at -Y.
- Streets run where tiles meet, 11 m from kerb to kerb.
- Colony objectives and outposts lie on the same grid.
- After bugs or Automatons, walls and houses come from a damaged set.

**The outline** is tidied up with three steps. Holes are filled: an empty tile with 4 or more of its 8 neighbours filled is filled too, and a tile with fewer than 2 is dropped. Thin corridors of one tile are closed or removed. The edge is evened out. Programmers know this as a cellular automaton.

!!! warning "Our guess: the size of the towns"
    How many towns a map gets and how big they grow is **not known**. Sample Mission picks sizes that look right. The same goes for the number of gates.

## What the map builder learned since 2023

The builder is a list of named steps: 158 in August 2023, 186 in March 2026. The new ones include city roads and walls, flattening the ground under a city, moving city routes through mission blocks, colony outlines, and routes for convoys and for the Hive Lord.

## For modders

Street plans are settings, not assets. A patch file cannot move a street. Buildings, walls and houses are ordinary [levels](../formats/level.md) and [prefabs](../formats/prefab.md), and those can be changed.

## Try it

[Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) has had this since v44: **Tools, Sample Mission**, then pick a map type. Start with size 256. A city can take minutes to export and the file can reach 1 GB. It leaves out objectives and enemies.

## Not known

- How the game picks one of the plans.
- The size and number of colony towns, and which places get one.
- What a cave map is made of.
- The walls round a megafactory.
- How close any of this is to a real map. A screenshot from above would help, see [Open questions](../open-questions/index.md#things-a-screenshot-could-settle).

<!-- page-foot:start -->
## Sources

1. The street plans of build 2026-12-10, read twice by different people and compared
2. The steps of the map builder: read from the builds of August 2023 and March 2026, not from today's
3. Colony blocks: measured in the level files of build 2026-12-10
4. Rebuilt for Sample Mission in [filediver_Norftech-Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition). No map has been compared with the running game

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · **Cities, factories and colony towns** · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
