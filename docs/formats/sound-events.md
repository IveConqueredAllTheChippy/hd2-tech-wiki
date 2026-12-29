---
title: "Sound events"
description: "From an event to every sound it can play: layers, variations, distance and loops."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/target.svg
sources:
  - "Own reading of every sound archive of the live game: 667 banks counting copies, bank version 154. Each one is loaded and saved again byte for byte"
  - "Audible distance compared with the game's own list: 4,899 of 5,032 events agree"
  - "Tool that shows all of this: [our fork of the HD2 Audio Modder](https://github.com/IveConqueredAllTheChippy/hd2-audio-modder), made from [RaidingForPants' original](https://github.com/RaidingForPants/hd2-audio-modder)"
---
# Sound events

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Sound events**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

One gunshot is rarely one sound. An event starts several **layers** at the same moment, and each layer picks one of several **variations**. If you replace only the sound you recognise, the rest still plays.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

This page is about the object list (`HIRC`) of a [bank](wwise.md). There are 10,469 events in the current build, and 84% have a known [name](../concepts/finding-names.md).

## From an event down

| Step | What to do |
|---|---|
| Event | Take its list of actions |
| Action | Keep the kinds `0x403` and `0x503`, which play something. `0x103` stops, `0x1204` sets a state |
| Target | A sound, or a container that holds more |
| Container | Plays **all** of its children, or picks **one** |
| Sound | Names its source: data inside a bank or a `wwise_stream` |

**All or one?** In a random or sequence container, bit `0x8` of the last flag byte means "play the whole list". Without it, one child is picked. A layer container always plays all.

99.9% of the sounds belong to an event of their own bank.

## Settings on the way

An object holds a list of setting numbers and values. The useful ones:

| Number | Setting |
|---|---|
| `0x00` | Volume, dB |
| `0x01` | Pitch, in hundredths of a semitone |
| `0x05` | Make-up gain, dB |
| `0x22` | Delay before the start, seconds |
| `0x3A` | Delay of an action, milliseconds |
| `0x3B` | Fade time, milliseconds |
| `0x3C` | Chance to play |
| `0x4A` | Loops, 0 = endless |
| `0x4B` | Distance curve it uses |

Volumes add up from the event to the sound.

## Distance

A distance curve object starts with 2 bytes of flags, and 20 more bytes if it has a cone. Then come 19 signed bytes that say which curve serves which purpose, a count, and the curves. A curve is a scaling (u8), a number of points (u16), and the points: distance (f32), value (f32), shape (u32). With scaling 2 the volume is 1 + value.

Distance matters only if the positioning bytes say so: bit `0x2` of the first and bit `0x8` of the second. They count from the nearest parent that sets its own positioning, which is bit `0x1` of the first byte.

The quick way is [`wwise_metadata`](small-tables.md#wwise_metadata), which already lists the reach, length and looping of every event.

## The same sound in two banks

A source can be stored in more than one bank. The MG-206 shares its loudest layer with the bank of the exosuits, for example. If you change one copy, the game may still play the other one. This is the likely reason why an original sound sometimes shines through a mod. It is not proven yet. Until it is, change every copy.

## Not known

- Sources of the plug-in number `0x830402`. They have no file, and there is one for each event that belongs to an action. Probably controller rumble.
- What the extra `hash`, `junk` and `akd ` blocks in the game's own sound files do. Files without them play.

<!-- page-foot:start -->
## Sources

1. Own reading of every sound archive of the live game: 667 banks counting copies, bank version 154. Each one is loaded and saved again byte for byte
2. Audible distance compared with the game's own list: 4,899 of 5,032 events agree
3. Tool that shows all of this: [our fork of the HD2 Audio Modder](https://github.com/IveConqueredAllTheChippy/hd2-audio-modder), made from [RaidingForPants' original](https://github.com/RaidingForPants/hd2-audio-modder)

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · **Sound events** · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
