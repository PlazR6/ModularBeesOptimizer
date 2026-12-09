"""
Everything behind the UI, shared by the local server and the in-browser (Pyodide)
GitHub Pages site. Each payload function takes the query parameters
({name: text}) and returns a JSON-ready object, or raises ValueError with a
message that is safe to show the user.
"""

import json

from backend.aviary_optimizer import AviaryOptimizer
from backend.build_model import BuildConfig, electrode_lifetime_seconds
from backend.build_tables import build_treater_table
from backend.comb_supply import bee_production, bees_needed, list_bees
from backend.centrifuge_model import FREE_BLOCKS
from backend.constants import (
    BEES_PER_AVIARY, CENTRIFUGE_UPGRADE_SLOTS, DEFAULT_HONEY_JELLY_ROUTE, HONEY_JELLY_ROUTES, MATERIALS_PER_ELECTRODE,
    STABILITY_CHANCE_BONUS, TOTAL_BLOCKS, TREAT_BOOSTS,
)
from backend.treat_recipes import base_ingredients_per_second
from backend.treat_resource_supply import bees_for_treat_resources
from backend.wax_supply import wax_requirement

MAX_OPTIMIZER_ROWS = 500
DEFAULT_OPTIMIZER_ROWS = 50
COMB_TYPES = ("guaranteed", "probabilistic")
OPTIMIZER_SORT_COLUMNS = ("bps", "aviaries", "overclockers", "treaters", "electrodes_per_second")


# region Parameter Parsing
def _number(params, key, kind=int, default=None, minimum=None):
    text = params.get(key, "").strip()
    if not text:
        if default is None:
            raise ValueError(f"'{key}' is required")
        return default
    try:
        value = kind(text)
    except ValueError:
        raise ValueError(f"'{key}' must be a number, got {text!r}") from None
    if minimum is not None and value < minimum:
        raise ValueError(f"'{key}' must be at least {minimum}")
    return value
# endregion Parameter Parsing


# region Build Summary
def summarize_build(build, stability_upgrades=0, honey_jelly_route=DEFAULT_HONEY_JELLY_ROUTE):
    """
    A JSON-ready dict describing `build` (a BuildConfig); figures marked "per multiblock" are for one copy.
    `stability_upgrades` applies to the supply (bees needed) figures, and `honey_jelly_route` ("imperial" or
    "honey block") picks how the treats' honey jelly is made.
    """
    per_second = build.materials_per_second
    lifetime = electrode_lifetime_seconds(build.aviaries)
    bees_per_multiblock = build.aviaries * BEES_PER_AVIARY

    return {
        "build": {
            "aviaries": build.aviaries,
            "overclockers": build.overclockers,
            "treaters": build.treaters,
            "treat": build.treat,
            "multiblocks": build.multiblocks,
            "total_blocks": build.aviaries + build.overclockers + build.treaters,
        },
        "bps_per_multiblock": build.bps,
        "bps_total": build.bps * build.multiblocks,
        "bees_per_multiblock": bees_per_multiblock,
        "bees_total": bees_per_multiblock * build.multiblocks,
        "electrode_lifetime_seconds": lifetime,
        "electrodes_per_second": build.overclockers / lifetime * build.multiblocks,
        "treats_per_second": build.treats_per_second,
        "treat_ingredients": [
            {"ingredient": name, "per_second": amount} for name, amount in base_ingredients_per_second(build).items()
        ],
        "honey_jelly_route": honey_jelly_route,
        "treat_resource_bees": bees_for_treat_resources(build, stability_upgrades, honey_jelly_route),
        "materials": [{"material": name, "per_second": amount} for name, amount in per_second.items()],
        "stability_upgrades": stability_upgrades,
        "bees_needed": _bees_needed_rows(build, per_second, stability_upgrades),
        "stability_comparison": _stability_comparison_rows(build, per_second),
        "treat_comparison": _treat_comparison_rows(build),
    }


def _bees_needed_rows(build, per_second, stability_upgrades):
    table = bees_needed(build, per_second, stability_upgrades).rename_axis("material").reset_index()
    return table.rename(columns={
        "needed/sec": "needed_per_second",
        "per_block": "items_per_comb_block",
        "build items/sec": "build_items_per_second",
        "bees (rounded)": "bees_rounded",
    }).to_dict("records")


def _stability_comparison_rows(build, per_second):
    """Bees needed at every upgrade count (0 to the slot limit): total and per material."""
    rows = []
    for upgrades in range(CENTRIFUGE_UPGRADE_SLOTS + 1):
        table = bees_needed(build, per_second, upgrades)
        rows.append({
            "upgrades": upgrades,
            "bees_total": table["bees"].sum(),
            "bees_rounded_total": table["bees (rounded)"].sum(),
            "bees_rounded_by_material": table["bees (rounded)"].to_dict(),
        })
    return rows


def _treat_comparison_rows(build):
    rows = []
    for treat, boost in TREAT_BOOSTS.items():
        variant = BuildConfig(build.aviaries, build.overclockers, build.treaters, treat, build.multiblocks)
        rows.append({"treat": treat, "boost": boost, "bps": variant.bps})
    return rows
# endregion Build Summary


# region Payloads
def meta_payload(params):
    return {
        "treats": [{"name": name, "boost": boost} for name, boost in TREAT_BOOSTS.items()],
        "materials": list(MATERIALS_PER_ELECTRODE),
        "default_total_blocks": TOTAL_BLOCKS,
        "centrifuge_upgrade_slots": CENTRIFUGE_UPGRADE_SLOTS,
        "stability_bonus_per_upgrade": STABILITY_CHANCE_BONUS,
        "centrifuge_free_blocks": FREE_BLOCKS,
        "honey_jelly_routes": list(HONEY_JELLY_ROUTES),
        "default_honey_jelly_route": DEFAULT_HONEY_JELLY_ROUTE,
    }


def build_payload(params):
    treat = params.get("treat", "none")
    if treat not in TREAT_BOOSTS:
        raise ValueError(f"Unknown treat {treat!r}")
    honey_jelly_route = params.get("honey_jelly_route") or DEFAULT_HONEY_JELLY_ROUTE
    if honey_jelly_route not in HONEY_JELLY_ROUTES:
        raise ValueError(f"Unknown honey jelly route {honey_jelly_route!r}")
    build = BuildConfig(
        aviaries=_number(params, "aviaries", minimum=1),
        overclockers=_number(params, "overclockers", minimum=0),
        treaters=_number(params, "treaters", default=0, minimum=0),
        treat=treat,
        multiblocks=_number(params, "multiblocks", default=1, minimum=1),
    )
    try:
        return summarize_build(build, _number(params, "stability_upgrades", default=0, minimum=0), honey_jelly_route)
    except OverflowError:
        raise ValueError("Those numbers are too large to calculate (too many aviaries)") from None


def optimizer_payload(params):
    total_blocks = _number(params, "total_blocks", default=TOTAL_BLOCKS, minimum=1)
    optimizer = AviaryOptimizer(
        total_blocks=total_blocks,
        min_aviaries=_number(params, "min_aviaries", default=1, minimum=1),
        max_overclockers=_number(params, "max_overclockers", default=total_blocks, minimum=0),
        max_treaters=_number(params, "max_treaters", default=total_blocks, minimum=0),
    )
    if optimizer.min_aviaries > total_blocks:
        raise ValueError("'min_aviaries' cannot exceed 'total_blocks'")
    max_electrodes = _number(params, "max_electrodes_per_second", kind=float, default=float("inf"), minimum=0)
    treat = params.get("treat", "")
    if treat and treat not in TREAT_BOOSTS:
        raise ValueError(f"Unknown treat {treat!r}")
    sort_by = params.get("sort_by", "bps")
    if sort_by not in OPTIMIZER_SORT_COLUMNS:
        raise ValueError(f"Cannot sort by {sort_by!r}")
    ascending = params.get("order", "desc") == "asc"
    limit = min(_number(params, "limit", default=DEFAULT_OPTIMIZER_ROWS, minimum=1), MAX_OPTIMIZER_ROWS)

    results, _best = optimizer.calculate()
    lifetimes = {aviaries: electrode_lifetime_seconds(aviaries) for aviaries in results["aviaries"].unique()}
    results["electrodes_per_second"] = results["overclockers"] / results["aviaries"].map(lifetimes)
    matching = results[results["electrodes_per_second"] <= max_electrodes]
    if treat:
        matching = matching[matching["treat"] == treat]
    matching = matching.sort_values(sort_by, ascending=ascending, kind="stable")
    return {"matching": len(matching), "rows": matching.head(limit).to_dict("records")}


def bees_payload(params):
    return {"bees": list_bees()}


def bee_production_payload(params):
    treat = params.get("treat", "none")
    if treat not in TREAT_BOOSTS:
        raise ValueError(f"Unknown treat {treat!r}")
    return bee_production(
        bee=params.get("bee", ""),
        bee_count=_number(params, "bees", kind=float, minimum=0),
        overclockers=_number(params, "overclockers", default=0, minimum=0),
        treaters=_number(params, "treaters", default=0, minimum=0),
        treat=treat,
        stability_upgrades=_number(params, "stability_upgrades", default=0, minimum=0),
    )


def wax_payload(params):
    treat = params.get("treat", "none")
    if treat not in TREAT_BOOSTS:
        raise ValueError(f"Unknown treat {treat!r}")
    comb_type = params.get("comb_type", "guaranteed")
    if comb_type not in COMB_TYPES:
        raise ValueError(f"Unknown comb type {comb_type!r}")
    return wax_requirement(
        probabilistic=comb_type == "probabilistic",
        bee_count=_number(params, "bees", kind=float, minimum=0),
        overclockers=_number(params, "overclockers", default=0, minimum=0),
        treaters=_number(params, "treaters", default=0, minimum=0),
        treat=treat,
        gearboxes=_number(params, "gearboxes", default=FREE_BLOCKS, minimum=0),
        centrifuge_overclockers=_number(params, "centrifuge_overclockers", default=0, minimum=0),
        centrifuge_multiblocks=_number(params, "centrifuge_multiblocks", default=1, minimum=1),
        aviary_multiblocks=_number(params, "aviary_multiblocks", default=1, minimum=1),
    )


def table_payload(params):
    table = build_treater_table().reset_index()
    return {"columns": list(table.columns), "rows": table.to_dict("records")}
# endregion Payloads


# region Routing
API_ROUTES = {
    "/api/meta": meta_payload,
    "/api/build": build_payload,
    "/api/optimize": optimizer_payload,
    "/api/table": table_payload,
    "/api/bees": bees_payload,
    "/api/bee-production": bee_production_payload,
    "/api/wax": wax_payload,
}


def to_json(payload):
    """JSON text for a payload (numpy numbers are unwrapped)."""
    return json.dumps(payload, default=lambda value: value.item())


def dispatch(path, params):
    """Run the API route at `path`; returns (http_status, payload)."""
    if path not in API_ROUTES:
        return 404, {"error": "Not found"}
    try:
        return 200, API_ROUTES[path](params)
    except ValueError as error:
        return 400, {"error": str(error)}


def dispatch_json(path, params_json):
    """Browser entry point (Pyodide): JSON params in, JSON {"status", "body"} out."""
    status, body = dispatch(path, json.loads(params_json))
    return to_json({"status": status, "body": body})
# endregion Routing
