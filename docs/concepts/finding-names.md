---
title: "How names are found"
description: "The methods that turn bare hashes back into names, how well each worked, and how to tell luck from a find."
type: concept
confidence: confirmed
builds: "2024-02-08 to 2026-12-10"
verified: 2026-12-30
picture: icons/eye.svg
sources:
  - "Own work in December 2026: more than 7,000 file and sound names, every one checked by its hash"
  - "Solving backwards: idea by paytonrog, [stingray-murmurhash64a-cracker](https://github.com/paytonrog/stingray-murmurhash64a-cracker)"
  - "Sound name families: ideas from bnnm's [wwiser-utils](https://github.com/bnnm/wwiser-utils)"
  - "The hash itself: [Names and hashes](../formats/hashes.md)"
---
# How names are found

<!-- page-info:start -->
<div class="infobox confirmed" markdown>

**How names are found**{ .infobox-title }

![](../assets/icons/eye.svg){ .infobox-icon }

| | |
|---|---|
| Type | Concept |
| How sure | [Confirmed](../start/confidence.md){ .sure } |
| Builds | 2024-02-08 to 2026-12-10 |
| Last checked | 2026-12-30 |

</div>
<!-- page-info:end -->

A [hash](../formats/hashes.md) cannot be turned back into a name, but a good guess can be proven. All methods come down to one question: which guesses are worth making? The best ones **describe how people name things** instead of trying random letters.

<!-- contents:start -->
<details class="contents" open markdown>
<summary>Contents</summary>

[TOC]

</details>
<!-- contents:end -->

## Methods, best first

### Fill the family

Take every known name and swap one piece that belongs to a small set:

| Piece | Swap with |
|---|---|
| Number | The numbers around it, with and without a leading zero |
| Letter at the end | a to z |
| Version | `v01`, `v02` and on |
| Axis | `x`, `y`, `z`, or `yaw`, `pitch`, `roll` |
| Moment | `start`, `stop`, `loop` |
| Size | `small`, `medium`, `large` |
| Side | `left`, `right` |

Feed the finds back in and repeat until nothing new turns up. It is cheap and nearly every hit is right.

### Swap one word

Replace a single word of a known name with every other word the game uses. A made-up example: `door_metal_open` may lead to `door_wood_open`. The word list matters more than computing power: take it from known names, [bone names](../formats/bones.md) and [menu files](../formats/xaml.md), not from a dictionary.

### Cross folders with file names

Folders come in families too. If five planets have a file `terrain_blend`, try it for the others. Theme words move together: a folder about `arctic` holds files with `arctic` in their name.

### Follow the links

A file that points to an unnamed file says a lot about it. A material's textures usually start like the material, and a unit's bones and physics share the unit's name.

### Search per skeleton

For [animations](../formats/animation.md), look only among clips with the same bones, and only for words that other clips of that creature use. In a test this found 56% of names we had hidden, but only a few new ones.

### Solve backwards

MurmurHash64A mixes 8 letters at a time, and each step can be undone. So if you know the start and the end of a name, you can **compute** the 8 letters in between instead of guessing them. Exactly one answer comes out. If it is readable, you have a find. If it is noise, the start or the end was wrong.

With fewer than 8 unknown letters the rest must match what you expect, which makes the answer much safer. This also found all 200 numbered sound streams.

### Brute force on the graphics card

Products of word lists, billions at a time. It works, but most of what it found was also found by the first two methods with far less effort.

## Luck or a find?

Multiply your guesses by the number of unnamed files and divide by the number of possible hashes. That is how many false hits to expect.

| Guesses | Among 5,000 targets, 64 bits | 32 bits |
|---|---|---|
| A million | 0 | About 1 |
| A billion | 0 | About 1,200 |
| A trillion | 0.0003 | Useless |
| 10¹⁷ | About 27 | Useless |

- **64 bits:** trust a hit from normal lists. Letters filled in freely run into the last row quickly. Let a human look at those.
- **32 bits:** ask for a second reason. For sounds we asked that the event sits in the same bank as the name it came from, and that every word is known. When we could check such hits at 64 bits later, 1,416 of 1,428 were right.
- **Always run a control.** Repeat the search with random letters of the same length. If the control finds as much as your method, the method finds nothing.
- **Test on names you know.** Hide some, run the method, and count how many come back.

## Sound names have a second lock

One [`hash_lookup` file](../formats/small-tables.md#hash_lookup) pairs the short hash of a sound name with its Wwise id. A guess must fit both, which makes 64 bits. We misread that file for weeks: the second half was laid over the first and spoiled 8,722 of 21,553 pairs. Fixing the reader brought thousands of names in one day. **If good methods stop finding, check the targets.**

## Dead ends

- **The order inside a package.** Files are sorted by hash, so neighbours have nothing in common.
- **About 550 animations of the player.** They sit only in global packages, and nothing near them has a name.
- **Name lists from other games' sound banks.** 273 games gave one hit.
- **Long gaps.** With 5 to 8 free letters nearly everything is luck.

## What is left

About 5,000 files over all saved builds have no name: mostly materials, animations and textures. Of the sound pairs, about 3,300 are open.

Found one? Check it with the [hash calculator](../start/hash-calculator.md), then offer it to [Filediver](https://github.com/xypwn/filediver), whose lists most tools share.

<!-- page-foot:start -->
## Sources

1. Own work in December 2026: more than 7,000 file and sound names, every one checked by its hash
2. Solving backwards: idea by paytonrog, [stingray-murmurhash64a-cracker](https://github.com/paytonrog/stingray-murmurhash64a-cracker)
3. Sound name families: ideas from bnnm's [wwiser-utils](https://github.com/bnnm/wwiser-utils)
4. The hash itself: [Names and hashes](../formats/hashes.md)

<div class="navbox" markdown>

**[How things fit together](../concepts/index.md)**{ .navbox-title }

| | |
|---|---|
|  | [Patch files](../concepts/patch-files.md) · [Layers and biome tags](../concepts/level-layers.md) · [Intact, wrecked and helper meshes](../concepts/mesh-roles.md) · [The Super Destroyer](../concepts/super-destroyer.md) · [Loading a level in Blender](../concepts/level-in-blender.md) · [Editing a level safely](../concepts/editing-levels.md) · [How clips are played](../concepts/playback.md) · [Mission maps](../concepts/mission-maps.md) · [Cities, factories and colony towns](../concepts/cities-and-colonies.md) · [Helmets and other worn parts](../concepts/worn-parts.md) · [Lua in the engine](../concepts/lua.md) · [Gravity, knockback and ragdolls](../concepts/gravity-and-ragdolls.md) · [Explosions, cover and armour](../concepts/explosions-and-armour.md) · [Weapon and stratagem numbers](../concepts/weapon-numbers.md) · [Enemy attack numbers](../concepts/enemy-numbers.md) · **How names are found** · [Traps for tool writers](../concepts/traps.md) |

</div>
<!-- page-foot:end -->
