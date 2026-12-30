"""Terminal input and printed reports: one build's material/bee needs, and analyses of data/treater_combinations.csv."""

import csv
import math
from collections import Counter
from itertools import pairwise
from statistics import mean

from backend.build_model import BuildConfig
from backend.comb_supply import bees_needed
from backend.constants import BEES_PER_AVIARY, TREAT_BOOSTS, TREATER_COMBINATIONS_CSV
from backend.text_table import format_table

SEPARATOR = "=" * 70
BLOCK_COUNT_COLUMNS = ("overclockers", "treaters", "aviaries")
LOCATION_COLUMNS = ["overclockers", "treaters", "aviaries", "electrodes/sec"]


# region Build Report
def ask_build():
    """Ask on the terminal for "overclockers, aviaries, treaters, multiblocks[, treat name]"."""
    parts = [p.strip() for p in input("Overclockers, aviaries, treaters, multiblocks, treat boost?\n").split(",")]
    overclockers, aviaries, treaters, multiblocks = (int(p) for p in parts[:4])
    treat = parts[4] if len(parts) > 4 else "none"
    return BuildConfig(aviaries, overclockers, treaters, treat, multiblocks)


def print_material_report(build):
    """Print the whole items needed per second / minute / hour to run the build."""
    per_second = build.materials_per_second
    print(f"For {build.overclockers} overclockers and {build.aviaries * BEES_PER_AVIARY} bees, "
          f"x{build.multiblocks} multiblock(s), you need:")
    for unit, seconds in (("second", 1), ("minute", 60), ("hour", 3600)):
        whole_items = [{"material": name, "items": math.ceil(amount * seconds)} for name, amount in per_second.items()]
        print(f"\nPer {unit}:\n{format_table(whole_items)}")


def print_bee_report(build):
    """Print the bees needed to supply the build's electrode materials."""
    print(f"\nBees needed, with supply builds configured like this one:\n"
          f"{format_table(bees_needed(build, build.materials_per_second))}")
# endregion Build Report


# region Treater Analysis Helpers
def load_treater_combinations(csv_path=TREATER_COMBINATIONS_CSV):
    """Every row of treater_combinations.csv as a dict of numbers (block counts are whole numbers)."""
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        return [
            {column: int(text) if column in BLOCK_COUNT_COLUMNS else float(text) for column, text in row.items()}
            for row in csv.DictReader(csv_file)
        ]


def print_section(title):
    print(f"\n{SEPARATOR}\n {title}\n{SEPARATOR}")


def rows_for_treat(table, treat):
    """Rows where `treat` applies: every build for "none", only builds with treaters otherwise."""
    if treat == "none":
        return table
    return [row for row in table if row["treaters"] > 0]


def top_rows(rows, column, n):
    """The `n` rows with the highest `column`, best first."""
    return sorted(rows, key=lambda row: row[column], reverse=True)[:n]
# endregion Treater Analysis Helpers


# region Treater Analyses
def print_summary(table):
    overclockers = [row["overclockers"] for row in table]
    treaters = [row["treaters"] for row in table]
    print_section("DATASET SUMMARY")
    print(f"  Total configurations : {len(table)}")
    print(f"  Overclocker range    : {min(overclockers)} – {max(overclockers)}")
    print(f"  Treater range        : {min(treaters)} – {max(treaters)}")
    print("\n  BPS ranges:")
    for treat in ["none", "soul treat"]:
        bps = [row[f"bps ({treat})"] for row in table]
        print(f"    {treat:12s}: min={min(bps):.2f}  max={max(bps):.2f}  mean={mean(bps):.2f}")
    print("\n  Electrodes/sec distribution:")
    build_counts = Counter(row["electrodes/sec"] for row in table)
    print(format_table([{"electrodes/sec": rate, "builds": count} for rate, count in sorted(build_counts.items())]))


def print_treat_type_comparison(table):
    print_section("PEAK BPS PER TREAT TYPE AND WHERE IT OCCURS")
    rows = []
    for treat in TREAT_BOOSTS:
        col = f"bps ({treat})"
        best = max(rows_for_treat(table, treat), key=lambda row: row[col])
        rows.append({
            "treat": treat,
            "peak bps": best[col],
            "overclockers": best["overclockers"],
            "treaters": best["treaters"],
            "aviaries": best["aviaries"],
            "electrodes/sec": int(best["electrodes/sec"]),
            "gold/sec": best["gold"],
        })
    print(format_table(rows))


def print_top_bps(table, n=5):
    print_section("TOP 5 CONFIGURATIONS BY BPS PER TREAT TYPE")
    for treat in TREAT_BOOSTS:
        col = f"bps ({treat})"
        print(f"\n  {treat.upper()}")
        print(format_table(top_rows(rows_for_treat(table, treat), col, n), LOCATION_COLUMNS + [col]))


def print_electrode_efficiency(table, n=10):
    print_section("BEST BPS/ELECTRODE")
    for treat in ["none", "soul treat"]:
        efficiency_col = f"bps/electrode ({treat})"
        bps_col = f"bps ({treat})"
        top = top_rows(rows_for_treat(table, treat), efficiency_col, n)
        print(f"\n  {treat.upper()}")
        print(format_table(top, LOCATION_COLUMNS + [bps_col, efficiency_col]))


def print_electrode_budget(table, n=3):
    print_section("BEST BPS FOR EACH ELECTRODE BUDGET")
    for budget in [1, 2, 3]:
        print(f"\n  MAX {budget} ELECTRODE(S)/SEC")
        for treat in ["none", "soul treat"]:
            col = f"bps ({treat})"
            candidates = rows_for_treat(table, treat)
            within_budget = [row for row in candidates if row["electrodes/sec"] <= budget]
            print(f"\n    {treat}")
            print(format_table(top_rows(within_budget, col, n), LOCATION_COLUMNS + [col]))


def print_treater_sweet_spots(table):
    print_section("OPTIMAL TREATER COUNT PER OVERCLOCKER (SOUL TREAT)")
    rows = []
    for overclockers in sorted({row["overclockers"] for row in table}):
        candidates = [row for row in table if row["overclockers"] == overclockers]
        best = max(candidates, key=lambda row: row["bps (soul treat)"])
        no_treat = next(row for row in candidates if row["treaters"] == 0)
        multiplier = best["bps (soul treat)"] / no_treat["bps (none)"]
        rows.append({
            "overclockers": overclockers,
            "best_treaters": best["treaters"],
            "aviaries": best["aviaries"],
            "bps (soul treat)": best["bps (soul treat)"],
            "bps (none, 0 treaters)": no_treat["bps (none)"],
            "soul treat multiplier": round(multiplier, 2),
        })
    print(format_table(rows))


def print_diminishing_treaters(table):
    print_section("DIMINISHING RETURNS: MARGINAL BPS GAIN PER TREATER (SOUL TREAT, SELECTED OC)")
    for overclockers in [4, 8, 12, 16]:
        builds = sorted((row for row in table if row["overclockers"] == overclockers), key=lambda row: row["treaters"])
        gains = [after["bps (soul treat)"] - before["bps (soul treat)"] for before, after in pairwise(builds)]
        rows = [{**build, "marginal_bps": gain} for build, gain in zip(builds, [math.nan, *gains])]
        print(f"\n  OC = {overclockers}")
        print(format_table(rows, ["treaters", "aviaries", "bps (soul treat)", "marginal_bps"]))


def print_material_efficiency(table, n=10):
    print_section("BEST BPS PER MATERIAL COST (SOUL TREAT)")
    for material in ["gold", "diamond"]:
        ratio_col = f"bps_soul_per_{material}"
        # tiny costs are rounded down to 0 in the CSV, which makes their ratio infinite
        soul_rows = [
            {**row, ratio_col: row["bps (soul treat)"] / row[material] if row[material] else math.inf}
            for row in rows_for_treat(table, "soul treat")
        ]
        print(f"\n  BPS (SOUL TREAT) / {material.upper()}")
        print(format_table(top_rows(soul_rows, ratio_col, n),
                           [*BLOCK_COUNT_COLUMNS, "bps (soul treat)", material, ratio_col]))
# endregion Treater Analyses


def print_all_analyses():
    table = load_treater_combinations()
    print_summary(table)
    print_treat_type_comparison(table)
    print_top_bps(table)
    print_electrode_efficiency(table)
    print_electrode_budget(table)
    print_treater_sweet_spots(table)
    print_diminishing_treaters(table)
    print_material_efficiency(table)
