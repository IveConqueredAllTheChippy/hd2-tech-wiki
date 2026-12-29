---
title: "Packages"
description: "The lists that say which files load together."
type: format
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/crates.svg
sources:
  - "Layout: [Filediver, stingray/package/package.go](https://github.com/xypwn/filediver/blob/master/stingray/package/package.go)"
  - "Order, header and matching archives: own check of all 3,759 packages of build 2026-12-10"
---
# Packages

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Packages**{ .infobox-title }

![](../assets/icons/crates.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A `package` file is a plain list of files. When the game needs a weapon, an enemy or a planet, it loads the package that names everything it uses.

| Offset | Type | Meaning |
|---|---|---|
| `0x00` | u32 | 0 or 1 |
| `0x04` | u32 | A number that many packages share. Unknown |
| `0x08` | u32 | Number of entries |
| `0x0C` | u32 | 0 |
| `0x10` | 16 bytes each | Type (full hash), then name (full hash) |

Entries are sorted by type, then by name, and none appears twice. That holds for all 3,759 packages of build 2026-12-10. Because the order follows the hashes, a file's place in the list says nothing about its name.

Note the order: **type first, then name**. The [archive](archives.md) file table has them the other way round.

## Why it matters

- An archive's file name is the hash of its package's name, so naming a package also names an archive.
- Files in one package belong together. That helps to find out what a model needs.
- **The game loads the archive, not the list.** 3,484 of 3,618 packages that are not empty have an archive with the same name hash, and nearly all of those hold every file on the list. Adding a line to a package loads nothing new. See [Adding files](../concepts/patch-files.md#adding-files-the-level-did-not-have).
- An archive that vanished between two builds does not always mean its content was cut. Packages get split, merged and renamed.

<!-- page-foot:start -->
## Sources

1. Layout: [Filediver, stingray/package/package.go](https://github.com/xypwn/filediver/blob/master/stingray/package/package.go)
2. Order, header and matching archives: own check of all 3,759 packages of build 2026-12-10

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · [Names and hashes](../formats/hashes.md) · **Packages** · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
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
