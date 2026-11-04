"""Terminal input and printed reports: one build's material/bee needs, and analyses of data/treater_combinations.csv."""

import numpy as np
import pandas as pd

from backend.build_model import BuildConfig
from backend.comb_supply import bees_needed
from backend.constants import BEES_PER_AVIARY, TREAT_BOOSTS, TREATER_COMBINATIONS_CSV

SEPARATOR = "=" * 70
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
        print(f"\nPer {unit}:\n{np.ceil(per_second * seconds).astype(int).to_string()}")


def print_bee_report(build):
    """Print the bees needed to supply the build's electrode materials."""
    print(f"\nBees needed, with supply builds configured like this one:\n"
          f"{bees_needed(build, build.materials_per_second).round(2).to_string()}")
# endregion Build Report


# region Treater Analysis Helpers
def load_treater_combinations(csv_path=TREATER_COMBINATIONS_CSV):
    return pd.read_csv(csv_path)


def print_section(title):
    print(f"\n{SEPARATOR}\n {title}\n{SEPARATOR}")


def rows_for_treat(table, treat):
    """Rows where `treat` applies: every build for "none", only builds with treaters otherwise."""
    if treat == "none":
        return table
    return table[table["treaters"] > 0]
# endregion Treater Analysis Helpers


# region Treater Analyses
def print_summary(table):
    print_section("DATASET SUMMARY")
    print(f"  Total configurations : {len(table)}")
    print(f"  Overclocker range    : {table['overclockers'].min()} – {table['overclockers'].max()}")
    print(f"  Treater range        : {table['treaters'].min()} – {table['treaters'].max()}")
    print("\n  BPS ranges:")
    for treat in ["none", "soul treat"]:
        col = f"bps ({treat})"
        print(f"    {treat:12s}: min={table[col].min():.2f}  max={table[col].max():.2f}  mean={table[col].mean():.2f}")
    print("\n  Electrodes/sec distribution:")
    print(table["electrodes/sec"].value_counts().sort_index().to_string())


def print_treat_type_comparison(table):
    print_section("PEAK BPS PER TREAT TYPE AND WHERE IT OCCURS")
    rows = []
    for treat in TREAT_BOOSTS:
        col = f"bps ({treat})"
        candidates = rows_for_treat(table, treat)
        best = candidates.loc[candidates[col].idxmax()]
        rows.append({
            "treat": treat,
            "peak bps": best[col],
            "overclockers": int(best["overclockers"]),
            "treaters": int(best["treaters"]),
            "aviaries": int(best["aviaries"]),
            "electrodes/sec": int(best["electrodes/sec"]),
            "gold/sec": best["gold"],
        })
    print(pd.DataFrame(rows).to_string(index=False))


def print_top_bps(table, n=5):
    print_section("TOP 5 CONFIGURATIONS BY BPS PER TREAT TYPE")
    for treat in TREAT_BOOSTS:
        col = f"bps ({treat})"
        top = rows_for_treat(table, treat).nlargest(n, col)[LOCATION_COLUMNS + [col]]
        print(f"\n  {treat.upper()}")
        print(top.to_string(index=False))


def print_electrode_efficiency(table, n=10):
    print_section("BEST BPS/ELECTRODE")
    for treat in ["none", "soul treat"]:
        efficiency_col = f"bps/electrode ({treat})"
        bps_col = f"bps ({treat})"
        top = rows_for_treat(table, treat).nlargest(n, efficiency_col)[LOCATION_COLUMNS + [bps_col, efficiency_col]]
        print(f"\n  {treat.upper()}")
        print(top.to_string(index=False))


def print_electrode_budget(table, n=3):
    print_section("BEST BPS FOR EACH ELECTRODE BUDGET")
    for budget in [1, 2, 3]:
        print(f"\n  MAX {budget} ELECTRODE(S)/SEC")
        for treat in ["none", "soul treat"]:
            col = f"bps ({treat})"
            candidates = rows_for_treat(table, treat)
            within_budget = candidates[candidates["electrodes/sec"] <= budget]
            print(f"\n    {treat}")
            print(within_budget.nlargest(n, col)[LOCATION_COLUMNS + [col]].to_string(index=False))


def print_treater_sweet_spots(table):
    print_section("OPTIMAL TREATER COUNT PER OVERCLOCKER (SOUL TREAT)")
    rows = []
    for overclockers in sorted(table["overclockers"].unique()):
        sub = table[table["overclockers"] == overclockers]
        best = sub.loc[sub["bps (soul treat)"].idxmax()]
        no_treat = sub[sub["treaters"] == 0].iloc[0]
        multiplier = best["bps (soul treat)"] / no_treat["bps (none)"]
        rows.append({
            "overclockers": overclockers,
            "best_treaters": int(best["treaters"]),
            "aviaries": int(best["aviaries"]),
            "bps (soul treat)": best["bps (soul treat)"],
            "bps (none, 0 treaters)": no_treat["bps (none)"],
            "soul treat multiplier": round(multiplier, 2),
        })
    print(pd.DataFrame(rows).to_string(index=False))


def print_diminishing_treaters(table):
    print_section("DIMINISHING RETURNS: MARGINAL BPS GAIN PER TREATER (SOUL TREAT, SELECTED OC)")
    for overclockers in [4, 8, 12, 16]:
        sub = table[table["overclockers"] == overclockers].sort_values("treaters").reset_index(drop=True)
        sub["marginal_bps"] = sub["bps (soul treat)"].diff().round(2)
        print(f"\n  OC = {overclockers}")
        print(sub[["treaters", "aviaries", "bps (soul treat)", "marginal_bps"]].to_string(index=False))


def print_material_efficiency(table, n=10):
    print_section("BEST BPS PER MATERIAL COST (SOUL TREAT)")
    for material in ["gold", "diamond"]:
        ratio_col = f"bps_soul_per_{material}"
        soul_rows = rows_for_treat(table, "soul treat").copy()
        soul_rows[ratio_col] = soul_rows["bps (soul treat)"] / soul_rows[material]
        top = soul_rows.nlargest(n, ratio_col)[
            ["overclockers", "treaters", "aviaries", "bps (soul treat)", material, ratio_col]
        ].round(2)
        print(f"\n  BPS (SOUL TREAT) / {material.upper()}")
        print(top.to_string(index=False))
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
