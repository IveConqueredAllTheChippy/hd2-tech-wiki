---
title: "Glossary"
description: "Words used on this site, one line each."
type: index
confidence: confirmed
builds: "all"
verified: 2026-12-31
sources:
  - "Collected from the pages of this site"
---
# Glossary

| Word | Meaning |
|---|---|
| Aim constraint | A rule that turns a chain of bones toward a target. See [State machines](../formats/state-machine.md#constraints) |
| Archive | A container holding many game files. Its name is the hash of a package name. See [Archives](../formats/archives.md) |
| Base shader | A material that carries its own compiled shaders. Other materials inherit from it |
| Bundle | A compressed file (`.nxa`) that holds pieces of many archives. See [Bundles](../formats/bundles.md) |
| Colour table | A tiny texture whose pixels are settings, not a picture. Also called a LUT |
| Compound | A collision shape made of several smaller ones. See [Collision shapes](../formats/physics.md) |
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
| Springy bone | A joint that swings by itself, such as a strap. See [State machines](../formats/state-machine.md#springy-bones) |
| State machine | The file that decides which animation plays when |
| Tagfile | Havok's self-describing data container, used for physics |
| Tone curve | The step that squeezes bright light into what a screen can show. See [Light](../rendering/light-and-frame.md#tone-curve) |
| Unit | A model with its skeleton, meshes, material slots and lights |
| Voronoi diagram | A field split so that every spot belongs to its nearest point. City blocks are made this way |

<!-- page-foot:start -->
<div class="navbox" markdown>

**[Start here](../start/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [How sure are we?](../start/confidence.md) · **Glossary** · [Tools](../start/tools.md) · [Hash calculator](../start/hash-calculator.md) · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
