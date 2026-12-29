---
title: "Text tables"
description: "How translated text is stored."
type: format
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-29
picture: icons/flag.svg
sources:
  - "Layout: [Filediver, stingray/strings/strings.go](https://github.com/xypwn/filediver/blob/master/stingray/strings/strings.go)"
---
# Text tables

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Text tables**{ .infobox-title }

![](../assets/icons/flag.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

A `strings` file holds text in one language. Each line has a 32-bit number, and the rest of the game refers to text by that number.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | 4 bytes | Magic |
| `0x04` | u32 | Version |
| `0x08` | u32 | Number of lines, n |
| `0x0C` | u32 | Language (short hash). Missing when n is 0 |
| `0x10` | u32 × n | Line numbers |
| then | u32 × n | Offset of each line from the start of the file |
| then | | The text, UTF-8, each line ending with a zero byte |

## Languages

The language is the short hash of a two-letter code. Some are not the usual ones.

| Code | Language | Code | Language |
|---|---|---|---|
| `us` | English (US) | `gb` | English (UK) |
| `de` | German | `fr` | French |
| `es` | Spanish (Spain) | `ms` | Spanish (Mexico) |
| `pt` | Portuguese (Europe) | `bp` | Portuguese (Brazil) |
| `it` | Italian | `nl` | Dutch |
| `pl` | Polish | `ru` | Russian |
| `jp` | Japanese | `ko` | Korean |
| `sc` | Chinese (Simplified) | `tc` | Chinese (Traditional) |

Line numbers do not repeat between files of one language, so all files of a language can be merged into one table.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/strings/strings.go](https://github.com/xypwn/filediver/blob/master/stingray/strings/strings.go)

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · [Packages](../formats/packages.md) · **Text tables** · [Small helper tables](../formats/small-tables.md) |
| Models | [Units](../formats/unit.md) · [Mesh data](../formats/mesh-data.md) · [Geometry groups](../formats/geometry-group.md) · [Bones](../formats/bones.md) |
| Movement | [Animations](../formats/animation.md) · [State machines](../formats/state-machine.md) · [Ragdolls](../formats/ragdoll.md) · [Cloth](../formats/cloth.md) |
| Surfaces | [Materials](../formats/material.md) · [Shader containers](../formats/shaders.md) · [Textures](../formats/texture.md) · [Renderer setup](../formats/renderer-setup.md) |
| Effects | [Particle effects](../formats/particles.md) · [Camera shake](../formats/camera-shake.md) |
| Physics | [Collision shapes](../formats/physics.md) · [Surface properties](../formats/surface-properties.md) |
| Worlds | [Levels](../formats/level.md) · [Prefabs](../formats/prefab.md) · [Placed object roles](../formats/placed-object-roles.md) |
| Interface | [Fonts](../formats/font.md) · [Texture atlases](../formats/texture-atlas.md) · [Menus (XAML)](../formats/xaml.md) |
| Sound and video | [Wwise audio](../formats/wwise.md) · [Sound events](../formats/sound-events.md) · [Bink video](../formats/bink.md) |

</div>
<!-- page-foot:end -->
