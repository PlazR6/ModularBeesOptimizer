# Advanced Modular Bees

**Author:** @zovrah<br>
**Edited and reformatted by:** @plaz

Yeah so the community guide section on Modular Bees is very outdated and inconsistent and BucketST’s video is very good but also a bit out of date. Here is my answer to that.

Treat this as an ADVANCED Modular Bee guide. I will try to remember to explain certain mechanics and answer basic questions, but you should watch BucketSt’s video guide for the mod if anything feels unexplained.

---

## The Hives

### Definitions:

|  |  |
| --- | --- |
| Alveary | Holds up to 5 bees |
| Feeder | Has 9 feeding slots, functions as a feeding slab for the multiblock |
| Overclocker | Increases the speed at which bees operate. These need electrodes and power to function |
| Treater | can be supplied with treats that increase Bee production |
| Core | The block that makes the multiblock functional |

You should use SFM, or super factory manager, to manage your hives. It is easily scalable and it is capable of managing item input (for treaters and overclockers) as well as power input (for overclockers) at the same time. Additionally, it can move tons of items at once. **There is no better option.**

<blockquote class="editor-note">

**Editor's note:** 
 It is now preferred to use Logistics Network instead of SFM, due to its simplicity and that it does not take up any additional blockspace. 


</blockquote>


If the coding aspect of the mod scares you, I would remind you that you are a person and quite capable of learning things.

Frankly, most confusion with sfm comes from dealing with item IDs. The scripts themselves are like giving very specific instructions to an invisible 7 year old that moves stuff around in your world. It is less complex than you think.

A recent update added 2 new revolutionary parts to the mod: Beehive and Centrifuge ME Export Hatches. These allow your hives to link to your ME system and automatically instantly output into network storage.

Using it in a hive is (probably) a minor nerf to overall output with the advantage being that it makes logistics for the hive much more lag friendly and simple in comparison to our best option before, being SFM.

The hive itself must have **at least 1 feeder and only 1 core**. You also need 1 alveary if you want it to actually produce anything. Since it's a 3x3x3 structure, that leaves us **25 blocks that we can fill as we choose**.

Where you put them in the multiblock is up to you, but I've noticed people have particular issues figuring out what should go in the center of the structure, since it would be inaccessible without breaking some other part of the hive.

The simplest solutions in my opinion are to put either an alveary or the feeder in the center. I prefer the feeder, since I feel like I'll need to access it less often than the alvearies, but either one is a block you will probably fill once and not need to touch again.

### Treats

Treats go in treaters, and increase how many combs your bees produce a cycle.

There are 5 tiers of treats. I think there are some other things that can be used, but they are either so much worse or as easy to make as one of the 5 listed here that they aren't worth considering.

The boosts are as follows:

|  |  |
| --- | --- |
| Honey Block | 15% |
| Honey Jelly | 40% |
| Royal Treat | 100% |
| Ender Treat | 200% |
| Soul Treat | 350% |

As Bucket explained it, alvearies control how many bees you have producing, treats increase the output, and overclockers speed it all up.

It follows that, when the value of a treat varies, the value of a treater varies as well, making alvearies or overclockers more valuable. Since the boost they provide is different, an optimal hive for a tier can look different from another tier.

### Optimal Hives

**All hives should use 4 omega upgrades**

These values are for hives that use the ME Exporter (as of ModularBees update 3.2). The following chart is if you do not:

<!-- TODO: add image here -->

> **Note** that the rates are expected values, and can change due to a bee only having a chance to produce (such as draconic bees) or the speed of hive extraction (explained in greater detail in the Centrifuge section)

### Treat Production

Higher tier treats are incredibly annoying to produce.

<div class="columns">
<div>

#### Soul Treat Recipe:

![alt text](soul_treat_recipe.png)

</div>
<div>

#### Ender Treat recipe:

![alt text](ender_treat_recipe.png)

</div>
<div>

#### Royal Treat Recipe:

![alt text](royal_treat_recipe.png)

</div>
</div>

As you can see, a lot goes into each one. They all require potions, which can be tedious to automate.

They all require a number of the lower tier to produce the next one, so while 1 Royal might take 1 health potion, a Soul treat will require you to make 5.

Ender treats require draconic chunks, which must be farmed via draconic bees. Draconic bees have only a 40% chance to produce combs every cycle, and each comb only has only a 30% chance of producing draconic dust, which you need 9 of to make a chunk.

Finally, all treats require Honey Jelly, which can be produced 2 ways:

- The Imperial Bee (requires a starry bee spawn egg, which you need 18 ATM stars at minimum to get)
- Processing Honey Blocks in a centrifuge, with a 10% drop rate

An optimal soul hive will need to be supplied **360 treats every cycle** (45 bees x 8 treaters) and will take around 13 seconds to cycle. It would take about **28 treats per second** to keep such a hive going at maximum production. Here is a breakdown of the costs to run 1 optimal hive on soul treats:

<div class="columns">
<div>

#### Without an ME Exporter:

|  | Royal | Ender | Soul |
| --- | :---: | :---: | :---: |
| Jelly | 84 | 196 | 476 |
| Health Potions | 28 | 56 | 140 |
| Speed Potions |  | 28 | 56 |
| Draconic |  | 504 | 1008 |
| Regen Potions |  |  | 28 |

</div>
<div>

#### With an ME Exporter:

|  | Royal | Ender | Soul |
| --- | :---: | :---: | :---: |
| Jelly | 75 | 178 | 431 |
| Health Potions | 25 | 50 | 125 |
| Speed Potions |  | 25 | 50 |
| Draconic |  | 450 | 900 |
| Regen Potions |  |  | 28 |

</div>
</div>

It could be more detailed, since I didn’t include the potion ingredients, or the sculk ingredients, or the dragon’s breath. But you get the idea.

This has resulted in many people settling on blocks for treats, or jelly for the more daring. However, I believe **Royal Treats are sustainable for general uses**, and shouldn’t be too actively discouraged.

Stability Upgrades are the main reason I think this is true. These add 15% to your chances of production when processing combs/blocks that aren’t guaranteed.

In the past, they did not work in Modular Centrifuges. This made honey jelly a severe bottleneck. You would need to process an average of **840 honey blocks a second** to get one hive going. This is a lot of honey.

If you replace 2 upgrades in a Modular Centrifuge with stability, you increase your honey jelly output by a factor of 4. It now takes an average of **210 buckets of honey** to sustain 1 royal hive.

### Royal Treats Production

**There is no need to concern yourself with honey production.** All treat levels of hive produce enough honey to sustain themselves and then some.

> **Tip:** use a quantum crafter to turn honey into honey blocks. They are crazy fast, and you can set an amount of honey to keep for on-demand crafts. If they aren’t fast enough, put another copy of the honey block pattern inside \:D

There are only 2 real options for potion production in my opinion, and 1 if you want to do it at scale: Industrial Foregoing Potion Brewers and Modern Industrialization Electric Breweries.

<table>
  <tr><th colspan="2">Brewers (IF)</th><th colspan="2">Breweries (MI)</th></tr>
  <tr><th>Pros</th><th>Cons</th><th>Pros</th><th>Cons</th></tr>
  <tr><td>Easier progression</td><td>Annoying to set up (weird slots to config)</td><td>80 per second at max overclock</td><td>Requires an MI multiblock to make blaze essence</td></tr>
  <tr><td>Quite fast</td><td>Annoying to scale up (machine settings copier doesn’t work)</td><td>Slot locking makes works more smoothly with sfm</td><td>Requires progressing MI</td></tr>
  <tr><td>Only needs 1 machine per potion</td><td>Unsure of definite speed</td><td>Makes 4 potions per operation instead of 3</td><td>Requires some upgrades to reach max speed</td></tr>
  <tr><td></td><td></td><td></td><td>Needs 2 machines per potion</td></tr>
  <tr><td></td><td></td><td></td><td>Need to craft water bottles.</td></tr>
</table>

To elaborate on some points: using pattern providers for brewers can be very confusing because of how IF machines handle where they can pull from.

In MI a machine can speed up if its repeatedly running a single recipe, so it is best to have 1 machine making awkward potions for each max overclock potion recipe.

I never measured the speed of a surged IF brewer (I have heard it is 60/s with 6 surges) but I know that with 2 of them I was able to sustain 2-4 hives with a lot of surplus, just like the honey jelly.

MA is your best option for healing potion ingredients at the moment. Nature + nether essence can make nether wart, and nature on its own can make melons. Mekanism can be used to turn the melons into melon slices. Water bottles can be crafted easily with MA as well.

I advise using the Infinity Sand Cell for glass (for bottles). It has a high initial cost, but if youre mass producing potions it's the best option. Quarry Bees are probably second best.

It is my opinion that before aquiring the ATM star, **NO OTHER TREAT** is worth the investment on a large scale.

Mainly, it is just a lot of effort. Even if you use MI for potions, you still need to process enough blaze powder to sustain the needed breweries with essence.

On top of that, it is rare you will need the production increase from higher levels enough for them to be worth it imo. I'd spend my time on other stuff towards the star.

> **FUN FACT:** If you don't feel like automating potions at all, then an optimal jelly hive makes enough honey to be entirely self-sustaining. This doesn't matter much though… you'll need a dedicated setup for wax in your centrifuges regardless, so you may as well get those shiny bees :3

---

## The Centrifuges

These are used to process combs. They are composed of:

- **Centrifuge Core**
- **Overclockers**
- **Gearboxes** (increase the amount of items that can be processed at once at the cost of wax)
- **(ME) Import Hatch**
- **(ME) Export Hatch**
- **Heater** (allows processing of comb blocks, increases speed of processing by 3)
- **The same upgrades that a Hive can use**

They need to have 4 “‘legs” in the structure, removing 4 blocks from the structure. You’re going to want a heater, the core, and 1 of each hatch (if using the ME Hatch), leaving you with **18 blocks for overclockers and gearboxes**.

Centrifuges are complicated. Basically, the centrifuge has a limited number of output slots. It is capable of processing more combs than the output slots would suggest.

BUT if the output of a process (or “batch”) would be more than the output slots can hold, **the machine considers itself “stuck”** until the slots can empty. This causes a huge slowdown compared to what speed the centrifuge should theoretically be running at.

This is why the ME Exporter is such a game changer. It exports before the centrifuge checks for a full inventory at all, completely bypassing the “stuck” function entirely and actually allowing us to run a centrifuge at full speed.

This mechanic impacts Hive rates too, and is why the ME Exporter is only a slight nerf to a Modular Hive. The Hive loses time to having to export the thousands of combs you’re producing every cycle, and now it shouldn’t (or at least will lose much less).

The ME Import Hatch is, essentially, an ME Interface for combs only. When added to a modular centrifuge, it allows you to connect the centrifuge directly to your ME system and configure each of it’s 9 slots for combs.

The hatch has an increased stack size, meaning each slot can hold **more than 512 combs** rather than only 64. This allows the centrifuge to run faster than it would with a normal hatch, since batch sizes can be larger now.

The change primarily impacts speed centrifuges, but is a buff to stability and wax as well.

### The Speed Centrifuge Build:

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

This can process 208 comb blocks a tick, or **4160 comb blocks a second**.

This is without soul surges on the core. I specify that there are no surges on the core because in order to keep up with input demand without using SFM (which I don't in my recommended setup) you will need to soul surge the input hatch. It imports 9 stacks every 8 ticks by default. **1 surge is enough.**

Rounding down, such a centrifuge can handle the outputs of:

|  |  |
| --- | --- |
| 12 | Honey Hives |
| 6 | Jelly Hives |
| 3 | Royal Hives |
| 1.7 | Ender Hives |
| 1 | Soul Hive |

### Soul-Surge

What I recommend for surging centrifuges is to use the exact same setup as above with 1 surge applied. This should be capable of processing **576 combs per tick**.

You might notice that that isn’t a 400% increase from 208 but that’s because 576 is 9 stacks, the capacity of the importer.

This is not the fastest a centrifuge can run. However, more importers means a more annoying setup overall.

This surged centrifuge can handle:

|  |  |
| --- | --- |
| 33 | Honey Hives |
| 19 | Jelly Hives |
| 9 | Royal Hives |
| 4.8 | Ender Hives |
| 2.8 | soul hives |

> If you are wondering why these numbers are less than Bucket’s claim that a surged centrifuge can support 5 hives, I think the mod updates since then changed some numbers or Bucket was unaware at the time that his setup was creating a massive overflow cost and running slower than he thought. Also he uses 2 surges.

But for turbo-nerds who are going crazy with bees and need the details on the faster setup (while retaining the same build), you can put 2 surges on the controller of the centrifuge and then surge the importer 4 times. This processes an average of 936 combs per tick, or **18,720 per second**.

|  |  |
| --- | --- |
| 54 | Honey hives |
| 31 | Jelly hives |
| 14 | Royal hives |
| 7.8 | Ender hives |
| 4.5 | Soul hives |

### Stability Upgrades

There are things that only have a percent chance of dropping an item when processed by a centrifuge. Honey Blocks are an example I’ve mentioned, having only a 10% chance to produce jelly.

Ores are like this, with Gold combs having a 40% chance of producing gold and Diamonds having a 20% chance.

Of particular importance for treating, draconic combs only have a 30% chance of dropping dust on top of having only a 40% chance of being produced at all.

Stability upgrades in the centrifuge can help mitigate this a lot.They increase the chance of the drop by 15%, and stack.

So if you put 4 of them in there, you go **from a 10% chance for honey jelly to a 70% chance**.

As a general rule, I find that **2 Omega and 2 stability** works best for anything with a 20% chance or lower of producing an item.

After that, it tends to be better to focus on processing as fast as you can. Keep a separate dedicated centrifuge for these kinds of drops.

The setup with the highest output-to-combs ratio uses **3 stability and 1 omega** upgrades in the centrifuge for anything that isn’t a guaranteed drop.

This can process 416 combs a second normally and 3744 combs a second when surged twice. Such a setup gives a 13:5 ratio for diamonds, meaning each comb has an expected value of 2.6 diamonds compared to a non-stability setup (where each comb is worth 0.8 diamonds).

This exact ratio depends on the type of comb. Starry combs are 2:1 (vs 1:5) and draconic combs are 3:1 (vs 6:5).

Keep in mind that such a centrifuge will be able to support fewer hives.

<div class="columns">
<div>

**Non-surged:**

|  |  |
| --- | --- |
| 1 | Honey hives |
| 0.69 | Jelly hives |
| 0.32 | Royal hives |
| 0.17 | Ender hives |
| 0.1 | Soul hives (10 centrifuges needed per hive!) |

</div>
<div>

**Surged:**

|  |  |
| --- | --- |
| 10.8 | Honey hives |
| 6.2 | Jelly hives |
| 2.9 | Royal hives |
| 1.5 | Ender hives |
| 0.91 | Soul Hives |

</div>
</div>

If these figures make a stability centrifuge seem worse overall, consider this:

|  |  |
| --- | --- |
| 1 draconic honey hive + 1 stability centrifuges | = 415 dust/second |
| 2.5 draconic honey hives +1 non-stability centrifuge | = 415 dust/second |
| 1 diamond honey hive + 1 stability centrifuges | = 899 diamonds/second |
| 3.5 diamond honey hives + 1 non-stability centrifuge | = 899 diamonds/second |

> The difference is proportional across all tiers of hive, and every hive costs 50-40 bees.

### Wax Production

This gets its own section because it was annoying to test. You should have a hive of Shiny Bees making vanilla combs. These combs will also produce wax.

However, maximizing how much wax you produce is a slightly different problem than optimizing how quickly you can process the vanilla combs.

Since every gearbox on a centrifuge will use wax every time the centrifuge completes a process cycle, you have to make sure you aren’t processing so fast that you are losing out on net wax gain.

#### The Optimal Wax Centrifuge is:

|  |  |
| --- | --- |
| 7 | Gearboxes |
| 11 | Overclockers |
| 1 | Core |
| 1 | ME Export Hatch |
| 2 | Import Hatch |
| 3 | Omega Upgrade |
| 1 | Speedier Upgrades |

It doesn’t have a heater because **a heater destroys wax**. Surged twice, this can make up to **1030 wax blocks per second**.

You will want to surge the import hatches as well. I surge one 4 times and the other 3.

I avoided doing the annoying math that would have gone into these, and just tested a bunch in-game. As a result, I don’t have definite numbers on how many combs you need to make to sustain a rate of ~1030 wax blocks/s.

You’ll need to be able to make **at LEAST 1.7k comb blocks a second**, which is easy to hit with shiny bees, but I have no idea how much wax the setup itself is using.

#### Common Question:

> “This centrifuge doesn’t have a heater! My bees are making comb blocks! Do I use a different upgrade in the hives??”

**ANSWER:**

**No.** If you are using ae2, send your comb blocks into a bulk cell with a compression card to automatically turn them into individual combs or set up autocrafting for that.

If you don’t use ae2, then a compacting drawer can achieve the same function.

---

## How To Manage Your Bees

*feat. SFM, AE2, Subnetting*

You’re going to want to use sfm and ae2. You can use other stuff besides sfm, but **ae2 is mandatory to use the ME exporters**, and you’re kinda throwing if you aren’t using those.

The idea behind this setup is that you want to have a system that

- Keeps your hives and centrifuges powered and stocked with treats/wax/combs/electrodes
- Sends the comb products to your system
- Cuts lag where possible

SFM and ae2 are all we need to do this.

SFM was all that was used by most people to interact with hives and centrifuges before the ME exporters, but we can cut down the need for sfm by a LOT thanks to them. In the past we had to tell SFM to move combs and items in and out of the centrifuge every tick, which could be tedious to make code for and would end up pretty laggy if you started scaling.

Ae2 can handle the movement of combs and items all on its own now, leaving sfm to be responsible for stocking up our multiblocks.

### The Hive Subnet

![alt text](hive_subnet.png)

This is a subnet. If you are less familiar with AE2, a subnet is a small network that interacts with your main to handle a process you don’t want touching your main network.

In this case, I don’t want the combs constantly entering and leaving my system, I only want the outputs of the combs.

It keeps everything pretty self-contained, and means I dont have to worry about managing my main system’s channels.

This is pretty simple. The hives are connected to the controller via the cables and feed their outputs into the subnets storage.

The other cables attached to the hive are SFM cables, making sure the hives have electrodes in the overclockers and treats in the treaters.

To make sure that the hives are emptied as soon as possible, you need to **output to a buffer**. I used ae2 for the buffer for two reasons:

- It keeps everything moving as fast as possible (ae2 works fastest with its own components)
- It is compact and saves on channels

You could have the buffer be drawers for example, but you’d need to use 1 extra channel per drawer and you’d need a drawer per hive to keep things moving.

<div class="columns">
<div>

![alt text](image.png)

</div>
<div>

![alt text](image-1.png)

</div>
</div>

The Extended Drive attached to the controller has only these 2 cells.

The Void cell is set to void pollen and honey fluid. Remember, the combs produce far more honey than you will need, so voiding the fluid the hives produce directly is fine.

The 256M Cell is very expensive, but you definitely don’t need it to be that big. You just need to make sure your network can handle the amount of combs you’re producing so that the hives have their inventories emptied as soon as possible.

IDK any exact numbers, but you have room for 19 other slots for cells to make sure you have enough room if you want to use smaller cells.

This is what a centrifuge attached to the subnet looks like.

To the left of the core block is the ME Exporter, sending items back to my main system. On the bottom right is the import hatch facing an Oversized Interface on my subnet.

**We wanna use an interface rather than an export bus because it is faster.** Yes, even faster than the extended export bus. With 2 surges attached, the importer is already taking in items as fast as it can: 9 stacks a tick.

The interface has the interesting quirk of always having whatever it is set to stock as long as it exists in the system. That means that, as soon as the combs enter our system from the hives, they are accessible in the interface.

The export bus pushes a lot of items very fast, but it still takes time. This does not. Interfaces are also less laggy, and can still be configured to hold certain items.

I recommend having multiple centrifuges for different jobs (general processing, honey jelly, wax, and percent based processing) and interfaces being so simple to configure smooths that effort out.

This setup is why I mentioned that my recommended surge setup would not be as fast as possible.

To go any faster, you need more import hatches. Which means another interface. Which means another channel, and more wiring to work into the build. And the only benefit is that it now runs as fast as… 2 of the exact same centrifuge.

If you were already at the point of having so many bees that you need that speed to begin with, it will cost you nothing to just make another one and that will probably be less tedious to work with.

This used to cause crazy lag because of a bug. **It’s fine now.** Thank you Glodblock!

---

## BONUS: Painboxes

The painbox is not a term that I came up with, I first saw it in the ATM discord from @mechamussolini. It refers to a modular hive built with the sole purpose of farming genes using pokey-pokey upgrades (hence, painbox).

This is a recent change to the mod, since they used to only accept productivity upgrades. Pokey upgrades are normally atrociously slow. But thankfully overclockers exist!

Why would you use this? Well, some bees are very annoying to make because they can’t breed. That’s the main use. You can also use it to passively farm good genes for treats to upgrade other bees.

An optimal painbox (produces enough genes to guarantee a bee egg) varies depending on how many bees you already have. Observe the following chart:

| Bee count | Pokeys | Speeds | Average time for Egg (min) |
| --- | :---: | :---: | :---: |
| 1 | 4 | 0 | 91.9 |
| 5 | 4 | 0 | 18.4 |
| 10 | 4 | 0 | 9.6 |
| 15 | 4 | 0 | 6.7 |
| 20 | 4 | 0 | 5.2 |
| 25 | 4 | 0 | 4.4 |
| 30 | 4 | 0 | 3.8 |
| 35 | 4 | 0 | 3.5 |

You may notice that the decrease in time per jump in bees is diminishing. Because of this, you would get more eggs if you took 10 bees and made 2 boxes rather than putting them all into one.

On top of that, these numbers are only accurate if you micromanage how many alvearies are in the hive. An extra alveary means 1 less overclocker, so you run slower if the new alveary isn’t full.

I don’t have a solid recommendation for this.

If you can support the electrode cost, then the fastest method is to **make a bunch of 1 alveary hives**. 2 of those makes an egg every 9.2 minutes compared to a 10 bee hive making one every 9.6.

The difference is larger the more bees you have; 35 bees across 7 hives can make an egg in 2.6 minutes, while if they were all in one it'd take 3.5. But that is a lot of space and electrodes for very little time save.

If you’re really curious, the fastest setup for a painbox uses **65 bees, or 13 alvearies**.

After that, adding 5 more bees doesn’t make up for the loss of an overclocker. Such a painbox would take ~2.74 minutes to produce an egg.

---

## Revision History

<!-- Add new versions at the top of the table, right below the | --- | line. -->

| Version | Date | Changes |
| :---: | :---: | --- |
| 1.0 | 2026-12-27 | Initial version |
