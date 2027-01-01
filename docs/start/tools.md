---
title: "Tools"
description: "Open tools for reading and changing Helldivers 2 files, and what each is good at."
type: index
confidence: confirmed
builds: "2026-12-10"
verified: 2027-01-01
picture: icons/engineering.svg
sources:
  - "The projects' own repositories"
---
# Tools

All of these are open source or public. Check each project's licence before reusing its code.

## Reading and exporting

| Tool | Good at |
|---|---|
| [Filediver](https://github.com/xypwn/filediver) | The main reader. Browses archives, previews and exports models, textures, sound and more. Its source is the best public description of many formats |
| [Filediver, Norftech Edition](https://github.com/IveConqueredAllTheChippy/filediver_Norftech-Edition) | A fork with a model grid, armour kit assembly, whole levels, animations and ragdolls, particle effects, the galaxy map, comparisons between builds, and Helldivers 1. Since v44 it also opens mods, makes sample [cities and colonies](../concepts/cities-and-colonies.md), shows [skies and planets](../rendering/skies-and-shields.md), clear coat and skin, and writes `.stl` files for 3D printers |
| [HD2 Audio Modder](https://github.com/RaidingForPants/hd2-audio-modder) | Browses, plays and replaces sounds. [Our fork](https://github.com/IveConqueredAllTheChippy/hd2-audio-modder) needs no Wwise and shows every sound an event plays |
| [vgmstream](https://github.com/vgmstream/vgmstream) | Decodes the game's Wwise audio |
| [vkd3d](https://gitlab.winehq.org/wine/vkd3d) and [SPIRV-Cross](https://github.com/KhronosGroup/SPIRV-Cross) | Turn compiled shaders into something readable. Read [the trap about minus signs](../concepts/traps.md#shader-translation-can-drop-minus-signs) first |

## Finding names

| Tool | Good at |
|---|---|
| [stingray-murmurhash64a-cracker](https://github.com/paytonrog/stingray-murmurhash64a-cracker) | Searches and solves file names of Stingray games |
| [wwiser](https://github.com/bnnm/wwiser) and [wwiser-utils](https://github.com/bnnm/wwiser-utils) | Read Wwise banks, and find event names |

How it is done: [How names are found](../concepts/finding-names.md).

## Making mods

| Tool | Good at |
|---|---|
| [HD2SDK Community Edition](https://github.com/Boxofbiscuits97/HD2SDK-CommunityEdition) | The usual Blender add-on for importing, changing and patching models and materials. [Our fork](https://github.com/IveConqueredAllTheChippy/HD2SDK-CommunityEdition) carries fixes that we offer back |
| [Norftech Edition Tools](https://github.com/IveConqueredAllTheChippy/Norftech-Edition-Tools-BFD) | A Blender add-on built around browsing and importing game assets |
| [Norftech HD2 Patch Exporter](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Patch-Exporter) | Copies chosen files, with everything they depend on, into a patch file |

## Keeping old versions

| Tool | Good at |
|---|---|
| [BuildArchiver](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Archive) | Keeps game versions you own in a small, deduplicated store, using your own Steam account |

The maintainer of this site also maintains the Norftech projects and the audio modder fork. Suggest others with a pull request.

<!-- page-foot:start -->
<div class="navbox" markdown>

**[Start here](../start/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [How sure are we?](../start/confidence.md) · [Glossary](../start/glossary.md) · **Tools** · [Hash calculator](../start/hash-calculator.md) · [Status of every page](../start/status.md) |

</div>
<!-- page-foot:end -->
