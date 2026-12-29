---
title: "Ragdolling over time"
description: "Which attacks throw a diver harder or softer than before, in all 104 builds, next to the patch notes."
type: concept
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/jump-pack.svg
sources:
  - "Own comparison of the push, impulse and blast size of every attack in 104 saved builds, 2024-02-08 to 2026-12-10"
  - "Many of the values can be checked in the item history of the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver)"
  - "Official notes: [Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), read with a tool that summarises. \"No line found\" is not proof that there was none"
---
# Ragdolling over time

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Ragdolling over time**{ .infobox-title }

![](../assets/icons/jump-pack.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

Players often say that ragdolling was turned up quietly, fixed, and turned up again. The numbers of 104 builds do not show that. The limit for divers never moved, and old enemy attacks got slightly softer. A few attacks did get harder without a line in the notes.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## The short version

1. **The limit never changed.** A diver is thrown at a push of 25 or more, in every build since launch.
2. **Old enemies got a bit softer.** New enemies and new gear brought more hard hits.
3. **Nothing rose before Python Commandos.** That warbond of 2025-12-02 sells an armour against being knocked down. No push or blast size changed between 2025-10-23 and that day, and on the day itself enemy values fell.
4. **Some rises had no note that we found.** They came between February and June 2025.

## What changed, build by build

Attacks and hazards that hit divers. 25 or more throws a diver.

| Build | Change | In the notes? |
|---|---|---|
| 2024-03-20 | Meteor: push 30 to 35, stagger ring 17 to 23 m | No line found |
| 2024-08-06 | Bunker Turret, blast: 50 to 35. Heavy rocket, blast: 50 to 40 | No line found |
| 2024-08-20 | Rocket Devastator, blast: 2 to 1.65 m. Impaler tentacle: 2.8 to 1.8 m | Yes |
| 2024-09-17 | Impaler tentacle: push 80 to 40, impulse 40 to 20 | In general terms |
| 2025-02-04 | **Up:** Brood Commander charge 30 to 40, Stalker tongue 35 to 40 | No line found |
| 2025-02-04 | Mushroom burst: push 55 to 25, impulse 55 to 10 | No line found |
| 2025-05-20 | **Up:** large Illuminate energy ball 30 to 50, impulse 30 to 80 | No line found |
| 2025-06-10 | **Up:** exploding jump pack of a bot officer 20 to 40, damage 130 to 500 | No line found |
| 2025-06-10 | Illuminate cannon, probably the Leviathan's: 60 to 40 | No line found |
| 2025-06-24 | Leviathan cannon, blast: 30 to 15 | Yes |
| 2025-07-15 | Firebomb and Stun hellpods: 80 to 15 | Yes |
| 2025-09-02 | Stun effects: push up to 50, impulse to 0, so they stagger and do not throw | Yes |
| 2025-10-23 | Bunker Turret and War Strider shot, blast: 35 to 15 | Yes |
| 2025-11-04, 2025-11-18 | Nothing | |
| 2025-12-02 | War Strider grenade 50 to 30. Bile Spewer artillery 70 to 30, impulse 60 to 40. Stalker tongue 40 to 35 | Yes |
| 2026-02-03 | Crescent Overseer artillery 0 to 5. War Strider and mortar grenades, direct hit: 40 to 30 | First one yes |
| 2026-04-28 | Rocket Devastator, direct hit: 50 to 35 | Yes |
| 2026-06-16 | **Up:** ice plant 15 to 25 | No line found |
| 2026-08-12 | **Up:** Veracitor melee against exosuits 25 to 40 | Yes |
| 2026-09-22 | Ice plant back to 15 | Yes |

## The whole picture

| | Launch | 2026-12-10 |
|---|---|---|
| Average push of the 93 enemy attacks that existed at launch | 29.3 | 27.9 |
| Of those 93, how many reach 25 | 44 | 42 |
| Share of all attacks that reach 25, player gear included | 45% | 49% |

The share grew because of what was added: 51% of the entries that are new since launch reach 25. That count does not split player gear from enemies. The biggest single step came with Into the Unjust (2025-09-02), with 22 new entries.

## Two well known cases

**Rocket Devastator**

| Build | Change |
|---|---|
| 2024-02-08 | Direct hit 50, blast 30, rings of 1, 2 and 3.5 m |
| 2024-08-20 | Rings of 0.65, 1.65 and 3.15 m |
| 2024-09-17 | The rocket goes off within 0.1 m of a target instead of 0.25 m |
| 2026-04-28 | Direct hit 35 |

The blast was always 30. A rocket that lands within 1.65 m still throws you. The patches made near misses rarer, not harmless.

**Bunker Turret**

| Build | Change |
|---|---|
| 2024-02-08 | Direct hit 40, blast 50 |
| 2024-08-06 | Blast 35, which still throws |
| 2025-10-23 | Blast 15, which does not. Its damage rose from 50 to 65 and the inner ring from 0.6 to 1 m |

The direct hit is still 40.

## Does more armour penetration mean more push?

Not as a rule. We looked at every time an attack gained one or the other:

| Change to an attack | Times | Push up | Push down | Push the same |
|---|---|---|---|---|
| Armour penetration raised | 152 | 7 | 5 | 140 |
| Durable damage raised | 242 | 16 | 3 | 223 |

On 2026-06-16, 82 attacks got more armour penetration, and none of them more push.

Two stratagems did get both in one patch:

| Build | Direct hit of | Armour penetration | Push |
|---|---|---|---|
| 2024-06-13 | Eagle Strafing Run | 4 to 5 | 30 to 35. Its blast went from 40 to 35 |
| 2024-09-17 | Eagle 110mm Rocket Pods | 6 to 7 | 20 to 35, and 40 since 2025-05-13 |

## Why it can still feel worse

- **Many cuts stopped above 25.** From 50 to 35 looks like a lot, and you fly all the same.
- **New enemies** add new ways to be thrown.
- **More shots** mean more falls, with the same numbers.
- **Bugs.** Ragdolling was in the official list of known issues from November 2024.

## What this cannot show

- Changes in the program code or on the servers.
- How often enemies attack, how many there are, or how well they aim.
- What anybody intended.
- Builds that nobody saved.

!!! warning "A trap when comparing builds"
    Newer builds have no names for these entries, so people carry the old names over by position. Between January and February 2026 two of them swapped places. It looks like a change and is none. Always check which attack uses an entry.

Today's values are on [Enemy attack numbers](../concepts/enemy-numbers.md) and [Weapon and stratagem numbers](../concepts/weapon-numbers.md).

<!-- page-foot:start -->
## Sources

1. Own comparison of the push, impulse and blast size of every attack in 104 saved builds, 2024-02-08 to 2026-12-10
2. Many of the values can be checked in the item history of the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver)
3. Official notes: [Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), read with a tool that summarises. "No line found" is not proof that there was none

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Format changes](../history/format-changes.md) · [Patch by patch](../history/patches.md) · **Ragdolling over time** · [File types by count](../history/file-types.md) · [The Backgammon playtest](../history/backgammon.md) · [Traces of older plans](../history/traces.md) · [Helldivers 1](../history/helldivers-1.md) |

</div>
<!-- page-foot:end -->
