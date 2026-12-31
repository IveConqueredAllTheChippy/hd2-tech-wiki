---
title: "Explosions, cover and armour"
description: "What a hit does to health, what it does to your feet, and why the two are separate."
type: concept
confidence: partly
builds: "August 2023, launch build, 2026-12-10"
verified: 2026-12-30
picture: icons/airstrike.svg
sources:
  - "Rules: read from a build of August 2023, in our own words. Nobody has checked them on current code"
  - "Example numbers: launch build and build 2026-12-10, see [Enemy attack numbers](enemy-numbers.md)"
  - "Later change to equal armour: [official Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), patch of 2024-09-17"
---
# Explosions, cover and armour

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Explosions, cover and armour**{ .infobox-title }

![](../assets/icons/airstrike.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | August 2023<br>launch build<br>2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A hit carries three separate numbers. **Damage** takes health. **Force strength** decides *if* the target staggers or flies. **Force impulse** decides *how far* it flies. More damage does not mean more push.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Armour is a switch for the push

1. Compare armour penetration with the armour of the part that was hit. A shallow angle often lowers the penetration first.
2. **Below the armour:** no damage and no push.
3. **Equal:** reduced damage and the **full** push. It was half the damage in August 2023, and the notes of 2024-09-17 raised it to 65%.
4. **Above:** full damage and full push.

So more penetration never makes a push bigger. It only turns the push on for targets that used to block the hit. The same rule holds for bullets, blasts and melee.

- **Durable damage** changes how much health a sturdy part loses, and nothing else.
- **Fire, gas and beams** have no push at all.
- **Shields** that take a hit do not pass on a stagger.
- **A bullet that passes through** loses penetration by the highest armour it met. Its push stays the same, so the second target gets all of it or none.
- **A killing hit** can throw the body without the usual test. More damage can therefore look like more push.

## A blast has three rings

| Ring | Damage | Push |
|---|---|---|
| Inside the inner radius | Full | Full |
| Inner to outer radius | Falls to 0, quickly at first | **Full strength.** The speed never drops below 75% |
| Outer to stagger radius | None | No throw, at most a light stagger |

With d the way from the inner to the outer radius, 0 to 1:

```
damage left = 1 - sqrt(d)
```

At the edge of a blast you lose almost no health and still fly. The distance is measured to the part of the body that was touched. Lying down outside the inner radius cuts the damage to a tenth and leaves the push alone.

## Cover

- The **target** says how cover counts for it: never, only outside the inner radius, or always. For a diver it is the middle one.
- The test is one straight line from the blast to the point that was hit. Things the blast can destroy do not count as cover.
- The result cancels **only the damage**. The push is sent on its own way.

So cover can save your health while you still go flying.

## Examples, then and now

| Blast | Launch: rings | Push | 2026-12-10: rings | Push |
|---|---|---|---|---|
| Rocket of the Rocket Devastator | 1, 2, 3.5 m | **30** | 0.65, 1.65, 3.15 m | **30** |
| Bunker Turret shell | 0.6, 3, 5 m | **50** | 1, 3, 5 m | 15 |
| Cannon Turret shell | 1.2, 6, 8 m | **50** | 1.2, 6, 8 m | **50** |

A diver flies at 25. A Cannon Turret shell that lands 4 m away leaves about a quarter of its damage and all of its push.

More penetration does not come with more push in practice either. In 104 builds an attack gained penetration 152 times, and its push rose in 7 of them. Every value is on [Enemy attack numbers](enemy-numbers.md) and [Weapon and stratagem numbers](weapon-numbers.md), and what moved is on [Ragdolling over time](../history/ragdolls.md).

## How to test it

Stand behind a solid wall, about 3 m from where a cannon turret shell lands. If you keep your health and fly anyway, the August 2023 rule still holds. Please [send in what you see](../contribute/index.md), with the date.

## Not known

- Whether current code still works this way. Explosions have gained settings since launch that nobody has named.
- Very large blasts, such as the 500 kg bomb. They use a path of their own that spreads over time.
- How armour passives reduce the push.

<!-- page-foot:start -->
## Sources

1. Rules: read from a build of August 2023, in our own words. Nobody has checked them on current code
2. Example numbers: launch build and build 2026-12-10, see [Enemy attack numbers](enemy-numbers.md)
3. Later change to equal armour: [official Steam news](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850), patch of 2024-09-17

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · **Explosions, cover and armour** · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
