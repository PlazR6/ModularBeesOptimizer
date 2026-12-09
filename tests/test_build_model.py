"""Aviary build output, electrode wear and treat use, checked against hand-calculated numbers."""

import unittest

from backend.build_model import (
    BuildConfig, bps_no_treaters, bps_with_treaters, electrode_damage, electrode_lifetime_seconds,
    material_cost_per_second, treat_consumption,
)

# 8 aviaries / 8 overclockers / 8 treaters: 1.6 * 8 * (1 + 1.25 * 8) * (1 + 8 * boost)
BPS_8_8_8_BY_TREAT = {
    "none": 140.8,
    "honey bottle": 174.592,
    "honey treat": 208.384,
    "honey block": 309.76,
    "honey jelly": 591.36,
    "royal treat": 1267.2,
    "ender treat": 2393.6,
    "soul treat": 4083.2,
}

# 8 treaters * 40 bees * (1 + 1.25 * 8) cycles per 142.5 s
TREATS_PER_SECOND_8_8_8 = 3520 / 142.5


class TestBuildModel(unittest.TestCase):

    # region Output
    def test_bps_without_treaters(self):
        self.assertAlmostEqual(bps_no_treaters(1, 0), 1.6)
        self.assertAlmostEqual(bps_no_treaters(8, 8), 140.8)
        self.assertAlmostEqual(bps_no_treaters(16, 8), 281.6)

    def test_bps_with_treaters(self):
        self.assertAlmostEqual(bps_with_treaters(8, 8, 8, 3.5), 4083.2)
        self.assertAlmostEqual(bps_with_treaters(8, 8, 0, 3.5), 140.8)

    def test_8_8_8_build_bps_for_every_treat(self):
        for treat, expected_bps in BPS_8_8_8_BY_TREAT.items():
            with self.subTest(treat=treat):
                self.assertAlmostEqual(BuildConfig(8, 8, 8, treat).bps, expected_bps)

    def test_treat_has_no_effect_without_treaters(self):
        build = BuildConfig(8, 8, 0, "soul treat")
        self.assertEqual(build.treat_boost, 0.0)
        self.assertAlmostEqual(build.bps, 140.8)
    # endregion Output

    # region Electrodes
    def test_electrode_damage_per_tick(self):
        self.assertEqual(electrode_damage(5), 1)
        self.assertEqual(electrode_damage(40), 11)
        self.assertEqual(electrode_damage(80), 67)

    def test_electrode_lifetime(self):
        self.assertAlmostEqual(electrode_lifetime_seconds(8), 30000 / 11 / 20)
        self.assertAlmostEqual(electrode_lifetime_seconds(16), 30000 / 67 / 20)

    def test_material_cost_per_second(self):
        lifetime = electrode_lifetime_seconds(8)
        materials = material_cost_per_second(8, lifetime)
        self.assertAlmostEqual(materials["gold"], 8.272)
        self.assertAlmostEqual(materials["smithing_template"], 8 / lifetime)

    def test_material_cost_scales_with_multiblocks(self):
        single = BuildConfig(8, 8, 8, "soul treat").materials_per_second
        triple = BuildConfig(8, 8, 8, "soul treat", multiblocks=3).materials_per_second
        for material in single.index:
            with self.subTest(material=material):
                self.assertAlmostEqual(triple[material], single[material] * 3)
    # endregion Electrodes

    # region Treats
    def test_treat_consumption_8_8_8(self):
        self.assertAlmostEqual(treat_consumption(8, 8, 8), TREATS_PER_SECOND_8_8_8)

    def test_treat_consumption_without_overclockers(self):
        # 1 treater feeding 5 bees once every 142.5 s
        self.assertAlmostEqual(treat_consumption(1, 0, 1), 5 / 142.5)

    def test_treats_per_second_per_minute_per_hour(self):
        per_second = BuildConfig(8, 8, 8, "soul treat").treats_per_second
        self.assertAlmostEqual(per_second, 24.701754386, places=6)
        self.assertAlmostEqual(per_second * 60, 1482.105263158, places=6)
        self.assertAlmostEqual(per_second * 3600, 88926.315789474, places=6)

    def test_treat_use_is_the_same_for_every_treat(self):
        for treat in BPS_8_8_8_BY_TREAT:
            if treat == "none":
                continue
            with self.subTest(treat=treat):
                self.assertAlmostEqual(BuildConfig(8, 8, 8, treat).treats_per_second, TREATS_PER_SECOND_8_8_8)

    def test_no_treats_used_without_a_treat_or_treaters(self):
        self.assertEqual(BuildConfig(8, 8, 8, "none").treats_per_second, 0.0)
        self.assertEqual(BuildConfig(8, 8, 0, "soul treat").treats_per_second, 0.0)

    def test_treats_scale_with_multiblocks(self):
        build = BuildConfig(8, 8, 8, "soul treat", multiblocks=4)
        self.assertAlmostEqual(build.treats_per_second, TREATS_PER_SECOND_8_8_8 * 4)
    # endregion Treats


if __name__ == "__main__":
    unittest.main()
