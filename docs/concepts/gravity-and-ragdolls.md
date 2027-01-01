---
title: "Gravity, knockback and ragdolls"
description: "Why a diver flies and a Charger does not: who is a physics body, who can be thrown, and when."
type: concept
confidence: partly
builds: "August 2023, 2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/jump-pack.svg
sources:
  - "How the game decides: read from a build of August 2023, in our own words. Nobody has checked the rules on current code"
  - "Physics presets and friction: [surface file](../formats/surface-properties.md) of August 2023 and of build 2026-12-10"
  - "Changes over time: [official Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), read with a tool that summarises. A missing line there is not proof"
  - "Lower gravity: [GamesRadar, 8 March 2025](https://www.gamesradar.com/games/third-person-shooter/arrowhead-reveals-the-helldivers-2-ideas-left-on-its-cutting-room-floor-from-5-player-squads-to-low-gravity-planets-and-a-whole-new-armor-system/)"
---
# Gravity, knockback and ragdolls

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Gravity, knockback and ragdolls**{ .infobox-title }

![](../assets/icons/jump-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | August 2023<br>2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Living enemies are not physics objects. They walk by animation and are held to the walkable map. Divers are real physics characters. That one difference explains most of what looks unfair or odd.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "How far to trust this"
    The rules come from the August 2023 build. What players see today fits them, but the current code was not read.

## Three ways to move

| Kind | Who | How |
|---|---|---|
| Mover | Divers, exosuits | A physics capsule. Gravity always acts |
| Navigation | Ground enemies | Moved by the animation, held to the path-finding map, height from a ground check |
| Flying | Drones and ships | No walking |

In August 2023, 124 of 156 moving units used the second kind. For them gravity acts only when the ground check finds nothing below, or during a jump.

## Who can be thrown

Every unit has a switch for being knocked back. If it is off, the knockback stops before it starts. In August 2023 it was on for 10 of 111 units, and none of them was a walking enemy.

- **Divers** fly when the force of a hit is 25 or more. That limit is the same in all 104 builds from launch to 2026-12-10. 336 of the 683 attack entries of that last build reach it, player gear included.
- **The FRV** can be pushed too. It is an ordinary physics body and has no ragdoll.
- **Exosuits** only stagger.
- **Enemies** only stagger, each at its own force. A stagger is an animation, followed by a short pause before the next one.

Most enemies also carry the setting "ragdoll when knocked back". It never fires while they live, because the first switch is off.

## When enemies do leave the ground

- **Jumpers** let go of the path-finding map, follow a planned curve, and take hold again when they land. It is a guided jump, not a throw.
- **Corpses.** At death the unit is swapped for a corpse with a [ragdoll](../formats/ragdoll.md), and hits push that. The exact moment of the swap was not traced.
- **Bots from a dropship** probably fall by the "no ground found" rule. This is a guess.

## Gravity is not one number

| Where | Value |
|---|---|
| The physics world, set once at the start | -9.81 |
| Characters | -9.82 |
| Projectiles and scripted falls | 9.82, written down again in several places |

On top of that, projectiles have a multiplier per type, sliding has its own, and [particle effects](../formats/particles.md) and [capes](../formats/cloth.md) bring their own pull.

Physics bodies use one of a few **motion presets**, which are in the surface file:

| Presets | August 2023 | 2026-12-10 |
|---|---|---|
| All | 10 | 14 |
| Gravity × 1.5 | 1 | 1 |
| No gravity | 1 | 2 |
| Ordinary gravity | 8 | 11 |

So a planet with lower gravity would need changes in several places. A developer said in March 2025 that the team had tried such planets and put the idea aside, because of the extra animation work and things like jump packs. The planet settings of August 2023 have no gravity field.

## What the patch notes say

| Date | Announced |
|---|---|
| 2024-08-20 | Smaller blast of the Rocket Devastator's rockets, smaller reach of the Impaler's tentacles |
| 2024-09-17 | A general cut in ragdolling. Rockets hit a smaller space, so they are easier to dodge |
| 2025-06-24 | The Leviathan's cannon no longer ragdolls |
| 2025-07-15 | The Firebomb and Stun hellpods no longer ragdoll, and control returns after 0.5 s instead of 0.8 s |
| 2025-09-02 | Stun effects stagger enemies without throwing players |
| 2025-10-23 | Blasts of bunker turrets and War Striders no longer ragdoll |
| 2025-12-02 | Weaker push from War Strider grenades, Bile Spewer artillery and the Stalker's tongue |
| 2026-04-28 | Weaker push from Rocket Devastator rockets |

The numbers behind these notes, and the changes that no note mentions, are on [Ragdolling over time](../history/ragdolls.md).

## Not known

- Whether current code still works this way.
- Which object uses which motion preset.
- Whether tanks can be flipped.

How blasts and armour decide the push is on [Explosions, cover and armour](explosions-and-armour.md). The push of each attack is on [Enemy attack numbers](enemy-numbers.md) and [Weapon and stratagem numbers](weapon-numbers.md).

<!-- page-foot:start -->
## Sources

1. How the game decides: read from a build of August 2023, in our own words. Nobody has checked the rules on current code
2. Physics presets and friction: [surface file](../formats/surface-properties.md) of August 2023 and of build 2026-12-10
3. Changes over time: [official Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), read with a tool that summarises. A missing line there is not proof
4. Lower gravity: [GamesRadar, 8 March 2025](https://www.gamesradar.com/games/third-person-shooter/arrowhead-reveals-the-helldivers-2-ideas-left-on-its-cutting-room-floor-from-5-player-squads-to-low-gravity-planets-and-a-whole-new-armor-system/)

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · **Gravity, knockback and ragdolls** · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
