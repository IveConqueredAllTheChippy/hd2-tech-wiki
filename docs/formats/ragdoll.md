---
title: "Ragdolls"
description: "The physics body of a character: which shape follows which bone, and how far joints bend."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/robotics.svg
sources:
  - "Own reader: all 85 ragdoll profiles of build 2026-12-10 open without an error"
  - "The sizes, weights and counts below are from 50 profiles of an older build"
---
# Ragdolls

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Ragdolls**{ .infobox-title }

![](../assets/icons/robotics.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A `ragdoll_profile` describes the body a character gets when physics takes over: solid shapes, the joints between them, and which bone each shape moves.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What is inside

- **Four Havok blocks**, stored as [self-describing tagfiles](physics.md#geometry): the ragdoll, the animation skeleton, and two maps between them, one each way. They carry their own field names, so joint limits, weights and shapes can be read without guessing.
- **A table that links bodies to bones.** Each physics body names a bone and a unit node. The list from bone to body can be longer than the bone list and is then filled up with -1.
- **A group mask** for every bone.
- **Named profiles** with their controllers. Names seen: `default`, `ragdoll`, `powered`.
- **Default material and collision names**, such as `flesh_bug`, `flesh` and `metal`.

## Typical numbers

| Thing | In 50 profiles |
|---|---|
| Bodies | 1,115: 683 capsules, 214 boxes, 188 hulls, 13 spheres, 17 meshes |
| Weight of one body | 2.8 to 21,284 kg |
| Joints | 1,035 with twist, cone and plane limits, 18 hinges, 12 breakable |

The Bile Titan has 26 bodies, and one piece of its leg weighs about 4 tonnes.

## Who starts it

A [state machine](state-machine.md) state of kind 4 or 5 starts or switches the ragdoll and names the setup and the profile.

## When the game uses it

Divers can go into their ragdoll while alive. Walking enemies only get theirs when they die. Why, and what it takes to throw a diver, is on [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md).

## Not known

- The last table, which looks like rules for switching between profiles.
- What each kind of controller does exactly.

<!-- page-foot:start -->
## Sources

1. Own reader: all 85 ragdoll profiles of build 2026-12-10 open without an error
2. The sizes, weights and counts below are from 50 profiles of an older build

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · **Ragdolls** · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
