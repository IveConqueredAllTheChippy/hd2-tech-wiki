---
title: "Animations"
description: "How one animation clip is stored: tracks, packed values and keys."
type: format
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-31
picture: icons/jump-pack.svg
sources:
  - "Layout: [Filediver, stingray/animation](https://github.com/xypwn/filediver/blob/master/stingray/animation/animation.go)"
  - "Double storage and float keys: own decoding of every clip in builds 2024-02-08, 2025-12-05 and 2026-12-08"
  - "All 11,286 clips of build 2026-12-10 read to their end marker. 3,859 exported clips of 7 units match the game's keys within 0.5 mm"
  - "Order of the keys: found by writing the vehicle clips of three builds back. All values were kept, most files were the same byte for byte"
---
# Animations

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Animations**{ .infobox-title }

![](../assets/icons/jump-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

An `animation` is one clip. It stores a first pose for every bone and then a stream of keys, each for one bone and one property.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Header

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Version |
| `0x04` | u32 | Number of bones |
| `0x08` | f32 | Length in seconds |
| `0x0C` | u32 | File size |
| `0x10` | u32 | Number of float tracks |
| `0x14` | u32 | Number of beats (named moments) |

Then come the beats (f32 time, u32 name), the names of the float tracks (u64), a u16 that is always 1, three bits per bone that say whether its position, rotation and scale start out packed (padded to 16 bits), the first pose, the first values of the float tracks, and the keys.

The whole clip is stored **twice** in every file, in every build since launch. That is normal and not damage. In the second copy the size field is 0.

## Packed values

| Property | Size | Unpacking |
|---|---|---|
| Position | 3 × u16 | (value - 32767) × 10 / 32767, in metres |
| Rotation | u32 | See below |
| Scale | 3 × u16 | The same formula as position |

**Rotation** is a quaternion without its largest part. The lowest 2 bits say which part is missing. The other three are 10 bits each: (value - 512) / 512 × 0.75. The missing part is the square root of 1 minus the squares of the others.

**Scale** used to be read by most tools as 1 plus a half-precision number. Both ways give about 1 for an ordinary clip, so the mistake hid for a long time. The position formula is right: with it, the enemy that a Magus drains is pulled up and shrinks away. Scale that is not packed can go far past 10.

## Keys

A packed key starts with 16 bits:

| Bits | Meaning |
|---|---|
| 14 to 15 | 1 = scale, 2 = position, 3 = rotation, 0 = extended |
| 4 to 13 | Bone number |
| 0 to 3 | Upper 4 bits of the time |

Bone number `0x3FF` means that the real number is that plus the next u32. No current clip needs it.

The next 16 bits are the rest of the time. Time is in milliseconds, 20 bits in all.

Extended keys put a kind in the first 16 bits:

| Kind | Meaning |
|---|---|
| 2 | A named moment. Its time may lie past the end of the clip |
| 3 | End of the clip. Nothing follows |
| 4, 5, 6 | Position, rotation or scale, not packed |
| 7 | A value for a float track |

Every kind but 3 is followed by a u32 (bone or name) and an f32 time. Readers that skip kind 7 lose whole clips.

## The order of the keys

A player reads the keys in one go, so each must come before it is needed. The rule, for a tool that writes clips:

- A key comes when playback passes the key **two places before it** in the same track. The first two keys of a track come at once.
- Sort by that time in whole milliseconds. Within the same millisecond: named moments, scales, rotations, positions, then by bone number.
- Named moments at time 0 come first of all.

## Playing a clip

- Look up tracks through the [bones](bones.md) file, not by node number.
- Additive clips are added on top of another pose. The [state machine](state-machine.md) marks which ones they are.
- Between keys the pose follows a smooth curve, not a straight line.

The formulas are on [How clips are played](../concepts/playback.md).

## Clips made for an older skeleton

About two dozen clips of the diver and the Illusionist tear the model apart. Their tracks do match today's bones one to one by name. But the bones of the old skeleton were **turned differently**.

One fixed turn C for each bone repairs them:

`new = C(parent)⁻¹ × old × C(bone)`

C follows from the places of the child bones in both skeletons. The old diver skeleton also never turned the bone `boss`, which today sits halfway between hips and spine.

## Not known

- Whether any of this looks different in the running game. Exports were compared with the keys in the files, not with a recording.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/animation](https://github.com/xypwn/filediver/blob/master/stingray/animation/animation.go)
2. Double storage and float keys: own decoding of every clip in builds 2024-02-08, 2025-12-05 and 2026-12-08
3. All 11,286 clips of build 2026-12-10 read to their end marker. 3,859 exported clips of 7 units match the game's keys within 0.5 mm
4. Order of the keys: found by writing the vehicle clips of three builds back. All values were kept, most files were the same byte for byte

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | **Animations** · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
