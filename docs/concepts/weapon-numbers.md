---
title: "Weapon and stratagem numbers"
description: "Damage, armour penetration, push and blast size of every weapon, grenade and stratagem we could read."
type: concept
confidence: confirmed
builds: "2026-12-10"
verified: 2026-12-30
picture: icons/target.svg
sources:
  - "Numbers: the item history in the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver), which lists stats for every saved build. Build 2026-12-10 is used here"
  - "Cross-check: the push, damage and armour values match the generated damage list in [upstream Filediver](https://github.com/xypwn/filediver)"
  - "What the numbers do: see [Explosions, cover and armour](explosions-and-armour.md)"
---
# Weapon and stratagem numbers

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**Weapon and stratagem numbers**{ .infobox-title }

![](../assets/icons/target.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

What each hit of a player weapon carries, in one place. The damage column says little about what a hit does to your feet: a stun grenade does no damage and has more push than a frag grenade.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

!!! note "One build only"
    These are the values of build 2026-12-10. A balance patch can change any of them. Compare your build before you rely on a number.

## How to read the tables

| Column | Meaning |
|---|---|
| Damage | Against ordinary body parts, for one hit. Shotguns: for one pellet. Beams and arcs: see the note below |
| Durable | Against fully durable parts. Parts in between get a mix |
| AP | Armour penetration. Four numbers are for four hit angles, from straight on to grazing. One number: only the first is set, as in most blasts and swings |
| Push | Force strength. **Bold** means 25 or more, enough to throw a diver |
| Throw | Force impulse: how far something flies once it is thrown |
| Rings | Inner, outer and stagger radius of a blast in metres |

**Beams, arcs and sprays** hit many times a second. Their number is the stored one, and this page does not say how often it counts.

**Overcharge accident** is the blast when you hold the trigger too long.

## Primary weapons

| Item | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| StA-11 SMG | Direct hit | 100 | 20 | 2 / 2 / 2 / 0 | 10 | 5 |  |
| StA-52 Assault Rifle | Direct hit | 90 | 22 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Accelerator Rifle | Direct hit | 250 | 125 | 3 / 3 / 3 / 0 | 15 | 10 |  |
|  | Blast | 100 | 100 | 3 | 10 | 7 | 1 / 2 / 2 |
|  | Overcharge accident | 300 | 300 | 3 | 5 | 40 | 0.4 / 2 / 3 |
| Adjudicator | Direct hit | 95 | 23 | 3 / 3 / 3 / 1 | 15 | 12 |  |
| Amendment | Direct hit | 200 | 50 | 2 / 2 / 2 / 0 | 20 | 14 |  |
| Arbitrator | Direct hit | 70 | 20 | 2 / 2 / 2 / 0 | 15 | 12 |  |
| MA5C Assault Rifle | Direct hit | 90 | 20 | 3 / 3 / 3 / 0 | 15 | 10 |  |
| Blitzer | Arc | 50 | 35 | 3 / 3 / 3 / 0 | **30** | 25 |  |
| Breaker | Direct hit | 36 | 8 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Breaker Incendiary | Direct hit | 20 | 10 | 2 / 2 / 2 / 0 | 10 | 10 |  |
| Breaker Spray & Pray | Direct hit | 18 | 5 | 2 / 2 / 2 / 0 | 3 | 1 |  |
| Censor | Direct hit | 165 | 45 | 2 / 2 / 2 / 0 | 20 | 14 |  |
| Constitution | Direct hit | 180 | 50 | 3 / 3 / 3 / 0 | 20 | 14 |  |
| Cookout | Direct hit | 16 | 3 | 2 / 2 / 2 / 0 | **35** | 20 |  |
| Coyote | Direct hit | 75 | 10 | 3 / 3 / 3 / 0 | 12 | 12 |  |
| Deadeye | Direct hit | 300 | 100 | 3 / 3 / 3 / 0 | **30** | 35 |  |
| Defender | Direct hit | 110 | 22 | 2 / 2 / 2 / 0 | 10 | 5 |  |
| Diligence | Direct hit | 165 | 45 | 2 / 2 / 2 / 0 | 15 | 14 |  |
| Diligence Counter Sniper | Direct hit | 200 | 50 | 3 / 3 / 3 / 0 | 20 | 14 |  |
| Dominator | Direct hit | 275 | 90 | 3 / 3 / 3 / 0 | **35** | 15 |  |
| Double Freedom | Direct hit | 70 | 35 | 3 / 3 / 3 / 0 | **35** | 30 |  |
| Double-Edge Sickle | Cold | 60 | 6 | 2 / 2 / 2 / 0 | 10 | 10 |  |
|  | Warm | 55 | 5 | 3 / 3 / 3 / 0 | 10 | 10 |  |
|  | Hot | 70 | 7 | 3 / 3 / 3 / 0 | 10 | 10 |  |
|  | Hottest | 70 | 7 | 4 / 4 / 4 / 0 | 10 | 10 |  |
| Eruptor | Direct hit | 230 | 115 | 4 / 4 / 4 / 0 | **35** | 20 |  |
|  | Blast | 225 | 225 | 3 | **35** | 40 | 4 / 7 / 8 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Evictor | Direct hit | 50 | 2 | 3 / 3 / 3 / 0 | **30** | 10 |  |
|  | Blast | 440 | 440 | 3 | **25** | 30 | 2.25 / 5.5 / 8 |
| Exploding Crossbow | Direct hit | 270 | 50 | 3 / 3 / 3 / 0 | **30** | 10 |  |
|  | Blast | 350 | 350 | 3 / 3 / 3 / 0 | **25** | 30 | 3 / 6 / 7 |
| Gallant | Direct hit | 65 | 13 | 3 / 3 / 3 / 0 | 10 | 4 |  |
| Halt | Flechette round | 35 | 10 | 3 / 3 / 3 / 0 | 20 | 20 |  |
|  | Stun round | 6 | 2 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Hot-shot Marksman Rifle | Direct hit | 275 | 40 | 3 / 3 / 3 / 0 | 20 | 14 |  |
| Hyena | Direct hit | 220 | 45 | 3 / 3 / 3 / 0 | 20 | 14 |  |
| Knight | Direct hit | 90 | 18 | 2 / 2 / 2 / 0 | 10 | 5 |  |
| Lasgun | Beam | 40 | 10 | 4 / 4 / 4 / 0 | 10 | 10 |  |
|  | Blast | 1000 | 1000 | 6 / 6 / 6 / 6 | **50** | 20 | 2 / 12 / 25 |
| Liberator | Direct hit | 90 | 22 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Liberator Carbine | Direct hit | 90 | 22 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Liberator Concussive | Direct hit | 75 | 35 | 2 / 2 / 2 / 2 | **35** | 60 |  |
| Liberator Legacy | Direct hit | 90 | 22 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Liberator Penetrator | Direct hit | 65 | 15 | 3 / 3 / 3 / 0 | 10 | 10 |  |
| M90A Shotgun | Direct hit | 66 | 24 | 2 / 2 / 2 / 0 | **35** | 30 |  |
| One-Two | Direct hit | 95 | 24 | 2 / 2 / 2 / 0 | 15 | 12 |  |
| Pacifier | Direct hit | 55 | 10 | 3 / 3 / 3 / 0 | 15 | 10 |  |
| Pummeler | Direct hit | 85 | 17 | 2 / 2 / 2 / 0 | 15 | 5 |  |
| Punisher | Direct hit | 54 | 15 | 2 / 2 / 2 / 0 | **35** | 30 |  |
| Punisher Plasma | Direct hit | 0 | 0 | 2 / 2 / 2 / 0 | 20 | 10 |  |
|  | Blast | 225 | 225 | 3 / 3 / 3 / 0 | **35** | 30 | 2.3 / 3 / 4 |
| Purifier | Direct hit | 200 | 100 | 3 / 3 / 3 / 0 | 20 | 10 |  |
|  | Full charge blast | 300 | 300 | 3 / 3 / 3 / 0 | **35** | 30 | 2.9 / 3 / 4 |
|  | Overcharge accident | 300 | 300 | 3 | 5 | 40 | 0.4 / 2 / 3 |
|  | Half charge blast | 75 | 75 | 3 | 10 | 7 | 1 / 2 / 2 |
| Reprimand | Direct hit | 140 | 32 | 3 / 3 / 3 / 0 | 15 | 10 |  |
| Sai | Direct hit | 80 | 4 | 3 / 3 / 3 / 0 | 10 | 10 |  |
| Scorcher | Direct hit | 100 | 50 | 2 / 2 / 2 / 0 | 20 | 10 |  |
|  | Blast | 100 | 100 | 3 | 10 | 7 | 1 / 2 / 2 |
| Scythe | Beam | 350 | 70 | 2 / 2 / 2 / 0 | 0 | 0 |  |
| Shear | Beam | 350 | 70 | 2 / 2 / 2 / 0 | 0 | 0 |  |
| Sickle | Direct hit | 60 | 6 | 2 / 2 / 2 / 0 | 10 | 10 |  |
| Sightliner | Direct hit | 350 | 205 | 4 / 4 / 4 / 0 | 20 | 25 |  |
| Slugger | Direct hit | 330 | 90 | 3 / 3 / 3 / 0 | **30** | 35 |  |
| M7S SMG | Direct hit | 90 | 18 | 2 / 2 / 2 / 0 | 10 | 5 |  |
| Stoker | Direct hit | 130 | 30 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Suppressor | Direct hit | 80 | 20 | 2 / 2 / 2 / 0 | 10 | 10 |  |
| Sweeper | Direct hit | 42 | 11 | 3 / 3 / 3 / 0 | 20 | 20 |  |
| Tenderizer | Direct hit | 105 | 30 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Torcher | Spray | 2 | 2 | 4 / 4 / 4 / 0 | 5 | 5 |  |
| Trident | Beam | 60 | 6 | 2 / 2 / 2 / 0 | 10 | 10 |  |
| Variable | Direct hit | 85 | 23 | 2 / 2 / 2 / 0 | 10 | 4 |  |

## Sidearms and melee

| Item | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Bolt Pistol | Direct hit | 325 | 115 | 4 / 4 / 4 / 0 | **35** | 15 |  |
|  | Blast | 175 | 175 | 3 | **35** | 5 | 1 / 3.5 / 5 |
| Breacher | Direct hit | 60 | 0 | 4 / 4 / 3 / 0 | 10 | 10 |  |
|  | Blast | 1940 | 0 | none | 0 | 0 | 1 / 1 / 0 |
| Bushwhacker | Direct hit | 54 | 15 | 2 / 2 / 2 / 0 | **35** | 30 |  |
| Combat Hatchet | Swing | 240 | 120 | 3 | **25** | 30 |  |
| Crisper | Spray | 2 | 2 | 4 / 4 / 4 / 0 | 5 | 5 |  |
| Crysknife | Swing | 188 | 98 | 3 | **25** | 30 |  |
| Dagger | Beam | 250 | 50 | 2 / 2 / 2 / 0 | 0 | 0 |  |
| Entrenchment Tool | Swing | 165 | 83 | 3 | **25** | 30 |  |
| Grenade Pistol | Direct hit | 250 | 250 | 3 / 3 / 3 / 0 | **40** | 10 |  |
|  | Blast | 400 | 400 | 3 | **25** | 30 | 2.25 / 6.5 / 8 |
| Loyalist | Quick shot | 100 | 50 | 2 / 2 / 2 / 0 | 20 | 10 |  |
|  | Quick shot blast | 25 | 25 | 3 | 10 | 5 | 0.75 / 1.5 / 2 |
|  | Charged shot | 150 | 75 | 3 / 3 / 3 / 0 | 20 | 10 |  |
|  | Overcharge accident | 300 | 300 | 3 | 5 | 40 | 0.4 / 2 / 3 |
|  | Half charge blast | 75 | 75 | 3 | 10 | 7 | 1 / 2 / 2 |
|  | Full charge blast | 225 | 225 | 3 / 3 / 3 / 0 | **35** | 30 | 2.9 / 3 / 4 |
| M6C Pistol | Direct hit | 125 | 28 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Machete | Swing | 300 | 150 | 3 | **30** | 10 |  |
| Missile Pistol | Direct hit | 1000 | 1000 | 5 / 5 / 5 / 0 | **40** | 25 |  |
|  | Blast | 300 | 300 | 3 | **40** | 40 | 2 / 4 / 12 |
| Mist | Direct hit | 110 | 18 | 2 / 2 / 2 / 0 | 10 | 4 |  |
| Peacemaker | Direct hit | 100 | 32 | 2 / 2 / 2 / 0 | 10 | 4 |  |
| Re-educator | Direct hit | 60 | 10 | 4 / 4 / 3 / 0 | 1 | 1 |  |
| Redeemer | Direct hit | 70 | 12 | 2 / 2 / 2 / 0 | 10 | 4 |  |
| Saber | Swing | 188 | 98 | 3 | **25** | 30 |  |
| Senator | Direct hit | 225 | 75 | 4 / 4 / 4 / 0 | 20 | 10 |  |
| Stun Baton | Swing | 120 | 60 | 3 | **35** | 30 |  |
| Stun Lance | Swing | 165 | 83 | 3 | **35** | 30 |  |
| Talon | Direct hit | 200 | 20 | 3 / 3 / 3 / 0 | 10 | 10 |  |
| Ultimatum | Direct hit | 1000 | 1000 | 6 / 6 / 6 / 6 | **50** | 20 |  |
|  | Blast | 2000 | 2000 | 6 | **70** | 60 | 2 / 12 / 25 |
| Verdict | Direct hit | 140 | 32 | 3 / 3 / 3 / 0 | 15 | 10 |  |
| Veto | Direct hit | 105 | 35 | 3 / 3 / 3 / 0 | **35** | 15 |  |
| Warrant | Direct hit | 80 | 20 | 3 / 3 / 3 / 0 | 15 | 10 |  |

## Support weapons and packs

| Item | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Airburst Rocket Launcher | Rocket, direct hit | 350 | 350 | 3 / 3 / 3 / 0 | **50** | 40 |  |
|  | Burst | 150 | 150 | 3 / 3 / 3 / 0 | **25** | 40 | 3 / 5 / 7 |
|  | Bomblet, direct hit | 150 | 150 | 3 / 3 / 3 / 0 | **25** | 40 |  |
|  | Bomblet blast | 500 | 500 | 3 | **25** | 40 | 4 / 6 / 8 |
| Anti-Materiel Rifle | Direct hit | 450 | 225 | 4 / 4 / 4 / 0 | **25** | 25 |  |
| Apex | Direct hit | 1550 | 930 | 5 / 5 / 5 / 0 | **40** | 25 |  |
| Arc Thrower | Arc | 250 | 100 | 7 / 7 / 7 / 0 | **35** | 10 |  |
|  | Overcharge accident | 300 | 300 | 3 | 5 | 40 | 0.4 / 2 / 3 |
| Autocannon | Armour round | 325 | 260 | 4 / 4 / 4 / 0 | **30** | 20 |  |
|  | Armour round, blast | 150 | 150 | 3 | **40** | 40 | 2 / 4 / 5.5 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
|  | Flak, direct hit | 150 | 150 | 2 / 2 / 2 / 0 | **30** | 30 |  |
|  | Flak, blast | 190 | 190 | 3 | **25** | 40 | 2 / 7 / 8 |
| Belt-Fed Grenade Launcher | Direct hit | 0 | 0 | 4 / 4 / 4 / 0 | **30** | 10 |  |
|  | Blast | 150 | 150 | 4 | 20 | 20 | 2 / 4 / 5.5 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Breaching Hammer | Swing | 300 | 150 | 3 | **40** | 10 |  |
| Bullet Storm | Direct hit | 100 | 25 | 2 / 2 / 2 / 0 | 20 | 10 |  |
| C4 Pack | Blast | 2000 | 2000 | 7 / 7 / 7 / 7 | **30** | 40 | 3 / 7 / 8 |
| Commando | Direct hit | 1100 | 1100 | 6 / 6 / 6 / 3 | **40** | 25 |  |
|  | Blast | 150 | 150 | 3 | **40** | 40 | 1 / 2 / 4 |
| Cremator | Spray | 3 | 3 | 4 / 4 / 4 / 4 | 5 | 5 |  |
| De-Escalator | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Stun field | 0 | 0 | 6 | 0 | 0 | 1 / 3 / 4 |
|  | Arc | 100 | 70 | 4 / 4 / 4 / 0 | **35** | 10 |  |
| Defoliation Tool | Swing | 450 | 325 | 3 / 3 / 3 / 0 | 10 | 30 |  |
| Entrenchment Tool | Swing | 165 | 83 | 3 | **25** | 30 |  |
| Epoch | Half charge | 400 | 200 | 4 / 4 / 4 / 4 | **30** | 15 |  |
|  | Half charge, blast | 500 | 500 | 4 / 4 / 4 / 0 | 20 | 7 | 2.3 / 3 / 4 |
|  | Full charge | 400 | 200 | 5 / 5 / 5 / 5 | **30** | 15 |  |
|  | Full charge, blast | 800 | 800 | 5 / 5 / 5 / 0 | **35** | 30 | 3 / 4 / 5 |
| Expendable Anti-Tank | Direct hit | 2000 | 2000 | 6 / 6 / 6 / 3 | **50** | 25 |  |
|  | Blast | 150 | 150 | 3 | **60** | 40 | 1.5 / 3 / 6 |
| Expendable Napalm | Direct hit | 500 | 500 | 3 / 3 / 3 / 0 | **50** | 25 |  |
|  | Blast | 250 | 250 | 6 / 6 / 6 / 3 | **50** | 40 | 1.6 / 8 / 10 |
|  | Small bomb, direct hit | 200 | 200 | none | **50** | 25 |  |
|  | Small bomb, blast | 50 | 50 | 3 / 3 / 3 / 0 | **50** | 25 | 1.6 / 5 / 5 |
| Flamethrower | Spray | 2 | 2 | 4 / 4 / 4 / 4 | 5 | 5 |  |
| Grenade Launcher | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Blast | 400 | 400 | 3 | **25** | 30 | 3.5 / 7.5 / 8 |
| Heavy Machine Gun | Direct hit | 150 | 35 | 4 / 4 / 4 / 0 | **25** | 20 |  |
| Laser Cannon | Beam | 350 | 200 | 4 / 4 / 4 / 4 | 0 | 0 |  |
| Leveller | Direct hit | 1000 | 1000 | 6 / 6 / 6 / 6 | **50** | 20 |  |
|  | Blast | 2500 | 2500 | 6 / 6 / 6 / 6 | **100** | 40 | 10 / 25 / 35 |
| Machine Gun | Direct hit | 90 | 23 | 3 / 3 / 3 / 1 | 20 | 12 |  |
| Maxigun | Direct hit | 80 | 18 | 3 / 3 / 3 / 0 | 20 | 24 |  |
| Meltagun | Beam | 2600 | 2600 | 7 / 7 / 7 / 7 | **40** | 40 |  |
|  | Blast | 800 | 800 | 5 / 5 / 5 / 0 | **35** | 30 | 3 / 4 / 5 |
| Nova | Direct hit | 880 | 880 | 5 / 5 / 5 / 0 | 20 | 20 |  |
| One True Flag | Thrown | 200 | 100 | 3 | **35** | 30 |  |
|  | Swing | 200 | 100 | 3 | **35** | 30 |  |
| Quasar Cannon | Direct hit | 2000 | 2000 | 6 / 6 / 6 / 3 | **50** | 40 |  |
|  | Blast | 150 | 150 | 3 | **50** | 40 | 1.5 / 3 / 6 |
| Railgun | Direct hit | 600 | 225 | 5 / 5 / 5 / 5 | **35** | 15 |  |
|  | Overcharge accident | 300 | 300 | 3 | 5 | 40 | 0.4 / 2 / 3 |
| Recoilless Rifle | Anti-tank round | 3200 | 3200 | 6 / 6 / 6 / 3 | **50** | 25 |  |
|  | Anti-tank round, blast | 150 | 150 | 3 | **50** | 40 | 1.5 / 3 / 6 |
|  | Explosive round | 750 | 750 | 5 / 5 / 5 / 0 | **50** | 25 |  |
|  | Explosive round, blast | 800 | 800 | 4 | **60** | 40 | 3 / 7.5 / 12 |
| Shield Piercer | Direct hit | 1000 | 1000 | 6 / 6 / 6 / 0 | **40** | 25 |  |
|  | Blast | 150 | 150 | 3 | **40** | 40 | 1.5 / 3 / 6 |
| Spear | Direct hit | 4000 | 4000 | 7 / 7 / 7 / 7 | **50** | 25 |  |
|  | Blast | 200 | 200 | 3 | **60** | 70 | 1.5 / 3 / 6 |
| Speargun | Direct hit | 650 | 275 | 5 / 5 / 5 / 5 | **80** | 35 |  |
|  | Blast | 3 | 3 | 6 | 10 | 10 | 2 / 5 / 7 |
| Stalwart | Direct hit | 90 | 22 | 2 / 2 / 2 / 0 | 15 | 10 |  |
| Sterilizer | Spray | 1 | 1 | 5 / 5 / 5 / 0 | 10 | 5 |  |
| Stone Burner | Blast | 10000 | 10000 | 10 | **100** | 50 | 40 / 40 / 75 |
| W.A.S.P. Launcher | Missile, direct hit | 200 | 200 | 6 / 6 / 6 / 6 | **35** | 25 |  |
|  | Artillery mode, direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Missile, blast | 600 | 600 | 3 | **25** | 50 | 2.5 / 5 / 7 |
|  | Artillery mode, blast | 600 | 600 | 3 | **25** | 50 | 3 / 5 / 7 |
| Warp Pack | Blast | 1000 | 1000 | 4 / 4 / 4 / 0 | **25** | 20 | 1.4 / 1.5 / 2 |

## Throwables

| Item | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Anti-Tank Seeker | Blast | 1800 | 1800 | 5 / 5 / 5 / 4 | **40** | 45 | 4 / 12 / 15 |
| Arc | Blast | 0 | 0 | 6 | 0 | 0 | 1 / 10 / 15 |
|  | Arc | 100 | 70 | 4 / 4 / 4 / 0 | **35** | 10 |  |
| Caltrops | Blast | 50 | 10 | 3 | **30** | 0 | 1 / 10 / 15 |
| Dynamite | Blast | 1000 | 1000 | 4 | **40** | 40 | 6 / 12 / 16 |
| Frag | Blast | 500 | 500 | 3 | **25** | 40 | 4 / 10 / 14 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Gas | Blast | 3 | 3 | 6 | 10 | 10 | 2 / 7 / 7 |
| Giga Grenade | Blast | 2000 | 2000 | 5 / 5 / 5 / 4 | **40** | 40 | 2 / 12 / 16 |
| High Explosive | Blast | 800 | 800 | 4 | **30** | 40 | 2.5 / 7 / 9 |
| Immolation | Blast | 20 | 20 | none | **40** | 0 | 4 / 10 / 10 |
| Impact | Blast | 400 | 400 | 4 | **30** | 40 | 2.5 / 7 / 8 |
| Incendiary | Blast | 300 | 300 | 3 | 20 | 15 | 1 / 7 / 9 |
| Incendiary Impact | Blast | 150 | 150 | 3 | 20 | 15 | 1 / 7 / 9 |
| Lure Mine | Blast | 1000 | 1000 | 5 | **30** | 40 | 2 / 8 / 12 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Melta Mine | Blast | 2000 | 2000 | 7 / 7 / 7 / 0 | **40** | 40 | 2.5 / 6 / 15 |
| Pineapple | Blast | 300 | 300 | 3 | **25** | 40 | 4 / 10 / 14 |
|  | Bomblet, direct hit | 300 | 300 | 3 | **25** | 40 |  |
|  | Bomblet, blast | 100 | 100 | 3 | **25** | 40 | 2.5 / 5 / 14 |
| Pyrotech | Spray | 0 | 0 | 7 / 7 / 7 / 0 | 5 | 5 |  |
|  | Blast | 50 | 50 | 3 | **50** | 40 | 2.5 / 5 / 7 |
| Seeker | Blast | 500 | 500 | 4 | **30** | 40 | 3.5 / 7 / 8 |
| Shield | Blast | 75 | 75 | 3 | **30** | 40 | 0.4 / 4 / 8 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Stun | Blast | 0 | 0 | 6 | **50** | 0 | 1 / 10 / 15 |
| Thermite | Blast | 2000 | 2000 | 7 | 20 | 40 | 1.5 / 2.5 / 4 |
| Throwing Knife | Thrown | 300 | 150 | 3 / 3 / 3 / 3 | **35** | 5 |  |
| Urchin | Blast | 0 | 0 | 6 | **50** | 0 | 2 / 4 / 1 |

## Stratagems

Things that fall also hurt on contact. That is the "direct hit" of a bomb or shell. Every Eagle also fires its gun, which is listed once, under the strafing run.

| Stratagem | Hit | Damage | Durable | AP | Push | Throw | Rings (m) |
|---|---|---|---|---|---|---|---|
| Orbital 120mm HE Barrage | Direct hit | 3500 | 3500 | 7 / 7 / 6 / 6 | 20 | 20 |  |
|  | Blast | 1200 | 1200 | 5 | **70** | 40 | 3.3 / 10 / 11 |
| Orbital 380mm HE Barrage | Direct hit | 4000 | 4000 | 8 / 7 / 6 / 6 | **50** | 20 |  |
|  | Blast | 1500 | 1500 | 6 | **70** | 60 | 4 / 12 / 18 |
| Orbital Airburst Strike | Direct hit | 300 | 300 | 7 / 7 / 6 / 6 | **60** | 15 |  |
|  | Blast | 350 | 350 | 3 | **50** | 40 | 0.2 / 0.5 / 4 |
|  | Large shrapnel | 300 | 150 | 3 / 3 / 3 / 0 | 10 | 20 |  |
| Orbital EMS Strike | Direct hit | 300 | 300 | 7 / 7 / 6 / 6 | **60** | 15 |  |
|  | Blast | 0 | 0 | 6 | **50** | 0 | 1 / 13 / 20 |
| Orbital Gas Strike | Direct hit | 300 | 300 | 7 / 7 / 6 / 6 | **60** | 15 |  |
|  | Blast | 0 | 0 | 6 | 10 | 40 | 1 / 15 / 20 |
| Orbital Gatling Barrage | Direct hit | 350 | 200 | 5 / 5 / 4 / 0 | **35** | 3 |  |
|  | Blast | 350 | 350 | 3 | **35** | 5 | 1.5 / 4.5 / 6.5 |
| Orbital Laser | Beam | 60 | 60 | 6 / 6 / 6 / 0 | **30** | 30 |  |
| Orbital Napalm Barrage | Direct hit | 500 | 500 | 5 / 5 / 5 / 0 | 20 | 15 |  |
|  | Blast | 350 | 350 | 3 | **50** | 40 | 3.3 / 10 / 11 |
| Orbital Precision Strike | Direct hit | 4000 | 4000 | 8 / 7 / 6 / 6 | **50** | 20 |  |
|  | Blast | 1500 | 1500 | 6 | **70** | 60 | 4 / 12 / 18 |
| Orbital Railcannon Strike | Direct hit | 10000 | 10000 | 7 / 7 / 7 / 7 | **60** | 35 |  |
|  | Blast | 1000 | 1000 | 6 | **30** | 50 | 2.5 / 2.5 / 10 |
| Orbital Smoke Strike | Direct hit | 300 | 300 | 7 / 7 / 6 / 6 | **60** | 15 |  |
| Orbital Walking Barrage | Direct hit | 4000 | 4000 | 8 / 7 / 6 / 6 | **50** | 20 |  |
|  | Blast | 1500 | 1500 | 6 | **70** | 60 | 4 / 12 / 18 |
| Eagle 110mm Rocket Pods | Direct hit | 600 | 600 | 7 / 7 / 7 / 7 | **40** | 15 |  |
|  | Blast | 300 | 300 | 4 | **30** | 10 | 1.6 / 5 / 8 |
| Eagle 500kg Bomb | Direct hit | 2000 | 2000 | 7 / 7 / 7 / 7 | 20 | 15 |  |
|  | Impact, blast | 100 | 100 | 3 | 10 | 40 | 1 / 3 / 6 |
|  | Blast | 1500 | 1500 | 6 | **100** | 40 | 10 / 25 / 35 |
| Eagle Airstrike | Direct hit | 1500 | 1500 | 7 / 7 / 7 / 7 | 20 | 15 |  |
|  | Blast | 800 | 800 | 5 | **50** | 40 | 5 / 10 / 14 |
| Eagle Cluster Bomb | Direct hit | 1500 | 1500 | 7 / 7 / 7 / 7 | 20 | 15 |  |
|  | Bomblet, blast | 350 | 350 | 3 | **50** | 40 | 1 / 2 / 10 |
|  | Smaller bomblet, direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Smaller bomblet, blast | 350 | 350 | 3 | **50** | 40 | 3 / 6 / 8 |
| Eagle Gas Airstrike | Direct hit | 1500 | 1500 | 7 / 7 / 7 / 7 | 20 | 15 |  |
|  | Blast | 0 | 0 | 6 | 10 | 40 | 1 / 12 / 15 |
| Eagle Napalm Airstrike | Direct hit | 1500 | 1500 | 7 / 7 / 7 / 7 | 20 | 15 |  |
|  | Blast | 250 | 250 | 3 | **50** | 40 | 2 / 10 / 15 |
| Eagle Smoke Strike | Direct hit | 1500 | 1500 | 7 / 7 / 7 / 7 | 20 | 15 |  |
| Eagle Strafing Run | Direct hit | 350 | 200 | 5 / 5 / 4 / 0 | **35** | 3 |  |
|  | Blast | 350 | 350 | 3 | **35** | 5 | 2.5 / 5 / 6.5 |
| Anti-Personnel Minefield | Blast | 700 | 700 | 3 | **30** | 30 | 1.2 / 5 / 7 |
| Anti-Tank Emplacement | Direct hit | 1300 | 1300 | 6 / 6 / 6 / 3 | **50** | 25 |  |
|  | Blast | 150 | 150 | 3 | **60** | 40 | 3 / 6 / 7 |
| Anti-tank Mines | Blast | 2000 | 2000 | 5 | **30** | 40 | 3 / 7 / 14 |
| Autocannon Sentry | Direct hit | 450 | 450 | 5 / 5 / 5 / 0 | **40** | 10 |  |
|  | Blast | 150 | 150 | 3 | **30** | 30 | 2 / 6 / 8 |
| EMS Mortar Sentry | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Impact, blast | 150 | 150 | 3 | **30** | 20 | 1 / 2 / 3 |
|  | Blast | 0 | 0 | 6 | **50** | 0 | 1 / 10 / 12 |
| Flame Sentry | Spray | 8 | 8 | 4 / 4 / 4 / 4 | 5 | 5 |  |
| Gas Mines | Blast | 3 | 3 | 6 | 10 | 10 | 2 / 6 / 6 |
| Gas Mortar Sentry | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Blast | 0 | 0 | 6 | 10 | 20 | 2 / 7 / 7 |
| Gatling Sentry | Direct hit | 90 | 23 | 3 / 3 / 3 / 1 | 20 | 12 |  |
| HMG Emplacement | Direct hit | 200 | 40 | 4 / 4 / 4 / 0 | **25** | 15 |  |
| Incendiary Mines | Blast | 300 | 300 | 3 | **30** | 30 | 1.2 / 4 / 7 |
| Laser Sentry | Beam | 350 | 200 | 4 / 4 / 4 / 4 | 0 | 0 |  |
| Machine Gun Sentry | Direct hit | 90 | 23 | 3 / 3 / 3 / 1 | 20 | 12 |  |
| Mortar Sentry | Direct hit | 20 | 2 | none | **30** | 10 |  |
|  | Blast | 400 | 400 | 3 | **35** | 40 | 3 / 9 / 13 |
|  | Shrapnel | 110 | 35 | 3 / 3 / 2 / 0 | 10 | 20 |  |
| Rocket Sentry | Direct hit | 525 | 525 | 5 / 5 / 5 / 0 | **35** | 10 |  |
|  | Blast | 150 | 150 | 3 | **30** | 10 | 1 / 4 / 6 |
| Tesla Tower | Arc | 600 | 600 | 4 / 4 / 4 / 0 | **35** | 10 |  |

## What stands out

- **Most rifles cannot throw a diver.** They sit at 10 to 20. Shotguns, explosives, arcs and stun weapons can.
- **Nearly every blast can.** Friendly fire that takes little health still puts a team mate on the ground.
- **Stun effects** have a high push and a throw of 0. They stagger, and nobody flies.
- **The biggest push** belongs to the 500 kg bomb, the Leveller and the Stone Burner, with 100 each.

## What is missing

- Vehicles, exosuits and the guard dogs.
- Fire, gas and other effects that hurt over time.
- Charged or special attacks that the list does not link to the item, such as the blast of the Breaching Hammer.
- Rate of fire, reload and spread.

<!-- page-foot:start -->
## Sources

1. Numbers: the item history in the [public Filediver fork](https://github.com/IveConqueredAllTheChippy/filediver), which lists stats for every saved build. Build 2026-12-10 is used here
2. Cross-check: the push, damage and armour values match the generated damage list in [upstream Filediver](https://github.com/xypwn/filediver)
3. What the numbers do: see [Explosions, cover and armour](explosions-and-armour.md)

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · **Weapon and stratagem numbers** · [Enemy attack numbers](../concepts/enemy-numbers.md) · [How names are found](../concepts/finding-names.md) · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
