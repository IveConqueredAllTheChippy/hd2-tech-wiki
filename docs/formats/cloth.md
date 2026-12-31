---
title: "Cloth"
description: "Capes and flags are simulated by Havok cloth. The files describe themselves."
type: format
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-31
picture: pictures/cape.jpg
sources:
  - "Own reader: all three cloth files of build 2026-12-10, and four of an older build. No triangle points past the last point"
---
# Cloth

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Cloth**{ .infobox-title }

![](../assets/pictures/cape.jpg){ .infobox-photo }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `cloth` file is a complete Havok cloth setup in an engine wrapper. The current build has three: two capes and a flag. The cape you see is a separate mesh that follows this simulated one.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Wrapper

| Offset | Meaning |
|---|---|
| `0x40` | Name (full hash) |
| `0x48` | The tag `CR2` |
| `0x50` | Source scene: offset, size, 0, 0 |
| `0x60` | Skeleton, same form |
| `0x70` | Authoring setup, same form |
| `0x80` | Colliders, same form |
| `0x108` | Number of simulated cloths |
| `0x110` | For each: name hash, offset, size |

Each part is a Havok 2019.1 tagfile that names its own fields, like the ones in [collision files](physics.md#geometry).

## The three files

| File | Points | Triangles |
|---|---|---|
| `medium_cape` | 984 | 1,830 |
| `shock_trooper_cape` | 943 | 1,755 |
| `melee_flag` | 112 | 182 |

These are the numbers of the most detailed version. A cape has six versions: three levels of detail, each with and without a backpack. `medium_cape` goes from 984 to 441 to 142 points.

## Physics

| Setting | Value |
|---|---|
| Gravity | 9.81 |
| Damping | 0.70, with a backpack 0.80, far away 0.88 |
| Points fixed at the shoulders | 130 of 984 |
| Limits | Distance, stretch, bend, volume and range |

The body is 16 to 20 capsules plus a convex chest and head, each tied to a named bone. Capes also collide with the knife and the sample pouch. The flag collides with nothing.

## Which armour uses which

An armour kit names its cape model. Nearly all heavy armours use `shock_trooper_cape`, the others `medium_cape`. Behind the upper back the body shapes of the heavy one reach 3 to 4 cm further out.

## For tool writers

- Moving only the visible cape leaves the simulated one, and its collisions, where they were.
- Capsule sizes and bones are readable, so a tool can warn when a bigger chest or backpack would poke through the cape.
- Numbers can be changed in place, without writing a new cloth: `radius` in the particle data is how far a point keeps from the body, and `maximumDistance` in the range limits is how far it may go near the shoulders. Not tried in the game yet.
- The setup that Havok's own cloth editor works from is still in every file. Making a new cloth still needs a tool that can write Havok cloth.

<!-- page-foot:start -->
## Sources

1. Own reader: all three cloth files of build 2026-12-10, and four of an older build. No triangle points past the last point

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · **Cloth** |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
