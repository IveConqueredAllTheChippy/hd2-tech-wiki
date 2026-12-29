---
title: "Glossary"
description: "Words used on this site, one line each."
type: index
confidence: confirmed
builds: "all"
verified: 2026-12-30
sources:
  - "Collected from the pages of this site"
---
# Glossary

| Word | Meaning |
|---|---|
| Archive | A container holding many game files. Its name is the hash of a package name. See [Archives](../formats/archives.md) |
| Base shader | A material that carries its own compiled shaders. Other materials inherit from it |
| Bundle | A compressed file (`.nxa`) that holds pieces of many archives. See [Bundles](../formats/bundles.md) |
| Colour table | A tiny texture whose pixels are settings, not a picture. Also called a LUT |
| DXBC | Microsoft's container for compiled Direct3D shaders |
| Event | A named sound cue. It can start several sounds at once. See [Sound events](../formats/sound-events.md) |
| Force strength | The number of a hit that decides if a target staggers or flies. See [Explosions, cover and armour](../concepts/explosions-and-armour.md) |
| Force impulse | The number of a hit that decides how far something flies. Called "throw" in our tables |
| Full hash | 64-bit MurmurHash64A of a name |
| G-buffer pass | The drawing step that stores a surface's colour, normal and roughness before lighting |
| Geometry group | A file with mesh data shared by several units. See [Geometry groups](../formats/geometry-group.md) |
| Layer | A named set of objects in a level that can be placed or left out. See [Layers](../concepts/level-layers.md) |
| LOD | Level of detail: simpler versions of a model for longer distances |
| Material slot | A named place on a mesh that a material is assigned to |
| Node | A named position in a unit's skeleton. Not every node is an animated bone |
| Package | A list of files the game loads together. See [Packages](../formats/packages.md) |
| Patch file | An extra archive (`.patch_0`, `.patch_1`...) that overrides files. See [Patch files](../concepts/patch-files.md) |
| Prefab | A reusable group of placed units |
| Short hash | The upper 32 bits of the full hash. Also called a thin hash |
| State machine | The file that decides which animation plays when |
| Tagfile | Havok's self-describing data container, used for physics |
| Unit | A model with its skeleton, meshes, material slots and lights |

<!-- page-foot:start -->
<div class="navbox" markdown>

**[Start here](../start/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [How sure are we?](../start/confidence.md) · **Glossary** · [Tools](../start/tools.md) · [Hash calculator](../start/hash-calculator.md) · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
