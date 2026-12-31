---
title: "Helmets and other worn parts"
description: "A helmet is a unit of its own: how it is attached, how it can move, and what it can react to."
type: concept
confidence: partly
builds: "2023-08, 2026-12-10"
verified: 2026-12-31
picture: pictures/helmet.jpg
sources:
  - "Attaching, springs and voice events: read from the August 2023 build"
  - "Tried in the live game on 2026-12-31 with asset mods: a helmet that blinks and pulls faces, three versions; voice lines that move the diver's head"
  - "Skeletons, clips and shaders: own reading of build 2026-12-10"
---
# Helmets and other worn parts

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Helmets and other worn parts**{ .infobox-title }

![](../assets/pictures/helmet.jpg){ .infobox-photo }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2023-08<br>2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A helmet or an armour part is not glued into the diver's model. It is a [unit](../formats/unit.md) of its own that hangs on the body. It can even have its own animations.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "What is proven where"
    **Proven in the live game:** worn parts are placed by joint name, a worn helmet runs its own state machine, voice lines reach the diver's body, and menus skip some shaders. **Read in the August 2023 build only:** everything else about how it works inside.

## How a part is attached

- The game spawns the part and links it **by joint name**. Every joint that has the same name as a joint of the wearer follows that joint. The others keep their own parent inside the part.
- A matched joint loses its own offset at that moment. A helmet therefore needs little more than a joint called `head`.
- Weapon parts and carried things use another way: one joint of the part on one joint of the owner.

## A helmet can move by itself

A unit whose file names a [bones](../formats/bones.md) file and a [state machine](../formats/state-machine.md) gets a running state machine of its own. Nothing asks whether the unit is worn. None of the game's 122 helmets uses this, but it works: a helmet with a face can blink and frown in a mission.

<figure class="photo" markdown="span">![The same head five times: resting, blinking, angry, crying out and happy](../assets/pictures/faces.jpg)<figcaption>Face clips of the ship's crew played on one head. Drawn with our own tool.</figcaption></figure>

Things to know when you make one:

1. **Use joint names the diver does not have.** A joint that follows the diver *and* is animated by the part moves twice.
2. **Give every detail level the same number of bones,** or set the limits to 0. Otherwise the last joints freeze at a distance. See [Bones](../formats/bones.md#detail-levels).
3. **Bring your own copies.** The crew's heads and clips are only loaded on the ship.
4. **Mind the resting pose.** The crew's resting clip has the shape of one particular head and bends all others by up to 1 cm.

## Shaders for menus

!!! warning "Invisible in the armoury"
    Menus draw with their own version of a shader, called `ui_3d`. A material whose shader has none is simply not drawn there. The mission shows it, the armoury does not.

| Shader | In menus | On a helmet |
|---|---|---|
| `character` | Yes | Works everywhere. The safe choice for heads |
| `skin_human_simple` and the armour shaders | Yes | Fine |
| `skin_human`, `eye_human_simple` | No | Missing in menus, and thin lines over the head in missions |

Changing skin and eyes to `character` cured both faults. Why `skin_human` draws those lines is not known. It marks its pixels differently from everything else a diver wears.

## The crew's faces

- The 28 heads of the ship's crew share a face skeleton of 160 animated joints, none of them part of the body.
- Their state machine has 8 layers. Resting, blinking, small movements and eye twitches run by themselves. Nine mouth shapes, eight moods and the eyes that follow you wait for a signal from the game.
- In August 2023 nobody had a fixed face. The game picked one at random from a list for each role, for example three heads for the Democracy Officer.

## What a worn part can react to

Hits, stims and emotes send an event to **the diver's body only**. No code was found that passes events on to what the diver wears. There are two ways round it.

**Springs.** Springy joints feel real movement, so walking, jumping and landing drive them. See [Springy bones](../formats/state-machine.md#springy-bones).

**The body's joints.** A helmet's joint follows the body's joint of the same name. If something moves the body's joint, the helmet's joint moves too.

### Voice lines move the body

Each voice line sends an animation event to the speaker's body when it starts:

1. an event with the name of the line, such as `exert_pain_heavy` or `exert_movement_fall_impact`. Many names also exist with `_a` at the end,
2. if the body's state machine does not know that name, one general event, `0x3E52F5C0`. Its name is not known.

The diver's state machine knows none of these, so normally nothing happens. A test mod added one layer that listens to them. In the live game the head then moved on damage, on climbing and on callouts. The shoulder joints, which were in the same clip, did not move, and we don't know why.

!!! warning "This changes every diver"
    The diver's state machine is one file. A mod that changes it affects all divers on that PC, and it clashes with any other mod that changes the same file.

**Mouths and sound.** The crew's lips follow a list of times and mouth shapes stored with the subtitles, not the sound itself. The game skips that list for divers. Loudness never reaches a model or a material, as far as we found.

## Not known

- Whether springs on a helmet work in the live game. Not tried yet.
- Whether an added layer in the diver's state machine causes trouble in co-op.
- The full list of joints the diver's body really moves.

<!-- page-foot:start -->
## Sources

1. Attaching, springs and voice events: read from the August 2023 build
2. Tried in the live game on 2026-12-31 with asset mods: a helmet that blinks and pulls faces, three versions; voice lines that move the diver's head
3. Skeletons, clips and shaders: own reading of build 2026-12-10

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · **Helmets and other worn parts** · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
