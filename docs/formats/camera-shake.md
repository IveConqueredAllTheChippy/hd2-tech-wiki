---
title: "Camera shake"
description: "A 176-byte file describing one shake."
type: format
confidence: partly
builds: "2026-12-10"
verified: 2026-12-31
picture: icons/airstrike.svg
sources:
  - "Own study, checked on 61 of 61 files of build 2026-12-10"
  - "Rumble formula and unused values: read from the August 2023 build"
---
# Camera shake

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Camera shake**{ .infobox-title }

![](../assets/icons/airstrike.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

A `camera_shake` file is 176 bytes. It holds six wave channels, controller rumble, and an envelope that fades the shake in and out.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Channels

Six records of 12 bytes from `0x00`, in this order: turn, tilt and roll in radians, then movement right, forward and up.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | f32 | Strength |
| `0x04` | f32 | Frequency |
| `0x08` | u8 | Wave: 0 to 2 behave as a sine, 3 is a constant push |
| `0x09` | u8 | 1 = the wave starts with the shake, 0 = it follows the world clock |

## The rest

| Offset | Type | Meaning |
|---|---|---|
| `0x48` | u32 | Rumble: 0 none, 1 and 2 both motors, 3 split by direction |
| `0x4C` | f32 × 8 | Two rumble envelopes: attack, decay, sustain, release |
| `0x6C` | f32 × 2 | Rumble pulse frequency |
| `0x74` | f32 × 2 | Rumble pulse phase |
| `0x7C` | f32 × 2 | Rumble pulse strength |
| `0x8C` | f32 | Attack, seconds |
| `0x90` | f32 | Decay, seconds |
| `0x94` | f32 | Sustain level |
| `0x98` | f32 | Release, seconds |
| `0x9C` | f32 | How fast it weakens with distance (a power) |
| `0xA0` | f32 | Length in seconds |
| `0xA4` | u8 | Turn toward the source |
| `0xA5` | u8 | Endless |
| `0xA6` | u8 | Start later when farther away |

```text
offset = sin(2π × frequency × time) × strength × envelope × distance falloff
```

**Envelope:** from 0 to 1 during attack, down to the sustain level during decay, held, then down to 0 during release. Release begins when the length is over. A shake that starts later with distance travels at 340 m/s.

**Rumble:** if the pulse frequency is above 0, the motor strength is multiplied by `(1 + sin(2π × (frequency × time + phase - 1/4))) / 2`. Mode 3 uses only the first envelope and splits it between left and right.

The inner and outer radius are not in the file. Whatever starts the shake supplies them, for example a [level](level.md).

## Not known

- How well the field meanings hold in play. The layout fits every file, but no shake has been compared with a recording.
- Why the values at `0x84` and `0x88` exist. The code that plays a shake never reads them.

<!-- page-foot:start -->
## Sources

1. Own study, checked on 61 of 61 files of build 2026-12-10
2. Rumble formula and unused values: read from the August 2023 build

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · **Camera shake** |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
