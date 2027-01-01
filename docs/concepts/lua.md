---
title: "Lua in the engine"
description: "The engine has a scripting language that the game hardly uses. What the few scripts do, and what changed."
type: concept
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-31
picture: icons/list.svg
sources:
  - "The script files of 104 builds, 2024-02-08 to 2026-12-10: listed in all, read in twelve"
  - "How the engine starts them: read from the August 2023 build, and tried there with a small script of our own"
  - "Public source code of the community's script mods from autumn 2026, read only"
---
# Lua in the engine

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Lua in the engine**{ .infobox-title }

![](../assets/icons/list.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-31 |

</div>
<!-- page-info:end -->

Stingray games are normally written in Lua. Helldivers 2 is not. Its missions, weapons, menus and videos are run by the game's own program, and Lua is a leftover.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## What is there

Every build has only **9 to 11 scripts**, all from the engine's own box: sound helpers, animation helpers, a reflection probe, a wind field and a start script. None of them knows about missions, enemies or weapons.

A `lua` file is a u32 size, a u32 kind, and then compiled Lua:

| Kind | Content | Builds |
|---|---|---|
| 2 | LuaJIT 2.1 | Up to 2026-09-24 |
| 1 | Lua 5.1 | From 2026-10-20 |

## How the engine calls it

1. A settings file names the start script, `boot`.
2. The engine loads it and calls `init` once.
3. Then it calls `update` and `render` for every frame, and `shutdown` at the end.

The `boot` of the game is nearly empty. Up to 2026-09-24 its `init` loaded a script with sound helpers, `core/wwise/lua/wwise_flow_callbacks`.

## What the engine offers to scripts

In August 2023 about 1,300 engine functions could be called by name. The groups the game's own scripts use:

| Group | For |
|---|---|
| `Application` | The program, worlds, focus |
| `World`, `Unit` | Spawning things, positions, nodes, visibility |
| `Wwise`, `WwiseWorld` | Banks, events, sources, switches |
| `Material`, `Light`, `LineObject` | Settings, debug lines |
| `Vector3`, `Quaternion`, `Matrix4x4` | Maths |

They know about models, sounds and pictures. They know nothing about health, stratagems or missions.

## A short wave of script mods

In September 2026 the community noticed that a script is an asset like any other. For a few weeks there were mods that drew text on the screen or changed the game's behaviour. The update of **2026-10-20** ended that:

- LuaJIT was replaced by plain Lua 5.1, without the extension that let a script reach outside the engine.
- The sound script those mods had been built on is gone from the game. It is in all 98 listed builds up to 2026-09-24 and in none of the six after it.

What is left can do no more than the functions above allow. Mods for the live game are asset mods. This site does not cover [changing the game while it runs](../contribute/closed-topics.md).

## Why you may still care

- Function names in the scripts tell what the engine can do, and what its people call things.
- The scripts name the sound calls that [flow graphs](../formats/level.md) can use.
- Videos are **not** started by Lua. See [Bink video](../formats/bink.md).

## Not known

- Why the last scripts are still shipped.

<!-- page-foot:start -->
## Sources

1. The script files of 104 builds, 2024-02-08 to 2026-12-10: listed in all, read in twelve
2. How the engine starts them: read from the August 2023 build, and tried there with a small script of our own
3. Public source code of the community's script mods from autumn 2026, read only

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · **Lua in the engine** · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
