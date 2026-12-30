"""Modular Centrifuge throughput and gearbox wax use (see explanation/modular_centrifuge_math.md)."""

import unittest

from backend.centrifuge_model import FREE_BLOCKS, centrifuge_stats


class TestCentrifugeModel(unittest.TestCase):

    # region Layout
    def test_free_blocks(self):
        # 22 blocks minus core, ME import hatch, ME export hatch and heater
        self.assertEqual(FREE_BLOCKS, 18)

    def test_too_many_blocks_is_rejected(self):
        with self.assertRaises(ValueError):
            centrifuge_stats(10, 9, probabilistic=False)

    def test_negative_blocks_are_rejected(self):
        with self.assertRaises(ValueError):
            centrifuge_stats(-1, 0, probabilistic=False)
        with self.assertRaises(ValueError):
            centrifuge_stats(0, -1, probabilistic=False)
    # endregion Layout

    # region Guaranteed Combs
    def test_all_gearboxes_guaranteed(self):
        # 3 Speedier: 1 / (1 - 0.9) = 10x; heater 3x -> 300 / 30 = 10 ticks; batch round(32 * 28) = 896
        stats = centrifuge_stats(18, 0, probabilistic=False)
        self.assertEqual(stats["blocks_per_batch"], 896)
        self.assertEqual(stats["ticks_per_batch"], 10)
        self.assertAlmostEqual(stats["blocks_per_second"], 1792)
        self.assertAlmostEqual(stats["wax_per_comb_block"], 18 * 40 / 896)

    def test_gearboxes_and_overclockers_guaranteed(self):
        # batch round(32 * 14.5) = 464; speed 10 * (3 + 11.25) = 142.5 -> ceil(300 / 142.5) = 3 ticks
        stats = centrifuge_stats(9, 9, probabilistic=False)
        self.assertEqual(stats["blocks_per_batch"], 464)
        self.assertEqual(stats["ticks_per_batch"], 3)
        self.assertAlmostEqual(stats["blocks_per_second"], 464 / 3 * 20)
        self.assertAlmostEqual(stats["wax_per_comb_block"], 9 * 40 / 464)

    def test_best_guaranteed_layout(self):
        # batch round(32 * 13) = 416; speed 10 * (3 + 12.5) = 155 -> ceil(300 / 155) = 2 ticks
        stats = centrifuge_stats(8, 10, probabilistic=False)
        self.assertEqual(stats["ticks_per_batch"], 2)
        self.assertAlmostEqual(stats["blocks_per_second"], 4160)

    def test_no_gearboxes_uses_no_wax(self):
        stats = centrifuge_stats(0, 0, probabilistic=False)
        self.assertEqual(stats["blocks_per_batch"], 32)
        self.assertEqual(stats["wax_per_comb_block"], 0)
    # endregion Guaranteed Combs

    # region Probabilistic Combs
    def test_all_gearboxes_probabilistic(self):
        # no Speedier upgrades: heater 3x -> 100 ticks per batch
        stats = centrifuge_stats(18, 0, probabilistic=True)
        self.assertEqual(stats["blocks_per_batch"], 896)
        self.assertEqual(stats["ticks_per_batch"], 100)
        self.assertAlmostEqual(stats["blocks_per_second"], 179.2)

    def test_overclockers_probabilistic(self):
        # speed 3 + 1.25 * 2 = 5.5 -> ceil(300 / 5.5) = 55 ticks; batch round(32 * 2.5) = 80
        stats = centrifuge_stats(1, 2, probabilistic=True)
        self.assertEqual(stats["blocks_per_batch"], 80)
        self.assertEqual(stats["ticks_per_batch"], 55)
        self.assertAlmostEqual(stats["blocks_per_second"], 80 / 55 * 20)
    # endregion Probabilistic Combs


if __name__ == "__main__":
    unittest.main()
