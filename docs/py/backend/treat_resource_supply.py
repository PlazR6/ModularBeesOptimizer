"""
Bees needed to supply the bee-made resources behind the treats a build eats.

The treat's base ingredients (backend.treat_recipes) are traced to bee resources through
TREAT_INGREDIENT_SOURCES. Like comb_supply.bees_needed, each resource is made by supply builds
configured like `build` (one multiblock each), filled with that resource's bee:

    builds = needed/sec / (resource/sec of one supply build)
    bees   = builds * aviaries * BEES_PER_AVIARY

    comb resource/sec       = build.bps * comb_chance * resource per comb block
    mob drop resource/sec   = build.bps * pick_chance * items_per_pick

Honey jelly comes from imperial combs or, without imperial bees, from centrifuging honey blocks made of the
honey of normal bees' combs (HONEY_JELLY_ROUTES). Ingredients with no bee source (potions, sculk, dragon's
breath, ...) are listed with no bee, plus a note when there is a reason (NO_BEE_SOURCE_NOTES).
"""

import math

from backend.comb_supply import effective_chance, expected_items_per_comb_block, load_comb_outputs
from backend.constants import (
    BEES_PER_AVIARY, COMB_RESOURCE_SOURCES, COMBS_PER_BLOCK, DEFAULT_HONEY_JELLY_ROUTE, HONEY_JELLY,
    HONEY_JELLY_ROUTES, MOB_DROP_RESOURCE_SOURCES, NO_BEE_SOURCE_NOTES, TREAT_INGREDIENT_SOURCES,
)
from backend.treat_recipes import base_ingredients_per_second

SOURCE_COMB = "comb"
SOURCE_MOB_DROP = "mob drop"
SOURCE_NONE = "none"


# region Resource Demand
def bee_resources_per_second(build):
    """{resource: amount/sec} behind every treat `build` eats, with ingredients traced to bee resources."""
    totals = {}
    for ingredient, amount in base_ingredients_per_second(build).items():
        for resource, per_ingredient in TREAT_INGREDIENT_SOURCES.get(ingredient, {ingredient: 1}).items():
            totals[resource] = totals.get(resource, 0) + amount * per_ingredient
    return totals
# endregion Resource Demand


# region Production Rates
def resource_per_comb_block(source, comb_outputs, stability_upgrades=0):
    """
    Expected resource from ONE comb block: its centrifuge output, or the combs themselves. A source with a
    "second_stage" centrifuges that output once more (honey into honey blocks into honey jelly).
    """
    if source["centrifuge_output"] is None:
        return COMBS_PER_BLOCK
    comb, output = source["centrifuge_output"]
    row = comb_outputs[(comb_outputs["bee"] == comb) & (comb_outputs["material"] == output)]
    if row.empty:
        raise ValueError(f"{comb} -> {output} not found in comb_outputs.csv")
    first_stage = float(expected_items_per_comb_block(row.iloc[0], stability_upgrades))
    second_stage = source.get("second_stage")
    if second_stage is None:
        return first_stage
    chance = effective_chance(second_stage["chance"], stability_upgrades)
    return first_stage / second_stage["input_per_item"] * chance * second_stage["amount"]
# endregion Production Rates


# region Resource Rows
def _supply_row(build, resource, needed, bee, source_kind, build_per_second, comb_chance=None, per_comb_block=None):
    builds = needed / build_per_second
    bees = builds * build.aviaries * BEES_PER_AVIARY
    return {
        "resource": resource,
        "bee": bee,
        "source": source_kind,
        "needed_per_second": needed,
        "comb_chance": comb_chance,
        "items_per_comb_block": per_comb_block,
        "build_per_second": build_per_second,
        "builds": builds,
        "bees": bees,
        "bees_rounded": math.ceil(bees),
        "note": None,
    }


def _comb_row(build, resource, needed, source, comb_outputs, stability_upgrades):
    per_comb_block = resource_per_comb_block(source, comb_outputs, stability_upgrades)
    build_per_second = build.bps * source["comb_chance"] * per_comb_block
    return _supply_row(build, resource, needed, source["bee"], SOURCE_COMB, build_per_second,
                       source["comb_chance"], per_comb_block)


def _mob_drop_row(build, resource, needed):
    source = MOB_DROP_RESOURCE_SOURCES[resource]
    per_pick = source["pick_chance"] * source["items_per_pick"]
    return _supply_row(build, resource, needed, source["bee"], SOURCE_MOB_DROP, build.bps * per_pick,
                       per_comb_block=per_pick)


def _no_source_row(resource, needed):
    return {
        "resource": resource, "bee": None, "source": SOURCE_NONE, "needed_per_second": needed,
        "comb_chance": None, "items_per_comb_block": None, "build_per_second": None,
        "builds": None, "bees": None, "bees_rounded": None, "note": NO_BEE_SOURCE_NOTES.get(resource),
    }
# endregion Resource Rows


# region Bee Counts
def _bees_by_bee(rows):
    """Bees of each type: the sum of the bees its resources need (they come from the same hives' combs)."""
    bees_by_type = {}
    for row in rows:
        bees_by_type[row["bee"]] = bees_by_type.get(row["bee"], 0) + row["bees"]
    return [{"bee": bee, "bees": bees, "bees_rounded": math.ceil(bees)} for bee, bees in bees_by_type.items()]


def comb_resource_sources(honey_jelly_route=DEFAULT_HONEY_JELLY_ROUTE):
    """COMB_RESOURCE_SOURCES plus honey jelly made the chosen way (a key of HONEY_JELLY_ROUTES)."""
    if honey_jelly_route not in HONEY_JELLY_ROUTES:
        raise ValueError(f"Unknown honey jelly route {honey_jelly_route!r}")
    return {**COMB_RESOURCE_SOURCES, HONEY_JELLY: HONEY_JELLY_ROUTES[honey_jelly_route]}


def bees_for_treat_resources(build, stability_upgrades=0, honey_jelly_route=DEFAULT_HONEY_JELLY_ROUTE):
    """
    Bees needed to supply every bee resource behind the treats `build` (a BuildConfig) eats, using supply
    builds configured like `build`. Stability upgrades raise the chance of non-guaranteed comb outputs.
    `honey_jelly_route` is "imperial" (imperial bee combs) or "honey block" (centrifuged honey blocks).
    Returns {"resources": [row per resource, bee-sourced first], "bees_by_bee": [...],
    "bees_total": exact, "bees_rounded_total": sum of the rounded-up bees of each type}.
    """
    comb_outputs = load_comb_outputs()
    comb_sources = comb_resource_sources(honey_jelly_route)
    sourced_rows, unsourced_rows = [], []
    for resource, needed in bee_resources_per_second(build).items():
        if resource in comb_sources:
            sourced_rows.append(_comb_row(build, resource, needed, comb_sources[resource], comb_outputs,
                                          stability_upgrades))
        elif resource in MOB_DROP_RESOURCE_SOURCES:
            sourced_rows.append(_mob_drop_row(build, resource, needed))
        else:
            unsourced_rows.append(_no_source_row(resource, needed))

    bees_by_bee = _bees_by_bee(sourced_rows)
    return {
        "resources": sourced_rows + unsourced_rows,
        "bees_by_bee": bees_by_bee,
        "bees_total": sum(entry["bees"] for entry in bees_by_bee),
        "bees_rounded_total": sum(entry["bees_rounded"] for entry in bees_by_bee),
    }
# endregion Bee Counts
