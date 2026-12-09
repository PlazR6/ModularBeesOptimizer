"""
Base ingredients needed to craft the treats a build eats.

Ingredients that have a recipe in TREAT_RECIPES are expanded recursively; anything else
(vanilla items, other mods' items, honey jelly, which is only centrifuged) is a base ingredient.
"""

from backend.constants import TREAT_ITEM_IDS, TREAT_RECIPES


# region Recipe Expansion
def base_ingredients_per_item(item_id):
    """{base ingredient: amount} needed to craft ONE `item_id`, expanding every intermediate recipe."""
    recipe = TREAT_RECIPES[item_id]
    totals = {}
    for ingredient, count in recipe["ingredients"].items():
        amount = count / recipe["output_count"]
        if ingredient in TREAT_RECIPES:
            for base_ingredient, base_amount in base_ingredients_per_item(ingredient).items():
                totals[base_ingredient] = totals.get(base_ingredient, 0) + base_amount * amount
        else:
            totals[ingredient] = totals.get(ingredient, 0) + amount
    return totals
# endregion Recipe Expansion


# region Build Consumption
def base_ingredients_per_second(build):
    """
    {base ingredient: amount/sec} to craft every treat `build` (a BuildConfig) eats, across all
    its multiblocks. Empty when the build's treat has no crafting recipe (or is "none").
    """
    item_id = TREAT_ITEM_IDS.get(build.treat)
    if item_id is None or not build.treats_per_second:
        return {}
    return {
        ingredient: amount * build.treats_per_second
        for ingredient, amount in base_ingredients_per_item(item_id).items()
    }
# endregion Build Consumption
