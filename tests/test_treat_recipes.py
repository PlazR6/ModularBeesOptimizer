"""Base ingredients needed to craft the treats a build eats."""

import unittest

from backend.build_model import BuildConfig
from backend.treat_recipes import base_ingredients_per_item, base_ingredients_per_second

# 8 treaters * 40 bees * (1 + 1.25 * 8) / 142.5 = 3520 / 142.5 = 1408 / 57 soul treats per second
SOUL_TREATS_PER_SECOND_8_8_8 = 1408 / 57


class TestTreatRecipes(unittest.TestCase):

    # region Recipe Expansion
    def test_royal_treat(self):
        self.assertEqual(base_ingredients_per_item("modularbees:royal_treat"), {
            "productivebees:honey_treat": 1,
            "modularbees:honey_jelly": 3,
            "minecraft:potion (healing)": 1,
        })

    def test_ender_treat_expands_two_royal_treats(self):
        self.assertEqual(base_ingredients_per_item("modularbees:ender_treat"), {
            "productivebees:honey_treat": 2,
            "modularbees:honey_jelly": 7,
            "minecraft:potion (healing)": 2,
            "minecraft:dragon_breath": 1,
            "productivebees:draconic_chunk": 2,
            "minecraft:potion (swiftness)": 1,
        })

    def test_soul_treat_expands_two_ender_treats_and_one_royal_treat(self):
        self.assertEqual(base_ingredients_per_item("modularbees:soul_treat"), {
            "productivebees:honey_treat": 5,
            "modularbees:honey_jelly": 17,
            "minecraft:potion (healing)": 5,
            "minecraft:dragon_breath": 2,
            "productivebees:draconic_chunk": 4,
            "minecraft:potion (swiftness)": 2,
            "minecraft:sculk": 2,
            "minecraft:sculk_catalyst": 1,
            "minecraft:potion (regeneration)": 1,
        })
    # endregion Recipe Expansion

    # region Build Consumption
    def test_8_8_8_soul_treat_per_second(self):
        result = base_ingredients_per_second(BuildConfig(8, 8, 8, "soul treat"))
        expected = {
            "productivebees:honey_treat": 123.50877192982456,
            "modularbees:honey_jelly": 419.9298245614035,
            "minecraft:potion (healing)": 123.50877192982456,
            "minecraft:dragon_breath": 49.40350877192982,
            "productivebees:draconic_chunk": 98.80701754385964,
            "minecraft:potion (swiftness)": 49.40350877192982,
            "minecraft:sculk": 49.40350877192982,
            "minecraft:sculk_catalyst": 24.70175438596491,
            "minecraft:potion (regeneration)": 24.70175438596491,
        }
        self.assertEqual(list(result), list(expected))
        for ingredient, per_second in expected.items():
            self.assertAlmostEqual(result[ingredient], per_second)

    def test_8_8_8_soul_treat_per_hour(self):
        result = base_ingredients_per_second(BuildConfig(8, 8, 8, "soul treat"))
        # 17 * 1408 / 57 * 3600 honey jelly, 1408 / 57 * 3600 sculk catalysts
        self.assertAlmostEqual(result["modularbees:honey_jelly"] * 3600, 1511747.3684210526)
        self.assertAlmostEqual(result["minecraft:sculk_catalyst"] * 3600, 88926.31578947368)

    def test_multiblocks_multiply_ingredients(self):
        result = base_ingredients_per_second(BuildConfig(8, 8, 8, "royal treat", multiblocks=3))
        # 3 * 1408 / 57 royal treats/sec, 3 honey jelly each
        self.assertAlmostEqual(result["modularbees:honey_jelly"], 222.31578947368422)
        self.assertAlmostEqual(result["productivebees:honey_treat"], 74.10526315789474)
    # endregion Build Consumption

    # region Not Craftable
    def test_no_treat_needs_nothing(self):
        self.assertEqual(base_ingredients_per_second(BuildConfig(8, 8, 8, "none")), {})

    def test_treat_without_recipe_needs_nothing(self):
        self.assertEqual(base_ingredients_per_second(BuildConfig(8, 8, 8, "honey jelly")), {})

    def test_no_treaters_needs_nothing(self):
        self.assertEqual(base_ingredients_per_second(BuildConfig(8, 8, 0, "soul treat")), {})
    # endregion Not Craftable


if __name__ == "__main__":
    unittest.main()
