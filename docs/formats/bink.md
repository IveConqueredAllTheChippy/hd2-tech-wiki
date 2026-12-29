---
title: "Bink video"
description: "Video files, their versions, and where their sound went."
type: format
confidence: partly
builds: "2024-02-08, 2026-12-08"
verified: 2026-12-29
picture: icons/eye.svg
sources:
  - "Own check of all videos in both builds"
  - "Decoder: [libbink2](https://github.com/raynorpat/libbink2)"
---
# Bink video

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Bink video**{ .infobox-title }

![](../assets/icons/eye.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08<br>2026-12-08 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Videos are plain Bink files. The version changed after launch, and so did the place where the sound is kept.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

| Build | Videos | Version | With a sound track |
|---|---|---|---|
| 2024-02-08 | 110 | Bink 1 (`BIKi`) | 30 |
| 2026-12-08 | 191 | Bink 2 (`KB2n`) | 3 |

## Playing them

- FFmpeg plays the Bink 1 files. It has no decoder for Bink 2 pictures.
- The open decoder libbink2 handles Bink 2 up to revision `m`. The game uses `n`. Many videos look right when read as `m`, but some build up dark blocks until the next full frame.
- For an exact picture, export the raw `.bk2` and use the free tools from the makers of Bink.

## Where is the sound?

It moved into [Wwise](wwise.md). For ship adverts and news videos, a sound in the cutscene banks has the video's exact length, to within a few hundredths of a second. Matching on length finds a sound for 113 of the 191 videos.

Length alone is a good hint, not proof. Short clips of equal length produce false matches, so listen before you trust one.

## Not known

- What changed in revision `n`.
- The sound of several long videos. They are probably built from layers of music, speech and effects.

<!-- page-foot:start -->
## Sources

1. Own check of all videos in both builds
2. Decoder: [libbink2](https://github.com/raynorpat/libbink2)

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
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · **Bink video** |

</div>
<!-- page-foot:end -->
