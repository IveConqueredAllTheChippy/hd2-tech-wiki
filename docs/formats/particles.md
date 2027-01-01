---
title: "Particle effects"
description: "Effects as stacks of systems: what a particle starts with, how it moves and how it is drawn."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/smoke.svg
sources:
  - "Own reading of 3,061 effects of build 2026-12-10 (format version `0x73`), every one to its last byte. The one other effect of that build was not in the sample"
  - "The layout was first worked out on an older build (version `0x68`, 1,870 effects) and then corrected for today's version"
  - "76 effects of many kinds were played in our own viewer and looked right. Of all 3,061, three show nothing within a sensible time, and six have every visible part switched off. None was compared side by side with the game"
  - "Friction, bounce, distances and the rarer instructions: read from the August 2023 build on 2026-12-31. That they are the same today is likely but not proven"
---
# Particle effects

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Particle effects**{ .infobox-title }

![](../assets/icons/smoke.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

An effect is a stack of **systems**, such as smoke, sparks, a flash or a light. Each system says how many particles it may have, how a new one starts, how it moves and how it is drawn.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "How far to trust this"
    The sizes and positions are proven: every file adds up to the last byte. The meanings come from reading and from playing effects in a viewer. Those marked "guess" are guesses.

## File

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Version, `0x73` |
| `0x04`, `0x08` | f32 | Life of the whole effect in seconds, random between the two (1e10 = endless) |
| `0x0C` | f32 | New since version `0x68`: a distance, squared. 1e12 = never. Use not confirmed |
| `0x10` | u32 | Flags |
| `0x14` | u32 | Number of variables |
| `0x18` | u32 | Number of systems |
| `0x1C` | u32 | Number of names at the end of the file |
| `0x20` | u64 | Replacement effect, for when too many play or it is too far away |
| `0x28` | u32 | How many may play at once |
| `0x2C` | f32 | Maximum distance in metres |
| `0x30` | 12 bytes | 0 in every effect |
| `0x3C`, `0x40` | u32 | Sound events: start, stop |
| `0x44` | 12 bytes | 0 in all effects but one |
| `0x50` | u32 × n | Variable names (short hashes) |
| then | f32 × 3 × n | Variable default values |
| then | | The systems, one after another |
| end | u32 × n | Names the game can ask for |

Variables let the game feed in positions, for example both ends of a beam.

## System

The header is `0x108` bytes. A particle is a row of numbers, called channels here: position, velocity, age, life, random size and so on. Instructions name a channel by its byte offset inside the particle, and -1 means none.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | Most particles alive at once |
| `0x04`, `0x08` | u32 | Number of channels, bytes per particle |
| `0x0C` | u32 × 16 | Size of each channel (16 = vector, 4 = number) |
| `0x4C`, `0x50` | u32 | Position channel, velocity channel |
| `0x54`, `0x58` | u32 | Two optional vector channels, for orientation and spin |
| `0x5C`, `0x60` | f32, u32 | Friction, and the channel that changes it |
| `0x64`, `0x68` | f32, u32 | Bounce, and its channel |
| `0x6C`, `0x70` | u32 | Collision group and surface names |
| `0x74` | u32 | Bit 0 = particles collide with the world |
| `0x78` | f32 × 16 | Placement inside the effect |
| `0xB8` | f32 | Radius added when deciding if it is on screen |
| `0xBC` | u8 | Casts a shadow |
| `0xBE`, `0xBF` | u8 | Ignore the effect's position, its rotation |
| `0xC4`, `0xCC` | f32 | **New particles** only appear nearer than the first and farther than the second. Both squared |
| `0xC8`, `0xD0` | f32 | **Drawn** only nearer than the first and farther than the second. Both squared |
| `0xD4`, `0xD8` | f32 | Collision is switched off beyond the first and on again within the second. Both squared, about 60 m in nearly all |
| `0xDC`, `0xE0` | u32 | Sound events when particles appear |
| `0xE4`, `0xE8` | u32 | Start list: count, offset |
| `0xEC`, `0xF0` | u32 | Motion list: count, offset |
| `0xF8`, `0xFC` | u32 | Drawing list: count, offset |
| `0x100` | u32 | Size of the whole system |
| `0x104` | u32 | 1 for decal systems, else 0 |

An endless effect is dropped as a whole when the camera is beyond the largest of its `0xC4` and `0xC8`, and comes back when you return.

## Curves and colours

**Curve, 40 floats:** 10 key times, 10 values, 10 control times, 10 control values. Unused keys have time 10000. Time runs from 0 to 1 over the particle's life. Between two keys the value is a quadratic Bezier with the left key's control value C:

`(1 - t)² × A + 2t(1 - t) × C + t² × B`

**Colour track, 40 floats:** 10 key times, then 10 red, green, blue triples from 0 to 255. Straight blend between keys.

## Start list

Runs once for a new particle. Each instruction is a u32 number, then its fields. "Words" counts all of it in 4-byte units. A curve is 40 words.

| No. | Words | What it does | Fields |
|---|---|---|---|
| 0 | 3 | Clear a channel | channel, bytes |
| 1 | 4 | Random number | channel, min, max |
| 2 | 53 | Velocity in a cone | channel, speed min, max, angle min, max, direction, curve over the effect, world axes, variable, 2 unused |
| 3 | 4 | Position in a sphere | channel, radius min, max |
| 4 | 8 | Position in a box | channel, lowest corner, highest corner |
| 5 | 9 | The same, dropped onto the ground | as 4, collision filter |
| 6 | 4 | Random picture frame, often 0 to 65535 and taken modulo the number of frames | channel, first, last |
| 7 | 2 | Clear a vector | channel |
| 8 | 4 | Copy a channel | from, to, bytes |
| 9 | 52 | Velocity in a box | channel, two corners, curve, world axes, variable, 2 unused |
| 10 | 9 | Random direction plus a side direction | 2 channels, two corners |
| 11 | 9 | Random direction | channel, two corners, world axes |
| 12 | 11 | Position in a cylinder | channel, radius, height and angle (min, max each), 3 variables |
| 13 | 12 | The same, dropped onto the ground | as 12, collision filter |
| 14 | 53 | Velocity away from the centre | position, velocity, outward, up and sideways (min, max each), curve, world axes, variable, 2 unused |
| 15 | 4 | Random point between two variables | channel, 2 variables |
| 18 | 3 | Fixed number | channel, value |
| 19 | 5 | Fixed direction | channel, x, y, z |
| 22 | 7 | Random direction in a cone | channel, angle min, max, axis |
| 23 | 2 | Running number | channel |
| 24 | 13 | Random orientation as three axes | 3 channels, 3 angle ranges, axis |
| 25 | 14 | Random orientation plus spin | 2 channels, 3 angle ranges, axis, spin min, max |
| 26 | 3 | The previous particle's number plus a step | channel, step |
| 28 | 45 | Position in a sphere that changes over the effect | channel, unknown, radius min, max, curve |

## Motion list

Runs every frame.

| No. | Words | What it does |
|---|---|---|
| 0 | 6 | Ageing: age, second age, life, trail channel, group size |
| 1 | 4 | Move by velocity: position, velocity, multiplier |
| 2 | 48 | Move with a speed curve |
| 3 | 7 | Constant pull such as gravity: velocity, x, y, z, multiplier, local axes |
| 4 | 6 | Advance the picture: channel, first, last, loop, frames per second |
| 5 | 45 | Spin: rotation, speed, age, life, curve |
| 7 | 7 | Each particle emits into another system, per second |
| 8 | 11 | The same, per metre travelled. Used for trails |
| 9 | 57 | Pulls each particle to a point: slow wander, fixed offset and fresh jitter every frame. For lightning |
| 11 | 48 | **Steady emitter:** per second min, max, curve over the effect, target system, multiplier, velocity kept, spread, unknown. With "spread" on, the particles of one frame are strung out along the way the effect moved |
| 12 | 34 | **Burst emitter:** 10 times, 10 minimum counts, 10 maximum counts, velocity kept, target system, multiplier. Time 100 = unused |
| 13 | 4 | Emit per metre the effect moves |
| 17 | 5 | Glue particles to the effect, turning included: position, two directions (-1 = none), velocity |
| 18 | 6 | Stretch a beam between two variables |
| 19, 20 | 4, 3 | Number from a variable; multiply two numbers |
| 21 | 48 | Orbit the effect's axis |
| 25, 26 | 46, 6 | Read the world's wind; be pushed by it, with noise and drag |
| 28 | 47 | Drag: velocity, age, life, amount, curve, multiplier, flag |
| 29 | 49 | Spin the particle's axes |
| 30 | 5 | Turn the axes to face along the velocity |
| 32 | 4 | React to a hit: disappear or emit |
| 33 | 6 | Emit when the game says so: name (0 = any), target system, min, max, velocity kept. Only four names are in use |
| 34 | 50 | Tumble in 3D |
| 35 | 3 | Apply spin to an orientation |
| 36 | 65 | Each particle emits on a timeline: position, velocity, age, counter, then 10 × (time in seconds, min, max, velocity kept min, target system, velocity kept max). Time 100 = unused |
| 37 | 6 | Send a message to the game |

Sizes for the rarer ones, so a reader does not lose its place: 10 = 8, 14 = 10, 15 = 8, 16 = 3, 22 = 6, 23 = 10, 24 = 3, 27 = 46, 31 = 6. Number 27 is followed by its own data in the older version and was not needed for any current file.

The least number of particles in 12, 33 and 36 can be negative, for example -5 to 1. A result below 0 counts as 0, so that is a rare single particle.

## Drawing list

Each entry is a u32 type and then its data. Offsets are counted from the end of the type.

| | Billboard (0) | Light (1) | Mesh (2) | Quad (3) | Decal (4) |
|---|---|---|---|---|---|
| Draw back to front | `0x00` u8 | | | `0x00` u8 | |
| Material (u64) | `0x08` | none | `0x10` | `0x08` | `0x00` |
| Model | | | `0x00` u64 unit, `0x08` u32 mesh name | | |
| Vertex layout | `0x10` | `0x00` | `0x18` | `0x10` | `0x0C` |
| Bytes per particle | `0xDC` | `0xEC` | `0xE4` | `0xDC` | `0xD8` |
| Fixed part | `0x100` | `0x100` | `0xF8` | `0xF8` | `0x110` |

After "bytes per particle" come u32 values: number of instructions, start of the instructions, size of the entry, one unknown, end of the instructions. Lights and meshes have only the first three, and their instructions run to the end of the entry. "Quad" and "decal" are our own names.

After the instructions, billboards, quads and decals have a list of short hashes that ends with 0: the inputs the material must accept. A billboard can also have an **outline** (`0xF4` offset, `0xF8` number of points): a trimmed shape around the picture, so empty corners are not drawn.

**Vertex layout:** a u32 count, then 20 bytes per value: meaning, format, set, 0, 0.

| Meaning | Value |
|---|---|
| 0 | Position |
| 2, 3 | Up side and right side of the picture |
| 5 | Colour |
| 4, set 1 | Rotation |
| 4, set 4 | Picture frame |
| 4, set 5 | Age and life |
| 4, set 7 | Size |

Formats 0 to 3 are one to four floats, 4 is four bytes, and 35 is four half floats (31 in version `0x68`).

**Random orientation (start 24):** the first angle turns about Z, the second about X, the third about Y.

**Light:** `0xCC` kind (0 point, 1 spot, 4 tube), `0xD4` and `0xD8` falloff start and end × size, `0xDC` added to the size, `0xE0` brightness, `0xE4` and `0xE8` inner and outer angle in radians.

### Drawing instructions

| No. | Words | What it does | Fields |
|---|---|---|---|
| 0 | 3 | Copy a vector | channel, vertex offset |
| 1 | 4 | Fixed value | value, offset, component |
| 3 | 4 | The same value in several components | value, offset, how many |
| 4 | 47 | **Size** | random size, age, life, offset, curve, use the effect's time, axis (0 width, 1 height, 2 depth, 3 all) |
| 5 | 128 | **Colour and opacity** | age, life, opacity curve, second opacity curve over the effect, colour track, colour time, offset, format, brightness channel, brightness on |
| 6 | 4 | Copy a number | channel, offset, component |
| 9 | 8 | Fade by distance along the view | position, 2 offsets, near start, near length, far end, far length |
| 10 | 4 | Shrink to nothing when fully transparent | |
| 11 | 7 | **Stretch by speed** | velocity, size offset, speed min, max, stretch min, max |
| 13 | 3 | Copy a direction | channel, offset |
| 15 | 87 | **Light colour** | age, life, opacity curve, colour track, colour time, offset, brightness on, brightness channel |
| 16 | 8 | Turn the axes by the rotation | rotation, 2 offsets, axis, local |
| 17 | 4 | Copy age and life | age, life, offset |
| 18 | 166 | Four separate curves for red, green, blue and opacity | age, life, 4 curves, offset, flag, channel |
| 19 | 4 | Orientation to two axes | channel, 2 offsets |

How the numbers combine:

- **Size** = curve × the particle's random size.
- **Opacity** given to the shader = square root of (particle curve × effect curve). For half the opacity, the numbers in the file need a quarter.
- **Colour is not always colour.** For smoke and explosions it is data for the material. See [Effect materials](../rendering/effects.md).
- **Colour** = track / 255 × the brightness channel. With half floats it can pass 1, which is what makes effects glow.

## What changed since version 0x68

| Part | `0x68` (August 2023) | `0x73` |
|---|---|---|
| File header | `0x48` bytes | `0x50`. A new number at `0x0C` moves the counts by 4. The sound events move from `0x30` to `0x3C` |
| Motion 0 | 5 words | 6: a second age, after the first |
| Motion 8 | 7 words | 11: age, second age and life after the position, and a limit |
| Motion 11 | 47 words | 48: one more at the end |
| Motion 37 | 4 words | 6 |
| Drawing 5 and 15 | 127 and 86 words | 128 and 87: a channel for the colour's own time |
| Start 18 and 28 | not seen | new |
| Half float format | 31 | 35 |
| Fixed part of a drawing entry | | 4 bytes longer, decals 32 |

## Not known

- What the distance at `0x0C` does, and whether builds between the two versions use one of these layouts or a third.
- What the second option bit at `0x74` changes.
- The extra word in motion 11, and start instruction 28.

<!-- page-foot:start -->
## Sources

1. Own reading of 3,061 effects of build 2026-12-10 (format version `0x73`), every one to its last byte. The one other effect of that build was not in the sample
2. The layout was first worked out on an older build (version `0x68`, 1,870 effects) and then corrected for today's version
3. 76 effects of many kinds were played in our own viewer and looked right. Of all 3,061, three show nothing within a sensible time, and six have every visible part switched off. None was compared side by side with the game
4. Friction, bounce, distances and the rarer instructions: read from the August 2023 build on 2026-12-31. That they are the same today is likely but not proven

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | **Particle effects** · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
