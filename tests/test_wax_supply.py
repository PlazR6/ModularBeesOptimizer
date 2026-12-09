"""Gearbox wax needed to centrifuge an aviary build's comb blocks."""

import unittest

from backend.wax_supply import wax_requirement


class TestWaxSupply(unittest.TestCase):

    # region Capacity Limited
    def test_one_centrifuge_cannot_keep_up_with_8_8_8_soul_treat(self):
        # 4083.2 blocks/s produced, one centrifuge (18 gearboxes, guaranteed) handles 1792/s
        result = wax_requirement(40, overclockers=8, treaters=8, treat="soul treat")
        self.assertAlmostEqual(result["comb_blocks_per_second"], 4083.2)
        self.assertAlmostEqual(result["capacity_blocks_per_second"], 1792)
        self.assertAlmostEqual(result["processed_blocks_per_second"], 1792)
        self.assertEqual(result["centrifuges_needed"], 3)
        # 1792 blocks/s * 720 wax per 896-block batch
        self.assertAlmostEqual(result["wax_per_second"], 1440)
        self.assertAlmostEqual(result["wax_blocks_per_second"], 160)
        self.assertAlmostEqual(result["wax_per_hour"], 1440 * 3600)
    # endregion Capacity Limited

    # region Supply Limited
    def test_enough_centrifuges_process_everything(self):
        result = wax_requirement(40, overclockers=8, treaters=8, treat="soul treat", centrifuge_multiblocks=3)
        self.assertAlmostEqual(result["processed_blocks_per_second"], 4083.2)
        self.assertAlmostEqual(result["wax_per_second"], 4083.2 * 720 / 896)

    def test_aviary_multiblocks_add_up(self):
        result = wax_requirement(40, overclockers=8, treaters=8, treat="none", aviary_multiblocks=2)
        self.assertEqual(result["total_bees"], 80)
        self.assertAlmostEqual(result["comb_blocks_per_second"], 281.6)
        self.assertAlmostEqual(result["wax_per_second"], 281.6 * 720 / 896)
    # endregion Supply Limited

    # region Loadouts
    def test_probabilistic_loadout_is_slower(self):
        result = wax_requirement(40, overclockers=8, treaters=8, treat="none", probabilistic=True)
        self.assertEqual(result["loadout"], "3 Stability + Omega")
        self.assertAlmostEqual(result["capacity_blocks_per_second"], 179.2)
        self.assertEqual(result["centrifuges_needed"], 1)

    def test_no_gearboxes_uses_no_wax(self):
        result = wax_requirement(40, overclockers=8, gearboxes=0)
        self.assertEqual(result["wax_per_second"], 0)
    # endregion Loadouts


if __name__ == "__main__":
    unittest.main()
