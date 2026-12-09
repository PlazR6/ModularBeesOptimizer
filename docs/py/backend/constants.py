"""Fixed numbers, lookup tables and file locations shared across the package."""

from pathlib import Path

# region Paths
UI_STATIC_DIR = Path(__file__).parent / "ui" / "static"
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
CENTRIFUGE_OVERCLOCKER_SPEED = 1.5   # netherite electrode power 2.5 (pack value) minus 1
CENTRIFUGE_OMEGA_PARALLEL = 32
CENTRIFUGE_CORE_INPUT_SLOTS = 3
ME_HATCH_SLOTS = 9
ME_SLOT_CAPACITY = 512               # 8 stacks of 64
STACK_SIZE = 64
GEARBOX_BOOST = 1.5                  # extra batch multiplier per gearbox
GEARBOX_WAX_PER_BATCH = 40
WAX_PER_WAX_BLOCK = 9
# endregion Centrifuge
