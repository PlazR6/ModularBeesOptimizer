"""Fixed numbers, lookup tables and file locations shared across the package."""

from pathlib import Path

# region Paths
UI_STATIC_DIR = Path(__file__).parent / "ui" / "static"
# Markdown guides in UI_STATIC_DIR and the images they use: file pattern -> content type.
GUIDE_FILE_TYPES = {
    "*_guide.md": "text/markdown; charset=utf-8",
    "*.png": "image/png",
    "*.jpg": "image/jpeg",
    "*.jpeg": "image/jpeg",
    "*.gif": "image/gif",
    "*.webp": "image/webp",
}
PAGES_DIR = Path(__file__).parent.parent / "docs"   # GitHub Pages site (generated)
DATA_DIR = Path(__file__).parent.parent / "data"
COMB_OUTPUTS_CSV = DATA_DIR / "comb_outputs.csv"
MATERIAL_CSV = DATA_DIR / "material.csv"
TREATER_COMBINATIONS_CSV = DATA_DIR / "treater_combinations.csv"
# endregion Paths

# region Build
# Blocks in a build: aviaries + overclockers + treaters.
TOTAL_BLOCKS = 24

# Each overclocker adds +125% of the base output.
OVERCLOCKER_BOOST = 1.25

# Base comb blocks per second of one aviary.
# A bee (very high productivity, 4 omega upgrades) makes 45.6 comb blocks per
# cycle. ModularBees hives cycle every 2850 ticks (142.5 s) -> 0.32/s per bee,
# and with 5 bees per aviary that is 1.6/s per aviary.
BPS_PER_AVIARY = 1.6

BEES_PER_AVIARY = 5

# Seconds between hive cycles before overclockers: timeInHive / 2 + 450 = 2850 ticks.
HIVE_CYCLE_SECONDS = 142.5

# Extra output each treater adds, per treat type.
TREAT_BOOSTS = {
    "none": 0.00,
    "honey bottle": 0.03,
    "honey treat": 0.06,
    "honey block": 0.15,
    "honey jelly": 0.40,
    "royal treat": 1.00,
    "ender treat": 2.00,
    "soul treat": 3.50,
}
# endregion Build

# region Electrodes
ELECTRODE_DURABILITY = 30000   # netherite electrode
TICKS_PER_SECOND = 20

# Materials needed to craft ONE electrode.
MATERIALS_PER_ELECTRODE = {
    "gold": 141,
    "netherite_scrap": 68,
    "copper": 40,
    "iron": 20,
    "diamond": 7,
    "netherrack": 1,
    "smithing_template": 1,
}
# endregion Electrodes

# region Comb Sources
# material -> (bee, item name in comb_outputs.csv). Netherrack is deliberately left out.
COMB_BEE_FOR_MATERIAL = {
    "copper": ("productivebees:copper", "minecraft:raw_copper"),
    "netherite_scrap": ("productivebees:netherite", "minecraft:netherite_scrap"),
    "gold": ("productivebees:gold", "minecraft:raw_gold"),
    "diamond": ("productivebees:diamond", "#c:gems/diamond"),
    "iron": ("productivebees:iron", "minecraft:raw_iron"),
}

# comb_outputs.csv is per single comb; a comb BLOCK is 4 combs.
COMBS_PER_BLOCK = 4

# Each stability upgrade adds this many percentage points to every non-guaranteed (chance < 1)
# comb output. They stack additively, and a centrifuge has 4 upgrade slots.
STABILITY_CHANCE_BONUS = 0.15
CENTRIFUGE_UPGRADE_SLOTS = 4
# endregion Comb Sources

# region Centrifuge
# Values from ModularBees 3.4 / ProductiveBees 13.14 (see explanation/modular_centrifuge_math.md).
CENTRIFUGE_MULTIBLOCK_SIZE = 22
CENTRIFUGE_FIXED_BLOCKS = 4          # core + ME import hatch + ME export hatch + heater
CENTRIFUGE_BASE_TICKS = 300          # processing time of one batch before any speed bonus
CENTRIFUGE_SPEED_UPGRADE_BONUS = 0.15
CENTRIFUGE_HEATER_SPEED = 3.0
CENTRIFUGE_OVERCLOCKER_SPEED = 1.25  # netherite electrode power 2.25 (ATM10 value) minus 1
CENTRIFUGE_OMEGA_PARALLEL = 32
CENTRIFUGE_CORE_INPUT_SLOTS = 3
ME_HATCH_SLOTS = 9
ME_SLOT_CAPACITY = 512               # 8 stacks of 64
STACK_SIZE = 64
GEARBOX_BOOST = 1.5                  # extra batch multiplier per gearbox
GEARBOX_WAX_PER_BATCH = 40
WAX_PER_WAX_BLOCK = 9
# endregion Centrifuge

# region Treat Recipes
# Crafting recipes (all shapeless) from ModularBees-1.21.1-3.4-neoforge.jar, keyed by result item id.
# Potions are minecraft:potion with a potion_contents component; the potion type is kept in the id.
TREAT_RECIPES = {
    # data/modularbees/recipe/royal_treat.json
    "modularbees:royal_treat": {
        "output_count": 1,
        "ingredients": {
            "productivebees:honey_treat": 1,
            "modularbees:honey_jelly": 3,
            "minecraft:potion (healing)": 1,
        },
    },
    # data/modularbees/recipe/ender_treat.json
    "modularbees:ender_treat": {
        "output_count": 1,
        "ingredients": {
            "modularbees:royal_treat": 2,
            "modularbees:honey_jelly": 1,
            "minecraft:dragon_breath": 1,
            "productivebees:draconic_chunk": 2,
            "minecraft:potion (swiftness)": 1,
        },
    },
    # data/modularbees/recipe/soul_treat.json
    "modularbees:soul_treat": {
        "output_count": 1,
        "ingredients": {
            "modularbees:ender_treat": 2,
            "modularbees:royal_treat": 1,
            "minecraft:sculk": 2,
            "minecraft:sculk_catalyst": 1,
            "minecraft:potion (regeneration)": 1,
        },
    },
}

# UI treat name -> crafted item id, for the treats with a recipe in TREAT_RECIPES.
TREAT_ITEM_IDS = {
    "royal treat": "modularbees:royal_treat",
    "ender treat": "modularbees:ender_treat",
    "soul treat": "modularbees:soul_treat",
}
# endregion Treat Recipes

# region Bee Resources
# What bees make for the treat ingredients, from ModularBees 3.4 / ProductiveBees 13.14. Fluids are in mB.
HONEYCOMB = "minecraft:honeycomb"
LIQUID_HONEY = "productivebees:honey (mB)"
DRACONIC_DUST = "productivebees:draconic_dust"

# Default path from ONE treat ingredient to the bee resources it is made of. Ingredients not listed here
# are bee resources themselves, or have no bee source.
TREAT_INGREDIENT_SOURCES = {
    # recipe/bottler/honey_treat.json: 1 honeycomb + 250 mB honey -> 1. The crafting recipes (honey_treat.json,
    # honey_treat_from_block.json) cost the same honeycomb + 250 mB, only as a honey bottle or 1/4 honey block.
    "productivebees:honey_treat": {HONEYCOMB: 1, LIQUID_HONEY: 250},
    # recipe/draconic_chunk.json: 9 draconic dust -> 1
    "productivebees:draconic_chunk": {DRACONIC_DUST: 9},
}

# Resources made from a bee's combs. "comb_chance": chance the bee makes its comb each cycle
# (recipe/bee_produce/*.json). "centrifuge_output": the (bee, material) row of comb_outputs.csv the comb is
# centrifuged into, or None when the comb itself is the resource.
COMB_RESOURCE_SOURCES = {
    # bee_produce/bee.json: a normal bee makes 1 honeycomb (a honeycomb block in a modular hive).
    HONEYCOMB: {"bee": "minecraft:bee", "comb_chance": 1.0, "centrifuge_output": None},
    # centrifuge/honeycomb.json: honeycomb -> wax + 100 mB honey. Far more honey per bee than the hive's own
    # honey tank (MBConfig hive.honey_base = 300 mB per cycle), so liquid honey comes from centrifuged honeycomb.
    LIQUID_HONEY: {
        "bee": "minecraft:bee", "comb_chance": 1.0,
        "centrifuge_output": ("minecraft:honeycomb", "fluid:productivebees:honey"),
    },
    # bee_produce/draconic_bee.json (comb in 40% of cycles) and centrifuge/honeycomb_draconic.json (30% dust).
    DRACONIC_DUST: {
        "bee": "productivebees:draconic", "comb_chance": 0.4,
        "centrifuge_output": ("productivebees:draconic", "productivebees:draconic_dust"),
    },
}

# Honey jelly can be made two ways, picked per build ("honey_jelly_route"). Both are comb resources.
# "second_stage" is a further centrifuge step on the first stage's output: it takes "input_per_item" of it per
# honey jelly roll, which succeeds with "chance" (the only chance Stability upgrades can raise here).
HONEY_JELLY = "modularbees:honey_jelly"
DEFAULT_HONEY_JELLY_ROUTE = "imperial"
HONEY_JELLY_ROUTES = {
    # pb centrifuge/modularbees/honeycomb_imperial.json: 10% honey jelly per imperial comb. Imperial bees can only
    # be obtained late in the pack.
    "imperial": {
        "bee": "productivebees:imperial", "comb_chance": 1.0,
        "centrifuge_output": ("productivebees:imperial", HONEY_JELLY),
        "second_stage": None,
    },
    # mb centrifuge/honey_jelly.json: a honey block -> 10% honey jelly (+ 20 mB water). A honey block is 4 honey
    # bottles (vanilla recipe/honey_block.json) = 4 * 250 mB (bottler/honey_bottle.json) = 1000 mB of honey, which
    # normal bees make from centrifuged honeycomb (400 mB per honeycomb block).
    "honey block": {
        "bee": "minecraft:bee", "comb_chance": 1.0,
        "centrifuge_output": ("minecraft:honeycomb", "fluid:productivebees:honey"),
        "second_stage": {"input_per_item": 1000, "chance": 0.1, "amount": 1},
    },
}

# Resources a wannabee makes from a mob trapped in amber (a bee in the hive's feeder bound to an Amber item that
# holds the mob). mb BeeTable$BeeCache$MobOutput#get: per bee per cycle the mob's loot table is rolled once and ONE
# stack is picked uniformly from the result; that stack gets the gene and upgrade boosts like a comb does, so a
# 1-item stack is worth exactly what one comb block is in bps (no x4: it is never centrifuged).
# "pick_chance": chance the pick is this item; "items_per_pick": its stack size. The Warden's loot table
# (vanilla data/minecraft/loot_table/entities/warden.json) is a single entry, 1 sculk catalyst.
MOB_DROP_RESOURCE_SOURCES = {
    "minecraft:sculk_catalyst": {
        "bee": "productivebees:wanna", "mob": "minecraft:warden", "pick_chance": 1.0, "items_per_pick": 1,
    },
}

# Why an ingredient is deliberately left without a bee source.
NO_BEE_SOURCE_NOTES = {
    # mb TileBeehiveDragon#addDragonBreath: per cycle a dragon hive part adds nextInt(draconic bees / 2,
    # draconic bees + 1) * 400 mB (MBConfig hive.dragon_breath_base). Only the draconic bee count and the
    # cycle speed matter, so productivity upgrades, the gene boost and treats do not multiply it.
    "minecraft:dragon_breath": (
        "Do not make dragon's breath with draconic bees: a dragon hive part's output is not multiplied by "
        "productivity upgrades, the gene boost or treats (only overclockers speed it up), so it takes hundreds "
        "of bees. Supply bottles of dragon's breath another way."
    ),
}# endregion Bee Resources
