---
title: "Open questions"
description: "What nobody here has solved yet, and where to start."
type: question
confidence: unknown
builds: "2026-12-10"
verified: 2026-12-31
sources:
  - "Collected from the Not known part of every page"
---
# Open questions

<!-- page-info:start -->
<div class="infobox unknown" markdown>

**Open questions**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | Open question |
| How sure | [Not solved](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

If you can answer one of these, or show that a claim here is wrong, please [send it in](../contribute/index.md). Half an answer with a check is worth more than a full guess.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Whole file types

| Type | Files | Where it stands |
|---|---|---|
| `ik_skeleton` | 12 | Inverse kinematics. In an older build: two bone counts at `0x24` and `0x28`, a Havok size at `0x2C`, two lists from `0x48` that link its bones to the unit's, then a Havok skeleton. Not checked on current files |
| `speedtree` | 563 | Tools export them, but nobody has written the layout down |

## Parts of known formats

| Question | Page |
|---|---|
| What do the unnamed vertex channels hold? | [Vertices and indices](../formats/mesh-data.md) |
| What are the second fine layer and the lens cut-out in the colour tables? | [Colour tables](../rendering/colour-tables.md) |
| What controls stitching on capes? | [Capes](../rendering/capes.md) |
| What changed in Bink 2 revision `n`? | [Bink video](../formats/bink.md) |
| What are the twenty unknown bytes in an archive header? | [Patch files](../concepts/patch-files.md) |
| What does the new distance in an effect header do? | [Particle effects](../formats/particles.md) |
| Do the springy bones of a worn part work in the live game? | [Helmets and other worn parts](../concepts/worn-parts.md) |
| Which attack entry does each launcher of the War Strider use? | [Enemy attack numbers](../concepts/enemy-numbers.md) |
| Do blasts, armour and knockback still work as in August 2023? | [Explosions, cover and armour](../concepts/explosions-and-armour.md) |
| How does the game draw the zones and paths of a mission? | [Mission maps](../concepts/mission-maps.md) |
| How does the game pick a street plan, and how big do colony towns get? | [Cities, factories and colony towns](../concepts/cities-and-colonies.md) |
| Which general event does a voice line send, `0x3E52F5C0`? | [Helmets and other worn parts](../concepts/worn-parts.md#voice-lines-move-the-body) |
| Are light, fog and water still drawn as in August 2023? | [Light](../rendering/light-and-frame.md), [Fog and water](../rendering/fog-and-water.md) |

## Things a screenshot could settle

These need no code, only a picture from normal play next to a render of the same thing.

- Bare skin in each skin tone, in plain daylight.
- An armour with camo, next to its rebuilt material.
- A particle effect such as an explosion, next to a viewer's version.
- A mossy rock, or a bug rock with golden veins. It decides [how rock colours are stored](../rendering/world.md#not-known).
- A Super Earth city from above, next to [its street plan](../concepts/cities-and-colonies.md#the-street-plan). The same for a colony town, to see how big it is.
- The edge of a lamp's light on a plain wall, next to [the falloff formula](../rendering/light-and-frame.md#lamps).
- A mission seen from above, next to a sample map of the same kind. See [How a mission map is built](../concepts/mission-maps.md).

## Things a quick test in play could settle

- Does cover stop the push of a blast, or only the damage? See [how to test it](../concepts/explosions-and-armour.md#how-to-test-it).
- Does an original sound still play after a mod replaced it? Note the weapon. See [the same sound in two banks](../formats/sound-events.md#the-same-sound-in-two-banks).

## Names

About 5,000 files, counted over all saved builds, still have only a hash. The largest groups are materials (about 1,600), animations (1,300) and textures (1,100). About 3,300 sound names are open too. See [How names are found](../concepts/finding-names.md).

<!-- page-foot:start -->
## Sources

1. Collected from the Not known part of every page

<!-- page-foot:end -->
