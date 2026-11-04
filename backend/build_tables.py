"""
The two CSV tables: every build without treaters (material.csv) and every
aviary/overclocker/treater split with bps for each treat (treater_combinations.csv).
"""

import pandas as pd

from backend.build_model import (
    bps_no_treaters, bps_with_treaters, electrode_lifetime_seconds, material_cost_per_second,
)
from backend.constants import MATERIALS_PER_ELECTRODE, TOTAL_BLOCKS, TREAT_BOOSTS



def usage_columns(overclockers, lifetime, multiblocks=1):
    """
    One CSV row's worth of usage numbers: materials and electrodes needed
    per second, per minute and per hour, plus the electrode lifetime.
    """
    per_second = material_cost_per_second(overclockers, lifetime, multiblocks)
    electrodes_per_second = overclockers / lifetime * multiblocks

    columns = per_second.to_dict()
    columns.update({f"{mat}/min": v * 60 for mat, v in per_second.items()})
    columns.update({f"{mat}/hour": v * 3600 for mat, v in per_second.items()})
    columns["electrodes/sec"] = electrodes_per_second
    columns["electrodes/min"] = electrodes_per_second * 60
    columns["electrodes/hour"] = electrodes_per_second * 3600
    columns["lifetime (s)"] = lifetime
    return columns

def material_columns():
    """Material column names grouped by time unit (per second, minute, hour), in display order."""
    names = list(MATERIALS_PER_ELECTRODE)
    return (
        names,
        [f"{m}/min" for m in names],
        [f"{m}/hour" for m in names],
    )


def build_no_treater_table(multiblocks=1):
    """One row per build with NO treaters: every block is an aviary or an overclocker (1..23 overclockers)."""
    rows = []
    index_tuples = []

    for overclockers in range(1, TOTAL_BLOCKS):
        aviaries = TOTAL_BLOCKS - overclockers
        lifetime = electrode_lifetime_seconds(aviaries)

        row = usage_columns(overclockers, lifetime, multiblocks)
        row["bps"] = bps_no_treaters(aviaries, overclockers)

        rows.append(row)
        index_tuples.append((overclockers, aviaries))

    index = pd.MultiIndex.from_tuples(index_tuples, names=["overclockers", "aviaries"])
    return _add_efficiency_columns(pd.DataFrame(rows, index=index))


def _add_efficiency_columns(table):
    table["bps/electrode"] = table["bps"] / table["electrodes/sec"]
    for material in MATERIALS_PER_ELECTRODE:
        table[f"bps/{material}"] = table["bps"] / table[material]
    table = table.round(2)

    per_second, per_minute, per_hour = material_columns()
    bps_per_material = [f"bps/{m}" for m in MATERIALS_PER_ELECTRODE]
    return table[
        ["bps", "lifetime (s)", "electrodes/sec", "electrodes/min", "electrodes/hour", "bps/electrode"]
        + per_second + per_minute + per_hour + bps_per_material
    ]

def build_treater_table(multiblocks=1):
    """One row per build of aviaries + overclockers + treaters (at least 1 aviary and 1 overclocker), with bps for every treat."""
    rows = []
    index_tuples = []

    for overclockers in range(1, TOTAL_BLOCKS - 1):
        for treaters in range(0, TOTAL_BLOCKS - overclockers):
            aviaries = TOTAL_BLOCKS - overclockers - treaters
            rows.append(_treater_row(aviaries, overclockers, treaters, multiblocks))
            index_tuples.append((overclockers, treaters, aviaries))

    index = pd.MultiIndex.from_tuples(index_tuples, names=["overclockers", "treaters", "aviaries"])
    return _order_treater_columns(pd.DataFrame(rows, index=index))


def _treater_row(aviaries, overclockers, treaters, multiblocks):
    lifetime = electrode_lifetime_seconds(aviaries)
    row = {
        f"bps ({treat_name})": bps_with_treaters(aviaries, overclockers, treaters, boost)
        for treat_name, boost in TREAT_BOOSTS.items()
    }
    row.update(usage_columns(overclockers, lifetime, multiblocks))
    row["bps/electrode (none)"] = row["bps (none)"] / row["electrodes/sec"]
    row["bps/electrode (soul treat)"] = row["bps (soul treat)"] / row["electrodes/sec"]
    return row


def _order_treater_columns(table):
    bps_columns = [f"bps ({t})" for t in TREAT_BOOSTS]
    per_second, per_minute, per_hour = material_columns()
    return table[
        bps_columns
        + ["lifetime (s)", "electrodes/sec", "electrodes/min", "electrodes/hour",
           "bps/electrode (none)", "bps/electrode (soul treat)"]
        + per_second + per_minute + per_hour
    ].round(2)

