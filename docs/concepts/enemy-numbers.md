---
title: "Enemy attack numbers"
description: "Damage, armour penetration, push and blast size of enemy attacks, and why the small number can hurt more."
type: concept
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/crates.svg
sources:
  - "Numbers: the item history in the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver), which lists stats for every saved build. Build 2026-12-10 is used here"
  - "Cross-check: the push, damage and armour values match the generated damage list in [upstream Filediver](https://github.com/xypwn/filediver)"
  - "What the numbers do: see [Explosions, cover and armour](explosions-and-armour.md)"
---
# Enemy attack numbers

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Enemy attack numbers**{ .infobox-title }

![](../assets/icons/crates.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

What enemy shots and blasts carry. A diver flies when the push is 25 or more, so the push column tells you which attacks knock you down.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "One build only"
    These are the values of build 2026-12-10. How they changed is on [Ragdolling over time](../history/ragdolls.md).

## How to read the tables

| Column | Meaning |
|---|---|
| Damage | Against ordinary body parts, for one hit. Shotguns: for one pellet. Beams and arcs: see the note below |
| Durable | Against fully durable parts. Parts in between get a mix |
| AP | Armour penetration. Four numbers are for four hit angles, from straight on to grazing. One number: only the first is set, as in most blasts and swings |
| Push | Force strength. **Bold** means 25 or more, enough to throw a diver |
| Throw | Force impulse: how far something flies once it is thrown |
| Rings | Inner, outer and stagger radius of a blast in metres |

## Automatons

| Attack | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| AA Emplacement | Direct hit | 80 | 80 | 5 / 4 / 3 / 0 | **40** | 20 |  |
| Agitator, Radical | Direct hit | 65 | 65 | 4 / 4 / 3 / 3 | 15 | 10 |  |
|  | Blast | 30 | 30 | 4 | 15 | 10 | 0.5 / 1 / 1.5 |
| Barrager Tank, rocket | Direct hit | 30 | 100 | 6 / 5 / 4 / 0 | **35** | 25 |  |
|  | Blast | 400 | 400 | 5 | **40** | 100 | 2 / 10 / 20 |
| Bunker Turret, cannon | Direct hit | 80 | 80 | 5 / 4 / 3 / 0 | **40** | 20 |  |
|  | Blast | 65 | 65 | 3 | 15 | 20 | 1 / 3 / 5 |
| Bunker Turret, machine gun | Direct hit | 60 | 20 | 4 / 3 / 3 / 0 | 20 | 15 |  |
| Cannon Turret and tank cannon | Direct hit | 1500 | 1500 | 6 / 5 / 5 / 0 | **60** | 30 |  |
|  | Blast | 100 | 100 | 4 | **50** | 70 | 1.2 / 6 / 8 |
| Factory Strider, machine guns | Direct hit | 35 | 6 | 2 / 2 / 1 / 0 | 10 | 15 |  |
| Heavy machine gun on tanks | Direct hit | 60 | 20 | 4 / 3 / 3 / 0 | 20 | 15 |  |
| Machine gun on tanks | Direct hit | 35 | 6 | 2 / 2 / 1 / 0 | 10 | 15 |  |
| Mortar Emplacement | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Blast | 200 | 200 | 4 | **50** | 40 | 1.2 / 6 / 8 |
| Reinforced Scout Strider, rocket | Direct hit | 30 | 100 | 6 / 5 / 4 / 0 | **35** | 25 |  |
|  | Blast | 400 | 400 | 5 | **40** | 100 | 1 / 5 / 9 |
| Rocket Devastator | Direct hit | 30 | 100 | 6 / 5 / 4 / 0 | **35** | 25 |  |
|  | Blast | 70 | 70 | 4 | **30** | 40 | 0.65 / 1.65 / 3.15 |
| Trooper jump pack, when it blows up | Blast | 130 | 130 | 3 | 20 | 40 | 2 / 3 / 3 |
| Officer jump pack, when it blows up | Blast | 500 | 500 | 4 | **40** | 40 | 3 / 5 / 5 |
| Vox Engine, cannon | Direct hit | 60 | 60 | 6 / 5 / 4 / 0 | **40** | 25 |  |
|  | Blast | 50 | 50 | 4 | 20 | 15 | 1.2 / 6 / 8 |
| Vox Engine, rocket | Direct hit | 30 | 100 | 6 / 5 / 4 / 0 | **35** | 25 |  |
|  | Blast | 180 | 180 | 5 | 10 | 15 | 1.5 / 5 / 5 |
| War Strider, launcher | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Blast | 200 | 200 | 4 | **50** | 40 | 0.6 / 3 / 5 |

The War Strider needs care. The patch of 2025-12-02 lowered the push of its grenades from 50 to 30, but the list still ties the launcher to a blast with 50. Why the two differ is not settled.

## Terminids

| Attack | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Bile Titan | Stream | 60 | 60 | 5 / 5 / 5 / 0 | 20 | 10 |  |
|  | Splash | 85 | 85 | 6 | 0 | 0 | 1 / 2.2 / 2.5 |
| Bile Titan, gloom | Stream | 35 | 35 | 5 / 5 / 5 / 0 | 20 | 10 |  |
|  | Splash | 15 | 15 | 4 | **25** | 15 | 2.25 / 6 / 2.5 |
| Caustic Spitter | Direct hit | 15 | 15 | 4 / 4 / 4 / 0 | 0 | 0 |  |

Four more, from the list of all attacks. They are not tied to an item, so only the push is known:

| Attack | Push |
|---|---|
| Impaler, tentacle | **40** |
| Brood Commander, charge | **40** |
| Stalker, tongue | **35** |
| Bile Spewer, artillery | **30** |

## Illuminate

| Attack | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Small energy ball | Blast | 20 | 20 | 3 | 10 | 10 | 0.75 / 1.5 / 2 |
| Large energy ball | Blast | 250 | 250 | 4 | **50** | 80 | 3 / 5 / 7 |

The names of the two balls describe what they look like. Which enemies throw them was not checked for each one.

## What stands out

- **Direct hits and blasts are different attacks.** A Bunker Turret's blast no longer throws you, with 15. Its shell does when it hits you, with 40.
- **The Rocket Devastator throws you either way,** with 35 and 30. Its blast is small, so a miss by 2 m does nothing.
- **Machine guns do not throw.** They have 10 to 20.
- **A tank cannon** does 1,500 on a hit and only 100 with its blast. The blast still has a push of 50 out to 6 m.

## Does armour help against being thrown?

Hardly. A hit that fails against your armour has no push, but 322 of the 337 attack entries with 25 or more have an armour penetration of 2 or higher. See [Armour is a switch for the push](explosions-and-armour.md#armour-is-a-switch-for-the-push).

## Not known

- Damage of most claws, bites and charges.
- Attacks of the enemies that are not listed.
- Whether an armour passive lowers the push before or after the test against 25.

<!-- page-foot:start -->
## Sources

1. Numbers: the item history in the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver), which lists stats for every saved build. Build 2026-12-10 is used here
2. Cross-check: the push, damage and armour values match the generated damage list in [upstream Filediver](https://github.com/xypwn/filediver)
3. What the numbers do: see [Explosions, cover and armour](explosions-and-armour.md)

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · **Enemy attack numbers** · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
