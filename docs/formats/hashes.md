---
title: "Names and hashes"
description: "The two hash functions behind every name in the game's files."
type: format
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/target.svg
sources:
  - "Function: [Filediver, stingray/hash.go](https://github.com/xypwn/filediver/blob/master/stingray/hash.go)"
  - "The Autodesk Stingray plug-in headers (Apache-2.0) use the same function"
  - "Second Wwise scheme: own check, 4,900 of 4,900 known names agree"
---
# Names and hashes

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Names and hashes**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | File format |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Nearly every name in the game is stored as a number made by MurmurHash64A with seed 0. If you know the name you can compute the number. You cannot go back, except by guessing names and comparing.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## The kinds you will meet

| Kind | How it is made | Where it is used |
|---|---|---|
| Full hash (64 bits) | MurmurHash64A, seed 0 | File names and file types |
| Short hash (32 bits) | The upper half of the full hash | Bones, mesh names, material slots, settings, layers, tags, events |
| Wwise id (32 bits) | FNV-1 of the lower-case name | Sound events, switches and states |

File paths are lower case with forward slashes and no extension: `content/fac_helldivers/capes/medium_cape`. The type is hashed on its own: `unit`, `texture`.

Try it on the [hash calculator](../start/hash-calculator.md).

## Worked example

`unit` has the full hash `e0a48d0be9a7453f`. In a file those bytes appear reversed, as `3f 45 a7 e9 0b 8d a4 e0`. Its short hash is `e0a48d0b`.

## A bridge between the two schemes

One [`hash_lookup`](small-tables.md#hash_lookup) file links both kinds. In its first table each key is the **short hash** of a lower-case Wwise name, and its value is the **FNV-1** id of the same name. If a guessed name gives both numbers, the match rests on 64 bits, not 32, and chance is ruled out.

## How sure is a name?

- **A full hash match is close to proof.** Even a trillion guesses rarely produce an accidental hit. Letters filled in freely can add up to far more than that, so such names need a human look.
- **A short hash match alone is weak.** With 32 bits, a few billion random guesses will match almost anything. Look for a second reason: the same folder, a neighbour with a similar name, or both sound hashes agreeing.
- **Misspellings are real.** The game contains names such as `ship_modulle_visibility_off`. A name that looks wrong may still be right.

## Good places to find names

The methods, and how well each one worked, are on [How names are found](../concepts/finding-names.md). In short:

- Bone names. `bones` files store them as plain text.
- Menu files. Their XAML spells out paths and value names.
- Neighbours. A numbered or left/right partner of a known name is often one step away.
- The files a file points to. Textures are often named after their material.

The order of files inside a package does not help. It follows the hashes, not the names.

Community name lists live in Filediver's `hashes` folder. Please add new names there, so everyone gets them.

<!-- page-foot:start -->
## Sources

1. Function: [Filediver, stingray/hash.go](https://github.com/xypwn/filediver/blob/master/stingray/hash.go)
2. The Autodesk Stingray plug-in headers (Apache-2.0) use the same function
3. Second Wwise scheme: own check, 4,900 of 4,900 known names agree

<div class="navbox" markdown>

**[File formats](../formats/index.md)**{ .navbox-title }

| | |
|---|---|
| Containers | [Archives](../formats/archives.md) · [Bundles (.nxa)](../formats/bundles.md) · **Names and hashes** · [Packages](../formats/packages.md) · [Text tables](../formats/strings.md) · [Small helper tables](../formats/small-tables.md) |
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
