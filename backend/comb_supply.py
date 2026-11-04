"""
What bees produce and how many are needed, read from data/comb_outputs.csv
(one row per bee/item pair, per single comb).

A supply build of one bee type produces `build.bps` comb blocks per second, so
overclockers and treaters change both the output of a bee and how many bees are needed.
"""

import numpy as np
import pandas as pd

from backend.build_model import BuildConfig
from backend.constants import (
    BEES_PER_AVIARY, CENTRIFUGE_UPGRADE_SLOTS, COMB_BEE_FOR_MATERIAL, COMB_OUTPUTS_CSV, COMBS_PER_BLOCK,
    STABILITY_CHANCE_BONUS,
)


# region Comb Outputs
def load_comb_outputs(csv_path=COMB_OUTPUTS_CSV):
    return pd.read_csv(csv_path)


def effective_chance(chance, stability_upgrades=0):
    """
    A comb output's chance with stability upgrades applied. Guaranteed outputs
    (chance 1) are unchanged; the rest gain 15 percentage points per upgrade, capped at 100%.
    """
    if not 0 <= stability_upgrades <= CENTRIFUGE_UPGRADE_SLOTS:
        raise ValueError(f"'stability_upgrades' must be between 0 and {CENTRIFUGE_UPGRADE_SLOTS}")
    if chance >= 1:
        return chance
    return min(1.0, chance + STABILITY_CHANCE_BONUS * stability_upgrades)


def expected_items_per_comb_block(row, stability_upgrades=0):
    """Expected items from centrifuging ONE comb block (chance * average amount * combs per block)."""
    chance = effective_chance(row["chance"], stability_upgrades)
    return chance * (row["amount_min"] + row["amount_max"]) / 2 * COMBS_PER_BLOCK


def list_bees():
    """Every bee in comb_outputs.csv, sorted alphabetically."""
    return sorted(load_comb_outputs()["bee"].unique())


def output_per_comb_block(csv_path=COMB_OUTPUTS_CSV, stability_upgrades=0):
    """
    Expected items of each electrode material from centrifuging ONE comb block,
    as a Series indexed by material.
    """
    table = load_comb_outputs(csv_path)
    result = {}
    for material, (bee, item) in COMB_BEE_FOR_MATERIAL.items():
        row = table[(table["bee"] == bee) & (table["material"] == item)]
        if row.empty:
            raise ValueError(f"{bee} -> {item} not found in {csv_path}")
        result[material] = expected_items_per_comb_block(row.iloc[0], stability_upgrades)
    return pd.Series(result)
# endregion Comb Outputs


# region Production
def bee_production(bee, bee_count, overclockers=0, treaters=0, treat="none", stability_upgrades=0):
    """
    Items per second from `bee_count` bees of one type. The bees fill aviaries
    (5 bees each); overclockers and treaters multiply the comb blocks/sec, and
    stability upgrades raise the chance of non-guaranteed outputs.
    """
    rows = load_comb_outputs().query("bee == @bee")
    if rows.empty:
        raise ValueError(f"Unknown bee {bee!r}")

    build = BuildConfig(bee_count / BEES_PER_AVIARY, overclockers, treaters, treat)
    outputs = []
    for _, row in rows.iterrows():
        items_per_comb_block = expected_items_per_comb_block(row, stability_upgrades)
        outputs.append({
            "material": row["material"],
            "chance": effective_chance(row["chance"], stability_upgrades),
            "amount_min": row["amount_min"],
            "amount_max": row["amount_max"],
            "items_per_comb_block": items_per_comb_block,
            "per_second": items_per_comb_block * build.bps,
        })
    return {
        "bee": bee,
        "bee_count": bee_count,
        "stability_upgrades": stability_upgrades,
        "aviaries": build.aviaries,
        "comb_blocks_per_second": build.bps,
        "outputs": outputs,
    }
# endregion Production


# region Bee Counts
def bees_needed(build, needed_per_sec, stability_upgrades=0):
    """
    Bees needed to supply `needed_per_sec` (a Series of materials/sec indexed by
    material) when the supply is made by builds configured like `build` (a
    BuildConfig), each dedicated to that material's bee. Returns a DataFrame
    indexed by material. Stability upgrades raise the items per comb block.
    """
    per_block = output_per_comb_block(stability_upgrades=stability_upgrades)
    needed = needed_per_sec[per_block.index]
    items_per_build = build.bps * per_block
    builds = needed / items_per_build
    bees = builds * build.aviaries * BEES_PER_AVIARY
    return pd.DataFrame({
        "needed/sec": needed,
        "per_block": per_block,
        "build items/sec": items_per_build,
        "builds": builds,
        "bees": bees,
        "bees (rounded)": np.ceil(bees).astype(int),
    })
# endregion Bee Counts
