---
title: "Patch files"
description: "The layout rules of an archive that replaces game files."
type: concept
confidence: confirmed
builds: "2024-02-08, 2026-12-08, 2026-12-10"
verified: 2026-12-30
picture: icons/supply-pack.svg
sources:
  - "Every archive of builds 2024-02-08 (full install) and 2026-12-08 (slim install) measured"
  - "Writer: [Norftech-HD2-Patch-Exporter](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Patch-Exporter)"
  - "Adding a model: tested in the live game, build 2026-12-10"
  - "Community tool that writes the same format: [HD2SDK-CommunityEdition](https://github.com/Boxofbiscuits97/HD2SDK-CommunityEdition)"
---
# Patch files

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Patch files**{ .infobox-title }

![](../assets/icons/supply-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08<br>2026-12-08<br>2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A patch is an ordinary [archive](../formats/archives.md) with `.patch_0`, `.patch_1` and so on added to its name. The game loads it over the archive of the same name. A file in the patch wins over the game's file with the same type and name.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

This page covers the file layout. For making a mod step by step, use the community's [HD2 Modding Wiki](https://boxofbiscuits97.github.io/HD2-Modding-Wiki/).

## Rules the game's own archives follow

A writer that keeps to these matches every archive that was measured.

1. **Order.** Entries are sorted by type hash, then by name hash. Types come in the same order.
2. **Sizes.** The header is 72 bytes, each type record 32, each file record 80.
3. **Alignment records.** Every type uses 16 and 64. Shader libraries and flow files use 256 and 256.
4. **Start of data.** The first main part starts on a multiple of 256.
5. **GPU parts** start on multiples of 64, or 256 for the two types above. **Stream parts** start on multiples of 16.
6. **Size totals.** The header holds the sum of all main sizes and of all GPU sizes, each file rounded up to 256.
7. **Running sums.** Each file record repeats the running sum of those rounded sizes. This matched for 164,575 of 164,575 records.

## Bring the whole family

Replacing a file is safe only if everything it points to exists. A [unit](../formats/unit.md) needs its bones, materials, textures, state machine, animations, physics and, if it uses one, its geometry group. Leave out what the current game already has, and include the rest.

## Adding files the level did not have

Tried in the live game on 29 December 2026, with a model placed on the ship that the ship does not normally use:

| Attempt | Result |
|---|---|
| Only the ship's [package](../formats/packages.md) lists the model | A purple question mark |
| The model and everything it needs copied into a patch of the boot archive, `9ba626afa44a3aa3` | It works, textures included |

The game loads whole archives. A new line in a package does not make it look elsewhere. Copies in the boot archive cost memory all the time, so keep them small. Copies in the level's own archive might work too, but that is not tested.

## Check your patch

- Read it back and compare every file with what you put in, byte by byte.
- Check the seven rules above.
- Keep the build date with the patch. A layout change in a later build can break it. See [Format changes](../history/format-changes.md).

## Not known

- Twenty bytes in the header, partly unique per archive. Tools copy them from the archive they replace.

<!-- page-foot:start -->
## Sources

1. Every archive of builds 2024-02-08 (full install) and 2026-12-08 (slim install) measured
2. Writer: [Norftech-HD2-Patch-Exporter](https://github.com/IveConqueredAllTheChippy/Norftech-HD2-Patch-Exporter)
3. Adding a model: tested in the live game, build 2026-12-10
4. Community tool that writes the same format: [HD2SDK-CommunityEdition](https://github.com/Boxofbiscuits97/HD2SDK-CommunityEdition)

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | **Patch files** · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
