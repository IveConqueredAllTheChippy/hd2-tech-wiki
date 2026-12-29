---
title: "Wwise audio"
description: "Sound banks, streams and how to link an event to its sound."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/tesla-tower.svg
sources:
  - "Audio decoding: [Filediver, wwise](https://github.com/xypwn/filediver/blob/master/wwise) and [vgmstream](https://github.com/vgmstream/vgmstream)"
  - "Bank rules and encoder: 667 banks saved again byte for byte, 113 game sounds encoded again with the same setup. Sounds from the open encoder play in the live game"
  - "Event tracing and video matches: own check on builds 2024-02-08, 2026-12-08 and 2026-12-10"
---
# Wwise audio

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Wwise audio**{ .infobox-title }

![](../assets/icons/tesla-tower.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Sound uses Audiokinetic Wwise. Banks (`wwise_bank`) hold events and short sounds, and streams (`wwise_stream`) hold longer ones.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

| Type | Holds |
|---|---|
| `wwise_bank` | A normal Wwise `.bnk` with a small engine header |
| `wwise_stream` | A Wwise `.wem` file |
| `wwise_dep` | The name of a bank, as text |
| `wwise_metadata`, `wwise_properties` | Lengths, distances and limits per event. See [Small helper tables](small-tables.md#wwise_metadata) |

## Codecs

Nearly all of the 17,008 streams in build 2026-12-08 are Wwise Vorbis (format `0xFFFF`). Six are plain PCM (`0xFFFE`). A decoder that knows only Vorbis refuses those six.

## From an event to its sound

Events are numbered by the FNV-1 hash of their lower-case [name](hashes.md). An event starts layers, and a layer picks a variation, so one shot can play five sounds at once. How to follow the object list (`HIRC`) and read its settings is on [Sound events](sound-events.md).

## Rules inside a bank

- The bank version is 154.
- Media entries are sorted by id, and their data starts on multiples of 16.
- The child list of a container is sorted too.
- Some banks have media but no object list, and some media is not used by any object. Keep both when you write a bank.

## Making a sound without Wwise

The game's Vorbis sounds are 48 kHz and made with the open encoder aoTuV b6.03 at quality 4. The setup data is identical in all of them, bit for bit. So an open encoder with the same settings makes sounds that fit, and such sounds play in the live game.

- The `fmt ` part holds a channel value: channels + `0x100` + speaker mask × `0x1000`. That gives `0x4101` for mono and `0x3102` for stereo.
- The table of seek points has a step of 16,384 samples.

A tool that does all this is our [fork of the HD2 Audio Modder](https://github.com/IveConqueredAllTheChippy/hd2-audio-modder).

## Sound for videos

Most videos have no sound of their own. See [Bink video](bink.md#where-is-the-sound).

<!-- page-foot:start -->
## Sources

1. Audio decoding: [Filediver, wwise](https://github.com/xypwn/filediver/blob/master/wwise) and [vgmstream](https://github.com/vgmstream/vgmstream)
2. Bank rules and encoder: 667 banks saved again byte for byte, 113 game sounds encoded again with the same setup. Sounds from the open encoder play in the live game
3. Event tracing and video matches: own check on builds 2024-02-08, 2026-12-08 and 2026-12-10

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
| Sound and video | **Wwise audio** · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
