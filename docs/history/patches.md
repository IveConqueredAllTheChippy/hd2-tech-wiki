---
title: "Patch by patch"
description: "Every saved build next to its official patch notes, with the files that came and went."
type: concept
confidence: partly
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-29
picture: icons/list.svg
sources:
  - "Files: own count over 104 saved builds"
  - "Patches and dates: [official Steam news for Helldivers 2](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850)"
  - "Second list for version numbers: [patch timeline on Speedrun.com](https://www.speedrun.com/HELLDIVERS_2_Category_Extensions/guides/lvo1w)"
---
# Patch by patch

<!-- page-info:start -->
<div class="infobox partly" markdown>

**Patch by patch**{ .infobox-title }

![](../assets/icons/list.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Partly confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-29 |

</div>
<!-- page-info:end -->

Patch notes say what players should notice. The files show what was really replaced. This page puts the two side by side, so you can go from "it broke in October" to the right build and the right notes.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## How to read the tables

- **New** and **Gone** count file names that appear or disappear. A file that only changed its content is **not** counted, so an empty row does not mean that nothing changed.
- Sound files are left out, because the count of streams is not comparable since the slim install.
- **Patch** links to the official post on Steam. An asterisk means that the post's title has another number, probably a typing mistake. See below.

## Where the notes and the files agree

| Build | The notes say | The files show |
|---|---|---|
| 2025-12-02 | A slim install as a beta, about 23 GB instead of 154 GB | A new container, [slim bundles](../formats/bundles.md) |
| 2026-01-22 | Slim becomes the default | From here on, builds use `bundles.NN.nxa` |
| 2026-04-28 | Many mostly visual health zones of exosuits removed, for speed | 31 bodies for breakable parts left the Patriot's [collision file](../formats/physics.md) |
| 2026-05-29 | New upscalers, variable rate shading | 47 new [shader libraries](../formats/shaders.md), and nearly nothing else |
| 2026-12-08 | A combat belt with two slots for small utility items | The player skeleton got a [91st bone](../formats/bones.md#the-player-skeleton-changed), `attach_utility_slot` |

The last one explains why animation mods broke that day: the new belt needed a place on the body. That link is our conclusion. The notes do not mention the skeleton.

## What we found no word about

We searched the notes of these patches for it and found nothing.

| Build | Change in the files |
|---|---|
| 2026-03-17 | Videos move from Bink 1 (`bik`) to [Bink 2](../formats/bink.md) (`bk2`) |
| 2026-04-28 | The first [XAML menus](../formats/xaml.md), 239 files, with their own `ttf` and `otf` fonts |

## Builds that were cleaned up again

Two builds carried files that were gone in the next one:

- **2025-12-05**, a build of the slim beta: 3,039 files. Most came back in later builds.
- **2026-03-17**: 2,093 files, gone the day after. Most came back too.

If a tool finds a model only in one of these, that is why.

## 2024

| Build | Patch | Files | New | Gone | Most of the new ones |
|---|---|---|---|---|---|
| 2024-02-08 | Launch | 0 | | | |
| 2024-02-09 | [01.000.004](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5589599109270039562) | 40,569 |  |  |  |
| 2024-02-12 | [01.000.005](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5589599109280829234) | 40,569 |  |  |  |
| 2024-02-14 | [01.000.006](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5750603429271964525) | 40,569 |  |  |  |
| 2024-02-15 | [01.000.007](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/8033928544491845182) | 40,569 |  |  |  |
| 2024-02-16 | [01.000.008](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/8033928544495490813) | 40,569 |  |  |  |
| 2024-02-17 | [01.000.009](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/8033928544499354974) | 40,569 |  |  |  |
| 2024-02-20 | [01.000.010](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/8033928544511595918) | 40,569 |  |  |  |
| 2024-02-22 | [01.000.011](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5728086065181430776) | 40,569 |  |  |  |
| 2024-02-23 | [01.000.012](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5728086065185076982) | 40,569 |  |  |  |
| 2024-02-28 | [01.000.013](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5688680204366014911) | 40,570 | 1 |  |  |
| 2024-03-06 | [01.000.100](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5679673637648064412) | 40,492 | 724 | 802 | `texture` 183, `animation` 120, `material` 103 |
| 2024-03-07 | No post found | 40,490 | 4 | 6 |  |
| 2024-03-12 | [01.000.102](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5679673637669908315) | 40,491 | 1 |  |  |
| 2024-03-20 | [01.000.103](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5686430301713851678) | 40,492 | 1 |  |  |
| 2024-03-26 | [01.000.104](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5686430301735711456) | 40,492 |  |  |  |
| 2024-04-02 | [01.000.200](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5749481331454547085) | 40,574 | 1,061 | 979 | `texture` 285, `unit` 258, `physics` 130 |
| 2024-04-03 | [01.000.201](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5756237364303846301) | 40,574 |  |  |  |
| 2024-04-09 | [01.000.202](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5756237364325717626) | 40,573 |  | 1 |  |
| 2024-04-16 | [01.000.203](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6474562312198731215) | 40,573 |  |  |  |
| 2024-04-29 | [01.000.300](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5759616966678500526) | 40,582 | 394 | 385 | `texture` 136, `material` 65, `package` 48 |
| 2024-05-02 | [01.000.301](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5766372999942968186) | 40,582 |  |  |  |
| 2024-05-07 | [01.000.302](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5766372999961194641) | 40,584 | 2 |  |  |
| 2024-05-08 | [01.000.303](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5768625435391331661) | 40,584 |  |  |  |
| 2024-05-14 | [01.000.304](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5768625435413203266) | 40,584 |  |  |  |
| 2024-06-01 | [01.000.305](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5742731639336580135) | 40,584 |  |  |  |
| 2024-06-13 | [01.000.400](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6890025005348276470) | 40,579 | 1,044 | 1,049 | `texture` 353, `material` 190, `animation` 159 |
| 2024-06-18 | [01.000.402](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6890025005366505178) | 40,520 |  | 59 |  |
| 2024-06-25 | [01.000.403](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5759622039993783420) | 40,529 | 9 |  |  |
| 2024-07-04 | [01.000.404](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5842939267334567045) | 40,529 |  |  |  |
| 2024-07-10 | [01.000.405](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5842939267356328728) | 40,529 |  |  |  |
| 2024-08-06 | [01.001.002](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5963413728352726120) | 41,394 | 971 | 106 | `texture` 334, `unit` 146, `material` 137 |
| 2024-08-13 | [01.001.003](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5963414363408442805) | 41,394 |  |  |  |
| 2024-08-20 | [01.001.004](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6909171012613253258) | 41,394 |  |  |  |
| 2024-08-21 | [01.001.005](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5875595438684288327) | 41,394 |  |  |  |
| 2024-09-17 | [01.001.100](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6250522009530732352) | 41,543 | 566 | 417 | `animation` 184, `material` 116, `texture` 114 |
| 2024-09-18 | [01.001.101](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6341720536499099567)\* | 41,543 |  |  |  |
| 2024-09-24 | [01.001.102](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6341720536520248065) | 41,543 |  |  |  |
| 2024-10-01 | [01.001.103](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6339469370199600107) | 41,608 | 65 |  | `material` 21, `texture` 21, `unit` 21 |
| 2024-10-15 | [01.001.104](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6211118320240873195) | 41,615 | 7 |  |  |
| 2024-10-29 | [01.001.201](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6212245217911980374) | 42,808 | 1,434 | 241 | `texture` 1,253, `material` 53, `animation` 38 |
| 2024-11-05 | [01.001.202](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6146943657174057052) | 42,808 |  |  |  |
| 2024-11-12 | [01.001.203](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6148070194801752195) | 42,810 | 2 |  |  |
| 2024-12-13 | [01.002.001](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1785774543543525) | 45,330 | 3,275 | 755 | `animation` 808, `texture` 788, `material` 494 |
| 2024-12-17 | [01.002.002](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1785774543682437) | 45,331 | 1 |  |  |
| 2024-12-18 | [01.002.003](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1786409468838210)\* | 45,331 |  |  |  |

## 2025

| Build | Patch | Files | New | Gone | Most of the new ones |
|---|---|---|---|---|---|
| 2025-01-14 | [01.002.005](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1788311419172151) | 45,332 | 1 |  |  |
| 2025-02-04 | [01.002.101](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1790214123239446) | 45,514 | 3,456 | 3,274 | `texture` 1,560, `material` 1,234, `unit` 200 |
| 2025-02-11 | [01.002.103](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1790848102778271) | 45,534 | 20 |  | `texture` 12, `material` 4, `package` 1 |
| 2025-02-12 | [01.002.104](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1791482680856624) | 45,534 |  |  |  |
| 2025-02-18 | [01.002.105](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1791580426121311) | 45,534 | 4 | 4 |  |
| 2025-02-19 | [01.002.106](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1792116353159820) | 45,534 |  |  |  |
| 2025-03-18 | [01.002.200](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1794102528231829) | 46,221 | 776 | 89 | `texture` 213, `animation` 135, `material` 133 |
| 2025-03-25 | [01.002.201](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1794830911028846) | 46,223 | 2 |  |  |
| 2025-04-01 | [01.002.202](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1795283637975284) | 46,223 |  |  |  |
| 2025-04-04 | [01.002.203](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1795917897352210) | 46,223 |  |  |  |
| 2025-05-13 | [01.003.000](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1799088287984307) | 49,293 | 3,484 | 414 | `texture` 936, `animation` 597, `material` 492 |
| 2025-05-16 | [01.003.001](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1799817379495347) | 49,293 |  |  |  |
| 2025-05-20 | [01.003.002](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1799817379623310) | 49,370 | 95 | 18 | `animation` 33, `texture` 21, `material` 15 |
| 2025-05-27 | [01.003.003](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1800357164562071) | 49,370 |  |  |  |
| 2025-05-30 | [01.003.004](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1800991756338403) | 49,370 |  |  |  |
| 2025-06-10 | [01.003.101](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1801617199551135) | 50,688 | 1,385 | 67 | `texture` 344, `unit` 264, `physics` 209 |
| 2025-06-12 | [01.003.102](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1802354289556614) | 50,688 |  |  |  |
| 2025-06-17 | [01.003.103](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1802354289717990) | 50,694 | 6 |  |  |
| 2025-06-24 | [01.003.104](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1802893906885230) | 50,698 | 4 |  |  |
| 2025-06-27 | No post found | 50,698 |  |  |  |
| 2025-07-15 | [01.003.200](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1805065414359608) | 51,907 | 1,426 | 217 | `texture` 400, `unit` 247, `animation` 210 |
| 2025-07-16 | [01.003.201](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1805431065297162) | 51,907 |  |  |  |
| 2025-08-05 | [01.003.202](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1806698490838553) | 51,907 |  |  |  |
| 2025-08-26 | [01.003.302](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1808601382601176) | 53,117 | 1,210 |  | `texture` 433, `material` 202, `unit` 191 |
| 2025-08-29 | [01.003.303](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809235871613628) | 53,117 |  |  |  |
| 2025-09-02 | [01.004.000](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809235871742769) | 54,370 | 1,467 | 214 | `texture` 458, `material` 227, `animation` 179 |
| 2025-09-04 | [01.004.001](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809869180029516) | 54,378 | 8 |  |  |
| 2025-09-16 | [01.004.002](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1810503566574689)\* | 54,383 | 5 |  |  |
| 2025-10-23 | [4.1.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1814309641437204) | 53,678 | 2,068 | 2,773 | `texture` 583, `material` 393, `unit` 280 |
| 2025-11-04 | [4.1.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1815034433029683) | 53,674 | 30 | 34 | `texture` 16, `material` 14 |
| 2025-11-18 | [4.1.2](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1816307528973177) | 53,674 |  |  |  |
| 2025-12-02 | [5.0.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1817483467047924) | 54,342 | 882 | 214 | `texture` 257, `animation` 146, `unit` 136 |
| 2025-12-05 | No post found | 57,381 | 3,039 |  | `texture` 926, `unit` 533, `material` 483 |

## 2026

| Build | Patch | Files | New | Gone | Most of the new ones |
|---|---|---|---|---|---|
| 2026-01-22 | [5.0.2](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1822556746158519) | 54,358 | 16 | 3,039 |  |
| 2026-02-03 | [6.0.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823191198616322) | 56,781 | 3,047 | 624 | `texture` 875, `material` 447, `unit` 437 |
| 2026-02-10 | [6.0.3](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823825466508476) | 56,781 |  |  |  |
| 2026-03-17 | [6.1.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1826992588603352) | 60,058 | 3,874 | 597 | `texture` 1,282, `material` 617, `unit` 513 |
| 2026-03-18 | No post found | 57,978 | 13 | 2,093 |  |
| 2026-03-25 | [6.1.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1827626365767668) | 57,978 |  |  |  |
| 2026-04-14 | No post found | 57,978 |  |  |  |
| 2026-04-28 | [6.2.2](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1830797770244667) | 59,824 | 2,483 | 637 | `texture` 911, `material` 438, `xaml` 239 |
| 2026-05-06 | [6.2.3](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502808266) | 59,824 |  |  |  |
| 2026-05-19 | [6.2.4](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832700592800413) | 59,824 |  |  |  |
| 2026-05-29 | [6.2.5](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1833968530890469) | 59,869 | 47 | 2 | `shader_library` 47 |
| 2026-06-09 | [6.2.6](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1834602721201568) | 59,869 |  |  |  |
| 2026-06-16 | [6.3.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835236783573530) | 60,898 | 1,245 | 216 | `texture` 443, `material` 234, `unit` 135 |
| 2026-07-07 | [6.3.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165577515) | 60,898 |  |  |  |
| 2026-08-12 | [7.0.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840944183773413) | 63,514 | 2,765 | 149 | `texture` 702, `animation` 604, `material` 400 |
| 2026-08-17 | [7.0.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840944183785447) | 63,514 |  |  |  |
| 2026-08-25 | [7.0.2](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1841579228677702) | 63,514 |  |  |  |
| 2026-09-22 | [7.1.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844115010503588) | 63,687 | 1,753 | 1,580 | `texture` 708, `material` 338, `unit` 216 |
| 2026-09-24 | [7.1.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844751498220713) | 63,687 |  |  |  |
| 2026-10-20 | [7.2.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846651706694344) | 64,302 | 2,025 | 1,410 | `texture` 667, `material` 274, `unit` 271 |
| 2026-10-22 | [7.2.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114032347) | 64,302 |  |  |  |
| 2026-10-29 | [7.2.2](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847920302234123) | 64,302 |  |  |  |
| 2026-11-11 | [7.2.3](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849192144178073) | 64,302 |  |  |  |
| 2026-12-08 | [8.0.0](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1851095567590636) | 65,932 | 3,148 | 1,518 | `texture` 928, `material` 552, `animation` 458 |
| 2026-12-10 | [8.0.1](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1851729137114402) | 65,932 |  |  |  |

## Numbers in post titles

| Date | Title on Steam | Fits the order |
|---|---|---|
| 2024-09-18 | 01.001.001 | 01.001.101, also on the second list |
| 2024-12-18 | 01.002.203 | 01.002.003, our guess |
| 2025-09-16 | 01.400.002 | 01.004.002, our guess |

The post of 2 September 2025 has no number. The second list calls it 1.004.000. From October 2025 on, the game uses short numbers such as 4.1.0.

## Not known

- What the builds without a post changed.
- Which existing files changed their content in each patch. Counting that needs every version of every file.

<!-- page-foot:start -->
## Sources

1. Files: own count over 104 saved builds
2. Patches and dates: [official Steam news for Helldivers 2](https://store.steampowered.com/news/posts/?feed=steam_community_announcements&appids=553850)
3. Second list for version numbers: [patch timeline on Speedrun.com](https://www.speedrun.com/HELLDIVERS_2_Category_Extensions/guides/lvo1w)

<div class="navbox" markdown>

**[Game versions](../history/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Format changes](../history/format-changes.md) · **Patch by patch** · [Ragdolling over time](../history/ragdolls.md) · [File types by count](../history/file-types.md) · [The Backgammon playtest](../history/backgammon.md) · [Traces of older plans](../history/traces.md) · [Helldivers 1](../history/helldivers-1.md) |

</div>
<!-- page-foot:end -->
