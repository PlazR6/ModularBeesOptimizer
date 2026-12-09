"""Comb outputs from data/comb_outputs.csv, stability upgrades, bee production and bees needed."""

import unittest

import pandas as pd

from backend.build_model import BuildConfig
from backend.comb_supply import (
    bee_production, bees_needed, effective_chance, expected_items_per_comb_block, list_bees,
    output_per_comb_block,
)

# Chances in comb_outputs.csv: copper/gold/iron 0.4, diamond 0.2, netherite scrap 0.1 (1 item, 4 combs per block)
ITEMS_PER_COMB_BLOCK = {"copper": 1.6, "netherite_scrap": 0.4, "gold": 1.6, "diamond": 0.8, "iron": 1.6}
ITEMS_PER_COMB_BLOCK_3_STABILITY = {"copper": 3.4, "netherite_scrap": 2.2, "gold": 3.4, "diamond": 2.6, "iron": 3.4}


class TestCombSupply(unittest.TestCase):

    # region Chances
    def test_stability_adds_15_points_per_upgrade(self):
        self.assertAlmostEqual(effective_chance(0.4, 0), 0.4)
        self.assertAlmostEqual(effective_chance(0.4, 3), 0.85)
        self.assertAlmostEqual(effective_chance(0.1, 4), 0.7)

    def test_chance_is_capped_at_one(self):
        self.assertEqual(effective_chance(0.4, 4), 1.0)

    def test_guaranteed_outputs_are_unchanged(self):
        self.assertEqual(effective_chance(1, 4), 1)

    def test_stability_upgrade_count_is_limited_to_slots(self):
        with self.assertRaises(ValueError):
            effective_chance(0.4, 5)
        with self.assertRaises(ValueError):
            effective_chance(0.4, -1)

    def test_expected_items_use_average_amount(self):
        row = pd.Series({"chance": 0.5, "amount_min": 4, "amount_max": 8})
        self.assertAlmostEqual(expected_items_per_comb_block(row), 0.5 * 6 * 4)
    # endregion Chances

    # region Comb Outputs
    def test_output_per_comb_block(self):
        per_block = output_per_comb_block()
        for material, expected in ITEMS_PER_COMB_BLOCK.items():
            with self.subTest(material=material):
                self.assertAlmostEqual(per_block[material], expected)

    def test_output_per_comb_block_with_stability(self):
        per_block = output_per_comb_block(stability_upgrades=3)
        for material, expected in ITEMS_PER_COMB_BLOCK_3_STABILITY.items():
            with self.subTest(material=material):
                self.assertAlmostEqual(per_block[material], expected)

    def test_list_bees_is_sorted_and_unique(self):
        bees = list_bees()
        self.assertEqual(bees, sorted(set(bees)))
        self.assertIn("productivebees:copper", bees)
    # endregion Comb Outputs

    # region Production
    def test_copper_bee_production_8_8_8_soul_treat(self):
        result = bee_production("productivebees:copper", 40, overclockers=8, treaters=8, treat="soul treat")
        self.assertAlmostEqual(result["aviaries"], 8)
        self.assertAlmostEqual(result["comb_blocks_per_second"], 4083.2)
        raw_copper = next(o for o in result["outputs"] if o["material"] == "minecraft:raw_copper")
        self.assertAlmostEqual(raw_copper["per_second"], 1.6 * 4083.2)

    def test_unknown_bee_is_rejected(self):
        with self.assertRaises(ValueError):
            bee_production("productivebees:not_a_bee", 5)
    # endregion Production

    # region Bee Counts
    def test_bees_needed(self):
        build = BuildConfig(8, 8, 8, "soul treat")
        needed = pd.Series({material: 1.0 for material in ITEMS_PER_COMB_BLOCK})
        table = bees_needed(build, needed)
        # 1 copper/sec from builds making 1.6 * 4083.2 copper/sec each, 40 bees per build
        self.assertAlmostEqual(table.loc["copper", "bees"], 40 / (1.6 * 4083.2))
        self.assertAlmostEqual(table.loc["netherite_scrap", "bees"], 40 / (0.4 * 4083.2))
        self.assertEqual(table.loc["copper", "bees (rounded)"], 1)
    # endregion Bee Counts


if __name__ == "__main__":
    unittest.main()
