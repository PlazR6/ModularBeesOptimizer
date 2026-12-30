"""
What bees produce and how many are needed, read from data/comb_outputs.csv
(one row per bee/item pair, per single comb).

A supply build of one bee type produces `build.bps` comb blocks per second, so
overclockers and treaters change both the output of a bee and how many bees are needed.
"""

import csv
import math

from backend.build_model import BuildConfig
from backend.constants import (
    BEES_PER_AVIARY, CENTRIFUGE_UPGRADE_SLOTS, COMB_BEE_FOR_MATERIAL, COMB_OUTPUTS_CSV, COMBS_PER_BLOCK,
    STABILITY_CHANCE_BONUS,
)


# region Comb Outputs
def load_comb_outputs(csv_path=COMB_OUTPUTS_CSV):
    """Every row of comb_outputs.csv as a dict, with the chance and amounts as numbers."""
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        return [
            {
                **row,
                "chance": float(row["chance"]),
                "amount_min": int(row["amount_min"]),
                "amount_max": int(row["amount_max"]),
            }
            for row in csv.DictReader(csv_file)
        ]


def find_comb_output(comb_outputs, bee, item):
    """The row of `comb_outputs` (from load_comb_outputs) for one bee/item pair."""
    for row in comb_outputs:
        if row["bee"] == bee and row["material"] == item:
            return row
    raise ValueError(f"{bee} -> {item} not found in the comb outputs")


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
    return sorted({row["bee"] for row in load_comb_outputs()})


def output_per_comb_block(csv_path=COMB_OUTPUTS_CSV, stability_upgrades=0):
    """
    {electrode material: expected items} from centrifuging ONE comb block.
    """
    comb_outputs = load_comb_outputs(csv_path)
    return {
        material: expected_items_per_comb_block(find_comb_output(comb_outputs, bee, item), stability_upgrades)
        for material, (bee, item) in COMB_BEE_FOR_MATERIAL.items()
    }
# endregion Comb Outputs


# region Production
def bee_production(bee, bee_count, overclockers=0, treaters=0, treat="none", stability_upgrades=0):
    """
    Items per second from `bee_count` bees of one type. The bees fill aviaries
    (5 bees each); overclockers and treaters multiply the comb blocks/sec, and
    stability upgrades raise the chance of non-guaranteed outputs.
    """
    rows = [row for row in load_comb_outputs() if row["bee"] == bee]
    if not rows:
        raise ValueError(f"Unknown bee {bee!r}")

    build = BuildConfig(bee_count / BEES_PER_AVIARY, overclockers, treaters, treat)
    outputs = []
    for row in rows:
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
    Bees needed to supply `needed_per_sec` ({material: amount/sec}) when the
    supply is made by builds configured like `build` (a BuildConfig), each
    dedicated to that material's bee. Returns a row dict per material.
    Stability upgrades raise the items per comb block.
    """
    rows = []
    for material, per_block in output_per_comb_block(stability_upgrades=stability_upgrades).items():
        needed = needed_per_sec[material]
        items_per_build = build.bps * per_block
        builds = needed / items_per_build
        bees = builds * build.aviaries * BEES_PER_AVIARY
        rows.append({
            "material": material,
            "needed_per_second": needed,
            "items_per_comb_block": per_block,
            "build_items_per_second": items_per_build,
            "builds": builds,
            "bees": bees,
            "bees_rounded": math.ceil(bees),
        })
    return rows
# endregion Bee Counts
