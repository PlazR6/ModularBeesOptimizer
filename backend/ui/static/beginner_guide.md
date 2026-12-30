# Beginner's Guide

## What is ModularBees?

ModularBees is an addon mod for the popular resource mod Productive Bees. It adds several utility multiblocks that drastically increase your resource production, while reducing the quantity of hives and centrifuges needed.

This guide covers everything you need to know to get started with ModularBees, so you can easily get insane levels of production for very little effort.

---

## The Basics

Before getting started, you'll need a couple items. First, to make the Modular Beehive core for the ModularBees multiblock, you'll need both unobtainium and an `Upgrade: Productivity Omega` from Productive Bees.

The fastest way to get one of these is to make a singular Advanced Hive filled with bees that have the max stats. I won't go in-depth on this, as this is a ModularBees guide, but here are the best sources of stats for a bee.

There are two main ways: manually getting each stat, or getting a BeeBee (spawns in the Other). Getting each stat requires more passive waiting (specifically for Metaturnal), while getting a BeeBee requires active waiting (waiting for it to spawn).

### Getting Each Stat

|  |  |
| --- | --- |
| Productivity: Very High | Can easily be gotten by capturing a Kamikazbee, which is gotten by wearing a `Bee Nest Helmet` and letting a mob hit you, which then has a 30% chance to spawn a Kamikazbee. The bee *will* die once hitting the hostile mob, so I recommend using a ranged mob so you have time to catch it. |
| Weather: Any | Simply fish in a river until you get a Water Bee, then capture it. |
| Behavior: Metaturnal | You can leave your bees out in the overworld for several nights until they develop `Metaturnal`. You can also give these bees the `Nocturnal` trait gotten from bees like the ZomBee and Skeletal Bee. |

### Getting a BeeBee

> **IMPORTANT:** BeeBees hit for 2.1 billion damage, so they will instakill you no matter what (unless you have a `Bee Nest Helmet`).

<img src="beebee.webp" width="300" height="150" alt="A BeeBee in the Other">  <img src="beebee_stats.png" width="300" height="150" alt="The stats of a caged BeeBee">

BeeBees will only spawn in 4 biomes within the Other:

- `allthemodium:the_other`
- `allthemodium:desert`
- `allthemodium:desert_hills`
- `allthemodium:soul_sand_valley`

Out of all of these, **the Soul Sand Valley is the best biome to look for**. This is because despite being able to kill you, they are registered as a `creature` in the code, so they share spawns with passive mobs. The BeeBee is the only allowed passive mob spawn in the Soul Sand Valley, so it has the highest chance of spawning.

> **Tip:** the blazes and ghasts can be pretty annoying, so since BeeBees are not registered as hostile mobs, you can spam a bunch of Mega Torches.

---

## The Hives

The ModularBees hive is a 3x3x3 multiblock designed to replace ProductiveBees' Advanced Hives. Just like Advanced Hives, it has slots for upgrades, and you need a bee's flower for it to produce items. However, as it is a multiblock, there are several new blocks that can make up a multiblock.

### Hive Blocks

|Block  |Description  |
| --- | --- |
| Modular Beehive | The core of the multiblock. You only need one of these, and you cannot have a multiblock without it. This is where you can put your productivity upgrades, and it also stores the bees' output. |
| Modular Alveary | Houses the bees, allowing for up to 5 bees. For clarification, it is supposed to be spelled `aviary`. |
| Modular Feeder | The exact same as a feeding slab from ProductiveBees; however, for bees that need a fluid instead of an item in a feeding slab, you can just place a bucket of that fluid into the feeder. |
| Beehive Overclocker | Speeds up the production of the hive. Requires both power and an electrode to function. |
| Beehive Treater | Multiplies your productivity by a percentage determined by the treat used. |
| Beehive ME Export Hatch | Autoexports all items generated from your bees straight to your system; it requires a connection to your system, and thus takes up a channel. **This is the preferred method for logistics.** |
| Beehive Export Hatch | A dedicated export hatch for items, so that you don't have to pull items out of the core itself. Largely unused due to the ME Export Hatch. |
| Beehive Stacker | Allows for stacking of items within both the Beehive Export Hatch and Modular Beehive core. Largely unused due to the ME Export Hatch. |
| Modular Dragon Hive | Allows you to collect dragon breath from draconic bees; however, it is not multiplied by treater boosts nor Omega Productivity boosts, so it is drastically worse than other methods such as Hostile Neural Networks. |
| Beehive Structure Block | Simply a filler block to get your multiblock to the 3x3x3 minimum when you can't afford the other blocks mentioned. |

#### Placing the Core

The Modular Beehive **must** be in the center of the first *vertical* layer of your 3x3x3 multiblock, demonstrated below:

![The Modular Beehive in the center of the front of the multiblock](image-3.webp)

#### Adding Bees

There is no limit to the amount of bees a ModularBees hive can have, except for the obvious block limit of 25 (one for core, one for feeder).

> **Tip:** it is easier to place bees in a Modular Alveary by right-clicking the block with a caged bee; the same can be done to take bees out.

#### Overclockers and Electrodes

The speed boost of an overclocker is determined by its electrode. This ranges from Copper Electrodes, which give a 1.2x speed boost, to Netherite Electrodes, which give 2.25x.

Electrodes have durability, and every tick they will lose durability based on this formula, where *x* = number of bees:

> ⌊ (*x* / 15 + 1) · 1.03<sup>*x*</sup> ⌋

In simple terms, this means that **the more bees you have in a hive, the faster your electrodes lose durability**.

This means you will need to have a constant supply of electrodes to replace the ones that are broken, and the number of bees you need to sustain your electrode consumption is found on the calculator page of this site.

### Treats

Treats go in your treaters, and each one gives a different boost to your productivity:

|  |  |
| --- | --- |
| Honey Bottle | 3% |
| Honey Treat | 6% |
| Honey Bucket | 15% |
| Honey Block | 15% |
| Honey Jelly | 40% |
| Royal Treat | 100% |
| Ender Treat | 200% |
| Soul Treat | 350% |

You can see a sharp incline in the productivity boosts, which is because all treats above Honey Jelly require much more tedious automation, being that Royal Treats (and the treats above it) require potions.

For most players, **I recommend using Honey Jelly as your treat**, which can be gotten by centrifuging Honey Blocks.

#### Sustaining Your Treats

To sustain the treats needed for your multiblocks, you will need a ton of honey and/or honeycombs. For this, I *highly* recommend getting Shiny Bees, which produce 4x the output of a normal bee.

You can get a Shiny Bee by either finding it out in the wild, or by spamming bee spawn eggs until you find a shiny bee. It will be *very* obvious that the bee is shiny, as it literally is shinier than a normal bee. It will also be called Shiny Bee by Jade.

### Hive Configurations

Due to how both treaters and overclockers function, there is no single multiblock that is the best for all treats. This is why I made this website, so that users could calculate the optimal ModularBees beehive configuration for their setup.

The optimal configuration when using Honey Jelly is as such:

|  |  |
| --- | --- |
| 9 | Alvearies |
| 8 | Overclockers |
| 7 | Treaters |
| 1 | Core |
| 1 | Feeder |
| 1 | ME Export Hatch |

This produces **601.92 comb blocks per second**, and uses 0.08 electrodes per second.

If you want to use easier/more difficult treats, or want to simply set limits of how many of each block you want to use in your configuration, just use the optimizer and calculator on this site.

### Hive Logistics

As you can see, a 3x3x3 multiblock that requires item inputs of both treats and electrodes makes logistics difficult, unless you use one of the only two solutions: SuperFactoryManager (SFM) or LogisticsNetwork (LN).

**I highly recommend using LogisticsNetwork**, as it requires no extra blockspace for logistics; you can simply place a node on an already existing block, and transfer items to and from it.

I will not go in-depth on how to set up either of these, as that is not the purpose of this guide. LogisticsNetwork is very straightforward, and if you're using SFM, you most likely already know how to use SFM.

Now that we've covered everything related to modular hives, let's get into the other side of the coin: modular centrifuges.

---

## The Centrifuges

The modular centrifuge is the multiblock version of ProductiveBees' centrifuges, and it is what turns all of those combs into actual resources. Just like the modular hive, it has slots for upgrades, and it is made up of several different blocks.

Unlike the hive, it is *not* a full 3x3x3. The bottom layer only has its four corners (think of them as legs), so a centrifuge is **22 blocks in total** rather than 27. You also can't share blocks between two centrifuges, so each one needs its own full set.

### Centrifuge Blocks

|  |  |
| --- | --- |
| Modular Centrifuge | The core of the multiblock. You only need one of these, and you cannot have a multiblock without it. This is where you put your upgrades, and it has 3 input slots and 9 output slots of its own. |
| Centrifuge Heater | Lets the centrifuge process comb *blocks* instead of only single combs, and makes it 3x faster. It requires power, and the centrifuge will not run at all if the heater isn't powered. You can only have one per centrifuge. |
| Centrifuge Overclocker | Speeds up the centrifuge. Requires both power and an electrode to function, just like the hive's overclocker. |
| Centrifuge Gearbox | Increases how many combs are processed at once (a "batch"), at the cost of wax. |
| Centrifuge ME Import Hatch | Pulls combs straight from your system; it requires a connection to your system, and thus takes up a channel. |
| Centrifuge ME Export Hatch | Autoexports everything the centrifuge makes straight to your system, including fluids like honey. It also takes up a channel. |
| Centrifuge Import Hatch | Gives your centrifuge 9 more input slots, and can pull combs from the inventory it is facing. Largely unused due to the ME Import Hatch. |
| Centrifuge Export Hatch | Sends items and fluids to the chest or tank it is facing. Largely unused due to the ME Export Hatch. |
| Centrifuge Structure Wall | Simply a filler block to get your multiblock to 22 blocks when you can't afford the other blocks mentioned. |

> **IMPORTANT:** a heater destroys **all** wax that the centrifuge would have made. This is why you need a separate centrifuge for wax, which is covered further down.

#### Placing the Core

The Modular Centrifuge **must** be in the center of one of the sides of the *middle* layer. To craft it, you'll need a regular Centrifuge, an `Upgrade: Filter`, an Inactive Dragon Egg, Wax Blocks, and netherite.

<!-- TODO: add a screenshot of a finished centrifuge, with the core visible -->

> **Tip:** the block in the very middle of the centrifuge may look impossible to reach, but because the bottom layer is only four legs, you can still get to it from underneath. This means you don't have to waste that spot on a filler block.

#### Overclockers and Electrodes

The boosts are the same as they are in hives:

|  |  |
| --- | --- |
| Copper Electrode | 1.2x |
| Iron Electrode | 1.5x |
| Gold Electrode | 1.8x |
| Netherite Electrode | 2.25x |

Multiple overclockers add together instead of multiplying, so each Netherite Electrode adds 1.25 to your centrifuge's speed. For reference, a heater on its own has a speed of 3.

Electrodes are also much simpler here than in hives. They always lose 1 durability per tick while the centrifuge is running, no matter how many combs you're processing, so **a Netherite Electrode will always last 25 minutes**.

#### Gearboxes and Wax

Each gearbox adds 1.5x your base batch size and uses 40 wax *every* batch. They accept both Wax and Wax Blocks, with a Wax Block being worth 9 wax.

If a gearbox runs out of wax, the centrifuge will keep running, but you won't get that gearbox's boost.

#### ME Hatches

The ME Import Hatch has 9 slots that you can set to whichever combs you want, and each slot holds up to 512 instead of 64.

> **Tip:** you can set the same comb in multiple slots, and you should: a fast centrifuge goes through more than 512 comb blocks before the hatch refills, so a single slot will slow it down.

The ME Export Hatch is the preferred method for logistics, and not just because it's easier. If a batch makes more than what the output slots can hold, **the centrifuge gets stuck** until they are emptied, which *drastically* slows it down.

### Upgrades

The core has 4 upgrade slots, and there are three types of upgrades that matter here:

|  |  |
| --- | --- |
| Productivity Omega | Processes 32 more combs per batch. For clarification, this does *not* give you more items per comb like it does in a hive; it only lets you process more combs at once. |
| Speedier | Makes the centrifuge faster, and gets much better the more you have. One is around 1.4x speed, two is 2.5x, and three is **10x**. |
| Stability | Adds 15% to the chance of any drop that isn't guaranteed. |

You always want at least one Omega, as without any productivity upgrades, your base batch is only a single comb.

### Centrifuge Configurations

Just like hives, there is no single centrifuge that is the best for everything. Which one you need depends on what you're putting into it:

- **Speed:** combs that always give their item
- **Stability:** combs that only have a chance to give their item
- **Wax:** combs you want wax from

If you want to use a different amount of gearboxes and overclockers, or want to see how many centrifuges you need for your bees, just use the centrifuge page of this site.

#### Speed Centrifuge

This is for any comb with a guaranteed drop, and it's the one you should build first.

|  |  |
| --- | --- |
| 8 | Gearboxes |
| 10 | Overclockers |
| 1 | Heater |
| 1 | Core |
| 1 | ME Export Hatch |
| 1 | ME Import Hatch |
| 1 | Omega Upgrade |
| 3 | Speedier Upgrades |

This can process **4,160 comb blocks per second**, and uses 355.6 Wax Blocks per second.

The reason for 10 overclockers is that it's the exact amount you need to finish a batch every 2 ticks. If you go down to 9, it takes 3 ticks, so you lose around a quarter of your output even if you replace it with another gearbox. Anything past 10 does nothing, so the rest of your blocks should be gearboxes.

As you can see, this goes through a *ton* of wax. The optimal Honey Jelly hive only makes 601.92 comb blocks per second, so this can handle almost 7 of them, and you most likely don't need that much when you're starting out.

Gearboxes use the same amount of wax even if the batch isn't full, so you're much better off only using as many as you need:

| Honey Jelly hives | Gearboxes | Overclockers | Comb blocks per second | Wax Blocks per second |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 1 | 10 | 800 | 44.4 |
| 2 | 2 | 10 | 1,280 | 88.9 |
| 3 | 4 | 10 | 2,240 | 177.8 |
| 4 | 5 | 10 | 2,720 | 222.2 |
| 5 | 6 | 10 | 3,200 | 266.7 |
| 6 | 7 | 10 | 3,680 | 311.1 |

You can fill any leftover blocks with Centrifuge Structure Walls.

#### Stability Centrifuge

Most ores aren't guaranteed. For example, gold combs only have a 40% chance to give you gold, and Honey Blocks only have a 10% chance to give you Honey Jelly. This is what Stability upgrades are for.

|  |  |
| --- | --- |
| 8 | Gearboxes |
| 10 | Overclockers |
| 1 | Heater |
| 1 | Core |
| 1 | ME Export Hatch |
| 1 | ME Import Hatch |
| 1 | Omega Upgrade |
| 3 | Stability Upgrades |

This can process **416 comb blocks per second**, and uses 35.6 Wax Blocks per second.

> **Note:** you can get slightly more out of it with 11 gearboxes and 7 overclockers (430.8 per second), but it uses around 30% more wax for around 4% more speed, so I don't think it's worth it.

This is 10x slower than the speed centrifuge, but you get a lot more out of each comb block. Here is how many items you can expect from one comb block, being that a comb block is worth 4 combs:

| Base chance | Example | No Stability | 3 Stability |
| :---: | --- | :---: | :---: |
| 10% | Netherite Scrap | 0.4 | 2.2 |
| 20% | Diamond | 0.8 | 2.6 |
| 30% | Draconic Dust | 1.2 | 3.0 |
| 40% | Gold, Iron, Copper | 1.6 | 3.4 |

In simple terms, a stability centrifuge means you need a lot fewer *bees* for the same amount of items, but you will need more centrifuges to keep up. A single optimal Honey Jelly hive needs 2 of these.

If you already have way more comb blocks than you know what to do with, a speed centrifuge will actually give you more items per second, as it's just that much faster. It just wastes a lot more of your combs.

#### Wax Centrifuge

Since gearboxes need wax, and heaters destroy it, you will need a centrifuge dedicated to making it. For this, you want regular honeycombs, as each one gives 1 wax.

|  |  |
| --- | --- |
| 10 | Gearboxes |
| 9 | Overclockers |
| 1 | Core |
| 1 | ME Export Hatch |
| 1 | ME Import Hatch |
| 4 | Omega Upgrades |

This makes **146.5 Wax Blocks per second** (after its own usage), and processes 1,638.4 honeycombs per second.

This one has no heater, so you have 19 blocks to use instead of 18. It uses Omegas instead of Speedier upgrades because its own gearboxes use wax every batch, so you want fewer, larger batches.

> **IMPORTANT:** without a heater, the centrifuge can only process single honeycombs, *not* honeycomb blocks. If your hives are making comb blocks, you will need to turn them back into honeycombs first, which can be done with autocrafting or a compression card in a bulk cell.

You'll need around 2.5 of these to fully supply one 8 gearbox speed centrifuge, but just one can easily supply up to 3 of the 1 gearbox version.

### Centrifuge Logistics

Thanks to the ME hatches, you don't have to worry about moving combs or items. That leaves three things you need to supply:

|  |  |
| --- | --- |
| Wax | Every gearbox needs its own supply. They only hold 1,000 wax, which lasts 2.5 seconds in a speed centrifuge, so keep them stocked with Wax Blocks rather than Wax. |
| Netherite Electrodes | With 10 overclockers, you will use 24 electrodes per hour for each centrifuge. |
| Power | The heater uses 320 FE/t with one Omega, and each overclocker uses 100 FE/t. For the speed and stability centrifuges above, this is 1,320 FE/t. |

Just like with hives, I highly recommend using LogisticsNetwork for this, as you can place nodes directly on the gearboxes and overclockers.

With both your hives and centrifuges set up, you now have everything you need to get insane levels of production. From here, use the optimizer to improve your hives, and once you're ready for better treats, check out the Soul Treats Guide.

---

## TL;DR

This is exactly what to make to get started with Honey Jelly. Upgrades and electrodes are included in the material costs.

### Honey Jelly Hive

Make **9 Alvearies, 8 Overclockers, 7 Treaters, 1 Core, 1 Feeder, and 1 ME Export Hatch**, and put **4 Omega Upgrades** in the core.

**Material cost:** (only important ones listed)

|  |  |
| --- | --- |
| 13 | Upgrade: Productivity Omega |
| 8 | Netherite Electrodes |
| 2 | Unobtainium Ingots |
| 80 | Vibranium Ingots |
| 9 | Vibranium Nuggets |
| 644 | Allthemodium Nuggets |
| 322 | Honey Blocks |

### Centrifuges

**Speed** (guaranteed drops, enough for 1 hive): make **10 Overclockers, 1 Gearbox, 1 Heater, 1 Core, 1 ME Import Hatch, 1 ME Export Hatch, and 7 Structure Walls**, and put **1 Omega and 3 Speedier Upgrades** in the core.

**Stability** (chance-based drops, make 2 per hive): make **10 Overclockers, 8 Gearboxes, 1 Heater, 1 Core, 1 ME Import Hatch, and 1 ME Export Hatch**, and put **1 Omega and 3 Stability Upgrades** in the core.

**Wax** (needed to run your gearboxes): make **9 Overclockers, 10 Gearboxes, 1 Core, 1 ME Import Hatch, and 1 ME Export Hatch**, and put **4 Omega Upgrades** in the core. Do *not* use a heater.

**Material cost (for one of each):**

| Material | Speed | Stability | Wax |
| --- | :---: | :---: | :---: |
| Upgrade: Productivity Omega | 1 | 1 | 4 |
| Upgrade: Speedier | 3 | - | - |
| Upgrade: Stability | - | 3 | - |
| Netherite Electrodes | 10 | 10 | 9 |
| Netherite Ingots | 10 | 10 | 4 |
| Heated Centrifuge | 1 | 1 | - |
| Centrifuge | 1 | 1 | 1 |
| Inactive Dragon Egg | 1 | 1 | 1 |
| Obsidian Shards | 42 | 42 | 42 |
| Wither Skull Chips | 42 | 42 | 42 |

