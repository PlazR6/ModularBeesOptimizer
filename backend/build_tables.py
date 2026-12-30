"""
The two CSV tables: every build without treaters (material.csv) and every
aviary/overclocker/treater split with bps for each treat (treater_combinations.csv).
A table is a list of row dicts that all have the same columns in the same order.
"""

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

    columns = dict(per_second)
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


def _select_rounded(row, columns):
    """`row` with only `columns`, in that order, rounded to 2 decimals."""
    return {column: round(row[column], 2) for column in columns}


def build_no_treater_table(multiblocks=1):
    """One row per build with NO treaters: every block is an aviary or an overclocker (1..23 overclockers)."""
    return [
        _no_treater_row(TOTAL_BLOCKS - overclockers, overclockers, multiblocks)
        for overclockers in range(1, TOTAL_BLOCKS)
    ]


def _no_treater_row(aviaries, overclockers, multiblocks):
    row = {
        "overclockers": overclockers,
        "aviaries": aviaries,
        "bps": bps_no_treaters(aviaries, overclockers),
        **usage_columns(overclockers, electrode_lifetime_seconds(aviaries), multiblocks),
    }
    row["bps/electrode"] = row["bps"] / row["electrodes/sec"]
    for material in MATERIALS_PER_ELECTRODE:
        row[f"bps/{material}"] = row["bps"] / row[material]

    per_second, per_minute, per_hour = material_columns()
    bps_per_material = [f"bps/{m}" for m in MATERIALS_PER_ELECTRODE]
    return _select_rounded(
        row,
        ["overclockers", "aviaries",
         "bps", "lifetime (s)", "electrodes/sec", "electrodes/min", "electrodes/hour", "bps/electrode"]
        + per_second + per_minute + per_hour + bps_per_material,
    )


def build_treater_table(multiblocks=1):
    """One row per build of aviaries + overclockers + treaters (at least 1 aviary and 1 overclocker), with bps for every treat."""
    return [
        _treater_row(TOTAL_BLOCKS - overclockers - treaters, overclockers, treaters, multiblocks)
        for overclockers in range(1, TOTAL_BLOCKS - 1)
        for treaters in range(0, TOTAL_BLOCKS - overclockers)
    ]


def _treater_row(aviaries, overclockers, treaters, multiblocks):
    row = {
        "overclockers": overclockers,
        "treaters": treaters,
        "aviaries": aviaries,
        **{
            f"bps ({treat_name})": bps_with_treaters(aviaries, overclockers, treaters, boost)
            for treat_name, boost in TREAT_BOOSTS.items()
        },
        **usage_columns(overclockers, electrode_lifetime_seconds(aviaries), multiblocks),
    }
    row["bps/electrode (none)"] = row["bps (none)"] / row["electrodes/sec"]
    row["bps/electrode (soul treat)"] = row["bps (soul treat)"] / row["electrodes/sec"]

    bps_columns = [f"bps ({t})" for t in TREAT_BOOSTS]
    per_second, per_minute, per_hour = material_columns()
    return _select_rounded(
        row,
        ["overclockers", "treaters", "aviaries"]
        + bps_columns
        + ["lifetime (s)", "electrodes/sec", "electrodes/min", "electrodes/hour",
           "bps/electrode (none)", "bps/electrode (soul treat)"]
        + per_second + per_minute + per_hour,
    )
