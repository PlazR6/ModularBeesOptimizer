"""Brute-force search over aviary / overclocker / treater splits."""

import unittest

from backend.aviary_optimizer import AviaryOptimizer
from backend.constants import TREAT_BOOSTS


class TestAviaryOptimizer(unittest.TestCase):

    # region Small Search
    def test_best_three_block_build(self):
        # 1 aviary, 1 overclocker, 1 soul treater: 1.6 * 2.25 * 4.5
        _, best = AviaryOptimizer(total_blocks=3).calculate()
        self.assertAlmostEqual(best["bps"], 16.2)
        self.assertEqual((best["aviaries"], best["overclockers"], best["treaters"]), (1, 1, 1))
        self.assertEqual(best["treat"], "soul treat")

    def test_every_split_is_tried(self):
        # splits with treaters get one row per treat (8), the 3 without treaters get one row each
        results, _ = AviaryOptimizer(total_blocks=3).calculate()
        self.assertEqual(len(results), 3 * len(TREAT_BOOSTS) + 3)

    def test_results_are_sorted_best_first(self):
        results, _ = AviaryOptimizer(total_blocks=6).calculate()
        self.assertTrue(results["bps"].is_monotonic_decreasing)

    def test_every_build_uses_all_blocks(self):
        results, _ = AviaryOptimizer(total_blocks=6).calculate()
        totals = results["aviaries"] + results["overclockers"] + results["treaters"]
        self.assertTrue((totals == 6).all())
    # endregion Small Search

    # region Limits
    def test_max_treaters_is_respected(self):
        results, _ = AviaryOptimizer(total_blocks=6, max_treaters=0).calculate()
        self.assertTrue((results["treaters"] == 0).all())

    def test_max_overclockers_is_respected(self):
        results, _ = AviaryOptimizer(total_blocks=6, max_overclockers=1).calculate()
        self.assertTrue((results["overclockers"] <= 1).all())

    def test_min_aviaries_is_respected(self):
        results, _ = AviaryOptimizer(total_blocks=6, min_aviaries=4).calculate()
        self.assertTrue((results["aviaries"] >= 4).all())
    # endregion Limits


if __name__ == "__main__":
    unittest.main()
