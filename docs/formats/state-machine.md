---
title: "State machines"
description: "The file that decides which clip plays, when, and how clips blend."
type: format
confidence: partly
builds: "2026-12-08, 2026-12-10"
verified: 2026-12-29
picture: icons/guard-dog.svg
sources:
  - "Layout: [Filediver, stingray/state_machine](https://github.com/xypwn/filediver/blob/master/stingray/state_machine/state_machine.go)"
  - "Read test: all 470 state machines of build 2026-12-08 export"
  - "The field tables: first worked out on an older build, then used to read all 470 state machines of build 2026-12-10"
  - "Ideas: public Autodesk Stingray documentation on animation controllers"
---
# State machines

<!-- page-info:start -->
<div class="infobox partly" markdown>

**State machines**{ .infobox-title }

![](../assets/icons/guard-dog.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-08<br>2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A `state_machine` holds layers of states. Each state plays or blends clips, and events move a layer from one state to another. A unit names its state machine in its [header](unit.md).

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What is inside

| Part | Role |
|---|---|
| Layers | Run side by side, for example legs in one and arms in another. Each has a default state |
| Events | Names (short hashes) the game sends, such as "start firing" |
| Variables | Numbers the game sets, such as speed or aim angle, with default values |
| Bone masks | One weight per bone: how strongly a layer affects it |

The header is `0x50` bytes, all u32:

| Offset | Meaning |
|---|---|
| `0x00` | Version |
| `0x04`, `0x08` | Layers: count, offset |
| `0x0C`, `0x10` | Events: count, offset. Sorted |
| `0x14`, `0x18` | Variables: names, default values |
| `0x1C`, `0x20` | Bone masks: count, offset |
| `0x24`, `0x28` | Targets for constraints |
| `0x2C`, `0x30` | Constraints: size in bytes, offset |
| `0x34`, `0x38` | Inverse kinematics setups: size in bytes, offset |
| `0x3C`, `0x40` | Ragdoll setups: count, offset |
| `0x44`, `0x48` | Springy bones: count, offset |

## State kinds

| Number | Kind | What it does |
|---|---|---|
| 0 | Clip | Plays one clip, picked at random by weight if there are several |
| 1 | Empty | Plays nothing, so lower layers show |
| 2 | Blend | Mixes several clips by formulas that use the variables |
| 3 | Time | A variable chooses which moment of the clip to show. Turrets use this |
| 4 | Start ragdoll | Hands the body to physics |
| 5 | Stop or switch ragdoll | Ends it or picks another [profile](ragdoll.md) |

## A state's fields

| Offset | Meaning |
|---|---|
| `0x00`, `0x08` | Name (u64), kind |
| `0x0C`, `0x14` | Clips, and running weights for the random pick |
| `0x1C` | Random pick: 0 keep the clip while looping, 2 never the same twice, else pick again |
| `0x20`, `0x24` | Loops, is additive |
| `0x28`, `0x30`, `0x38` | Events, transitions, conditional transitions |
| `0x40` | Markers: time, name, and when to send them |
| `0x48`, `0x4C` | Event sent at the end, and how early |
| `0x50`, `0x58`, `0x60` | Formulas: all, start of each clip's weight, speed |
| `0x64`, `0x68` | Parts of the pose it writes: 1 position, 2 rotation, 4 scale. First for the root bone, then for the others |
| `0x6C` | Bone mask |
| `0x78` | Variable for kind 3 |
| `0x80`, `0x84` | Ragdoll setup, ragdoll profile |
| `0x88`, `0x90` | Springy bones, inverse kinematics |

!!! warning "Most states ignore scale"
    A clip can hold scale keys that the game never uses. Of 11,148 states, 10,946 write position and rotation, 194 write scale too, 7 only rotation, and 1 rotation and scale. An exporter should follow `0x68`. The root value is 0 in all of them.

## Transitions

An event's entry gives a target state, a blend time and how the two clips line up:

| Number | Line-up |
|---|---|
| 0 | Switch at once |
| 1 | Wait for the end of the clip |
| 2 | Switch at once, at the closest matching beat |
| 3 | Wait for the next beat |
| 4 | Same percentage through the clip |
| 5 | Opposite percentage |
| 6 | Start at a random time |

**Conditional transitions:** if the top bit of an event's number is set, the rest points into the list at `0x38`. An entry is a formula and a list of ranges. The first range that holds the result wins. Readers that skip these lose transitions.

## Blend formulas

Weights are small programs written as a list of 32-bit numbers. Ordinary floats are constants. Special values that are not valid numbers mark a function, a variable or the end: `0x7F800000`, `0x7F900000` and `0x7FA00000`. They run on a stack, last in, first out.

## Not known

- The inside of constraints, inverse kinematics and ragdoll setups. Constraint records also hold leftover bytes that mean nothing.
- Which numbers of a springy bone are gravity, stiffness and damping.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/state_machine](https://github.com/xypwn/filediver/blob/master/stingray/state_machine/state_machine.go)
2. Read test: all 470 state machines of build 2026-12-08 export
3. The field tables: first worked out on an older build, then used to read all 470 state machines of build 2026-12-10
4. Ideas: public Autodesk Stingray documentation on animation controllers

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · **State machines** · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
