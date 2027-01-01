---
title: "Common traps"
description: "Mistakes that already cost somebody a day."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2027-01-01
picture: icons/minefield.svg
sources:
  - "Each one was met while building or checking the tools behind this site"
---
# Common traps

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Common traps**{ .infobox-title }

![](../assets/icons/minefield.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2027-01-01 |

</div>
<!-- page-info:end -->

Each heading is something that went wrong for real.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Reading files

### Numbers that look like lists

Do not guess where a list ends by looking for something that seems like the next block. The count is nearly always in the file. Guessing works on a hundred files and fails on the next. See [Shaders](../formats/shaders.md).

### Repeated shaders are stored once

From material version 290, a shader that appears several times in a file is stored once and pointed to. A reader that expects a fresh copy each time stops with "not a DXBC file".

### Two numbers for one build

The newest *supported* format version in a tool is not the version of the game. Write the build date next to everything. See [Confidence and builds](../start/confidence.md).

### Folder names are not types

A path with `prefabs` in it can be a level. Trust the type hash.

## Drawing

### Material swaps colour every copy

Put them on the object, not on the shared mesh.

### Vertex colours from 0 to 255

Shaders expect 0 to 1.

### Vertex colours used as paint

They are masks. A viewer that multiplies them with the picture gets black plants and see-through flags. See [Mesh data](../formats/mesh-data.md#vertex-colours-are-masks).

### Everything looks like metal

glTF treats a material as fully metallic unless it says otherwise. If a game material has no metal picture, write metallic 0. Wetness is not metal either: it belongs in the specular level.

### A body that glows white

Some shaders keep a glow mask in the alpha of the colour picture, and some mods leave that mask all white and set `emissive_intensity` to 0. Zero means no glow. A viewer that reads only the mask and the colour shows a white lamp.

### A head that vanishes in the armoury

Menus need their own version of a shader. If a material's shader has none, the part is not drawn there. See [Shaders for menus](worn-parts.md#shaders-for-menus).

### Joints that freeze far away

Bones at the end of the list stop moving at a distance. See [Detail levels](../formats/bones.md#detail-levels).

### Collision shapes that are scaled twice

A compound's points already have the scale that its record repeats. See [Shape](../formats/physics.md#shape).

### Smooth filtering on a colour table

Tables must be read pixel by pixel. Smoothing blends neighbouring slots, and the damage is subtle enough to miss.

### Shader translation can drop minus signs

If you translate a compiled shader to a readable language, some translators lose a minus or an absolute value on low-precision numbers. The result compiles and looks almost right. Check a formula by running it next to the original on random inputs, not by reading alone.

### Dark plates that flicker

Some two-sided plates are two faces in the same place that look opposite ways. In Blender they shade each other black. Move one of them by 0.4 mm.

## Checking

### Searching against broken targets

If a good method suddenly finds nothing, test the list you compare with. A table read 4 bytes out of step [cost us weeks](finding-names.md#sound-names-have-a-second-lock).

### Testing on what you trained on

If you work out a layout on ten files, test it on a thousand others. A [good check](../start/confidence.md) is a number you could have failed.

### Equal length is not equal content

Matching a video to its sound by length works well for long clips and badly for short ones. See [Bink video](../formats/bink.md#where-is-the-sound).

### A name that hashes right can still be wrong

With enough guesses, a wrong name will hit a real hash. Short hashes are only 32 bits, so this happens often. See [Luck or a find?](finding-names.md#luck-or-a-find)

<!-- page-foot:start -->
## Sources

1. Each one was met while building or checking the tools behind this site

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · **Traps for tool writers** |

</div>
<!-- page-foot:end -->
