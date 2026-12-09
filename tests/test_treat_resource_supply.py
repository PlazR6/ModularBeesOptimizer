"""
Bees needed to supply the resources behind a build's treats, checked against hand-calculated numbers.

8/8/8 soul treat build: 3520 / 142.5 = 1408/57 soul treats/sec, and each supply build makes 4083.2 comb
blocks/sec. One soul treat = 5 honey treats, 17 honey jelly, 4 draconic chunks, 2 dragon breath, 2 sculk,
1 sculk catalyst and 5/2/1 healing/swiftness/regeneration potions.

Honey jelly from honey blocks: a honeycomb block centrifuges into 400 mB honey, a honey block is 1000 mB and
gives jelly 10% of the time, so one honeycomb block is worth 400 / 1000 * 0.1 = 0.04 jelly (10x worse than
the imperial comb's 0.4). A wannabee in a Warden-in-amber hive makes catalysts at exactly the build's bps.
"""

import math
import unittest

from backend.build_model import BuildConfig
from backend.treat_resource_supply import (
    bee_resources_per_second, bees_for_treat_resources,
)
from backend.constants import HONEY_JELLY_ROUTES

SOUL_TREATS_PER_SECOND = 1408 / 57
SUPPLY_BPS = 4083.2
BEES_PER_BUILD = 40

# bees = needed / (one supply build's output) * 40 bees per build
HONEYCOMB_BEES = 5 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 4) * BEES_PER_BUILD
HONEY_BEES = 1250 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 400) * BEES_PER_BUILD
HONEY_JELLY_BEES = 17 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 0.4) * BEES_PER_BUILD
DRACONIC_DUST_BEES = 36 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 0.4 * 1.2) * BEES_PER_BUILD   # 40% comb chance, 30% dust
SCULK_CATALYST_BEES = SOUL_TREATS_PER_SECOND / SUPPLY_BPS * BEES_PER_BUILD   # 1 catalyst per soul treat
HONEY_JELLY_FROM_HONEY_BLOCK_BEES = 17 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 0.04) * BEES_PER_BUILD
HONEY_JELLY_FROM_HONEY_BLOCK_BEES_4_STABILITY = 17 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 0.28) * BEES_PER_BUILD

NO_BEE_SOURCE = {
    "minecraft:potion (healing)", "minecraft:potion (swiftness)", "minecraft:potion (regeneration)",
    "minecraft:sculk", "minecraft:dragon_breath",
}


class TestTreatResourceSupply(unittest.TestCase):

    def setUp(self):
        self.soul_build = BuildConfig(8, 8, 8, "soul treat")
        self.soul_result = bees_for_treat_resources(self.soul_build)
        self.soul_rows = {row["resource"]: row for row in self.soul_result["resources"]}

    # region Resource Demand
    def test_soul_treat_resources_per_second(self):
        resources = bee_resources_per_second(self.soul_build)
        expected = {
            "minecraft:honeycomb": 5 * SOUL_TREATS_PER_SECOND,          # 1 per honey treat
            "productivebees:honey (mB)": 1250 * SOUL_TREATS_PER_SECOND,  # 250 mB per honey treat
            "modularbees:honey_jelly": 17 * SOUL_TREATS_PER_SECOND,
            "productivebees:draconic_dust": 36 * SOUL_TREATS_PER_SECOND,  # 9 per chunk
            "minecraft:dragon_breath": 2 * SOUL_TREATS_PER_SECOND,
        }
        for resource, amount in expected.items():
            with self.subTest(resource=resource):
                self.assertAlmostEqual(resources[resource], amount)

    def test_honey_treat_and_draconic_chunk_are_traced_to_bee_resources(self):
        resources = bee_resources_per_second(self.soul_build)
        self.assertNotIn("productivebees:honey_treat", resources)
        self.assertNotIn("productivebees:draconic_chunk", resources)

    def test_no_resources_without_a_crafted_treat(self):
        for treat in ("none", "honey treat", "honey jelly"):
            with self.subTest(treat=treat):
                self.assertEqual(bee_resources_per_second(BuildConfig(8, 8, 8, treat)), {})
    # endregion Resource Demand

    # region Bees Per Resource
    def test_bees_per_resource_8_8_8_soul_treat(self):
        expected = {
            "minecraft:honeycomb": HONEYCOMB_BEES,                 # ~0.3025
            "productivebees:honey (mB)": HONEY_BEES,               # ~0.7562
            "modularbees:honey_jelly": HONEY_JELLY_BEES,           # ~10.2843
            "productivebees:draconic_dust": DRACONIC_DUST_BEES,    # ~18.1488
            "minecraft:sculk_catalyst": SCULK_CATALYST_BEES,       # ~0.2420
        }
        for resource, bees in expected.items():
            with self.subTest(resource=resource):
                self.assertAlmostEqual(self.soul_rows[resource]["bees"], bees)
                self.assertEqual(self.soul_rows[resource]["bees_rounded"], math.ceil(bees))

    def test_bee_types(self):
        self.assertEqual(self.soul_rows["minecraft:honeycomb"]["bee"], "minecraft:bee")
        self.assertEqual(self.soul_rows["productivebees:honey (mB)"]["bee"], "minecraft:bee")
        self.assertEqual(self.soul_rows["modularbees:honey_jelly"]["bee"], "productivebees:imperial")
        self.assertEqual(self.soul_rows["productivebees:draconic_dust"]["bee"], "productivebees:draconic")
        self.assertEqual(self.soul_rows["minecraft:sculk_catalyst"]["bee"], "productivebees:wanna")

    def test_supply_build_output(self):
        self.assertAlmostEqual(self.soul_rows["minecraft:honeycomb"]["build_per_second"], 16332.8)
        self.assertAlmostEqual(self.soul_rows["productivebees:honey (mB)"]["build_per_second"], 1633280)
        self.assertAlmostEqual(self.soul_rows["modularbees:honey_jelly"]["build_per_second"], 1633.28)
        self.assertAlmostEqual(self.soul_rows["productivebees:draconic_dust"]["build_per_second"], 1959.936)
        self.assertAlmostEqual(self.soul_rows["minecraft:sculk_catalyst"]["build_per_second"], 4083.2)
        self.assertEqual(self.soul_rows["minecraft:sculk_catalyst"]["source"], "mob drop")

    def test_ingredients_without_a_bee_source_are_listed(self):
        unsourced = {row["resource"] for row in self.soul_result["resources"] if row["source"] == "none"}
        self.assertEqual(unsourced, NO_BEE_SOURCE)
        for resource in NO_BEE_SOURCE:
            with self.subTest(resource=resource):
                self.assertIsNone(self.soul_rows[resource]["bees"])

    def test_dragon_breath_is_listed_as_bottles_with_a_note(self):
        row = self.soul_rows["minecraft:dragon_breath"]
        self.assertAlmostEqual(row["needed_per_second"], 2 * SOUL_TREATS_PER_SECOND)   # 2 per soul treat
        self.assertEqual(row["source"], "none")
        self.assertIsNone(row["bee"])
        self.assertIn("Do not make dragon's breath with draconic bees", row["note"])
        self.assertIn("productivity", row["note"])

    def test_only_dragon_breath_has_a_note(self):
        notes = {row["resource"] for row in self.soul_result["resources"] if row["note"]}
        self.assertEqual(notes, {"minecraft:dragon_breath"})

    def test_bee_sourced_rows_come_first(self):
        sources = [row["source"] for row in self.soul_result["resources"]]
        first_unsourced = sources.index("none")
        self.assertTrue(all(source == "none" for source in sources[first_unsourced:]))
    # endregion Bees Per Resource

    # region Bee Totals
    def test_bees_by_bee_type(self):
        by_bee = {entry["bee"]: entry for entry in self.soul_result["bees_by_bee"]}
        # honeycomb and honey come from the same combs, so they add up
        self.assertAlmostEqual(by_bee["minecraft:bee"]["bees"], HONEYCOMB_BEES + HONEY_BEES)
        self.assertAlmostEqual(by_bee["productivebees:imperial"]["bees"], HONEY_JELLY_BEES)
        # draconic bees only make dust for the chunks; dragon's breath is no longer made by bees
        self.assertAlmostEqual(by_bee["productivebees:draconic"]["bees"], DRACONIC_DUST_BEES)
        self.assertAlmostEqual(by_bee["productivebees:wanna"]["bees"], SCULK_CATALYST_BEES)
        self.assertEqual(by_bee["productivebees:wanna"]["bees_rounded"], 1)
        self.assertEqual(by_bee["minecraft:bee"]["bees_rounded"], 2)
        self.assertEqual(by_bee["productivebees:imperial"]["bees_rounded"], 11)
        self.assertEqual(by_bee["productivebees:draconic"]["bees_rounded"], 19)

    def test_bee_totals(self):
        self.assertAlmostEqual(self.soul_result["bees_total"],
                               HONEYCOMB_BEES + HONEY_BEES + HONEY_JELLY_BEES + DRACONIC_DUST_BEES
                               + SCULK_CATALYST_BEES)
        self.assertAlmostEqual(self.soul_result["bees_total"], 29.7338, places=3)
        self.assertEqual(self.soul_result["bees_rounded_total"], 2 + 11 + 19 + 1)

    def test_empty_result_without_a_crafted_treat(self):
        result = bees_for_treat_resources(BuildConfig(8, 8, 8, "none"))
        self.assertEqual(result, {"resources": [], "bees_by_bee": [], "bees_total": 0, "bees_rounded_total": 0})
    # endregion Bee Totals

    # region Stability Upgrades
    def test_stability_raises_chance_based_combs_only(self):
        # 4 upgrades: jelly 0.1 -> 0.7, dust 0.3 -> 0.9; honeycomb, honey and catalysts are unchanged
        result = bees_for_treat_resources(self.soul_build, stability_upgrades=4)
        rows = {row["resource"]: row for row in result["resources"]}
        self.assertAlmostEqual(rows["modularbees:honey_jelly"]["bees"],
                               17 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 2.8) * BEES_PER_BUILD)
        self.assertAlmostEqual(rows["productivebees:draconic_dust"]["bees"],
                               36 * SOUL_TREATS_PER_SECOND / (SUPPLY_BPS * 0.4 * 3.6) * BEES_PER_BUILD)
        self.assertAlmostEqual(rows["minecraft:honeycomb"]["bees"], HONEYCOMB_BEES)
        self.assertAlmostEqual(rows["minecraft:sculk_catalyst"]["bees"], SCULK_CATALYST_BEES)
    # endregion Stability Upgrades

    # region Honey Jelly Routes
    def test_imperial_is_the_default_route(self):
        explicit = bees_for_treat_resources(self.soul_build, honey_jelly_route="imperial")
        self.assertEqual(explicit, self.soul_result)

    def test_honey_block_route_uses_normal_bees(self):
        result = bees_for_treat_resources(self.soul_build, honey_jelly_route="honey block")
        rows = {row["resource"]: row for row in result["resources"]}
        jelly = rows["modularbees:honey_jelly"]
        self.assertEqual(jelly["bee"], "minecraft:bee")
        self.assertAlmostEqual(jelly["items_per_comb_block"], 0.04)
        self.assertAlmostEqual(jelly["build_per_second"], SUPPLY_BPS * 0.04)
        self.assertAlmostEqual(jelly["bees"], HONEY_JELLY_FROM_HONEY_BLOCK_BEES)   # ~102.84, 10x the imperial 10.28

    def test_honey_block_route_adds_to_the_normal_bees_and_drops_the_imperial_bees(self):
        result = bees_for_treat_resources(self.soul_build, honey_jelly_route="honey block")
        by_bee = {entry["bee"]: entry for entry in result["bees_by_bee"]}
        self.assertNotIn("productivebees:imperial", by_bee)
        # the honeycomb and honey for the treats, plus the honey that becomes honey blocks, all from the same combs
        self.assertAlmostEqual(by_bee["minecraft:bee"]["bees"],
                               HONEYCOMB_BEES + HONEY_BEES + HONEY_JELLY_FROM_HONEY_BLOCK_BEES)
        self.assertAlmostEqual(result["bees_total"], 122.2928, places=3)
        self.assertEqual(result["bees_rounded_total"], 104 + 19 + 1)

    def test_honey_block_route_benefits_from_stability(self):
        # the honey block recipe's 10% chance becomes 70% with 4 upgrades; the honey itself is guaranteed
        result = bees_for_treat_resources(self.soul_build, stability_upgrades=4, honey_jelly_route="honey block")
        rows = {row["resource"]: row for row in result["resources"]}
        self.assertAlmostEqual(rows["modularbees:honey_jelly"]["items_per_comb_block"], 0.28)
        self.assertAlmostEqual(rows["modularbees:honey_jelly"]["bees"], HONEY_JELLY_FROM_HONEY_BLOCK_BEES_4_STABILITY)

    def test_unknown_route_is_rejected(self):
        with self.assertRaises(ValueError):
            bees_for_treat_resources(self.soul_build, honey_jelly_route="beekeeping")

    def test_every_route_makes_honey_jelly(self):
        for route in HONEY_JELLY_ROUTES:
            with self.subTest(route=route):
                result = bees_for_treat_resources(self.soul_build, honey_jelly_route=route)
                self.assertIn("modularbees:honey_jelly", {row["resource"] for row in result["resources"]})

    def test_totals_for_every_route_and_stability_count(self):
        # (route, stability upgrades): (exact total, rounded total), worked out by hand from the recipes alone
        expected = {
            ("imperial", 0): (29.7338, 33),
            ("imperial", 4): (8.8195, 12),
            ("honey block", 0): (122.2928, 124),
            ("honey block", 4): (22.0422, 24),
        }
        for (route, upgrades), (total, rounded_total) in expected.items():
            with self.subTest(route=route, stability_upgrades=upgrades):
                result = bees_for_treat_resources(self.soul_build, upgrades, route)
                self.assertAlmostEqual(result["bees_total"], total, places=3)
                self.assertEqual(result["bees_rounded_total"], rounded_total)
    # endregion Honey Jelly Routes

    # region Mob Drops
    def test_sculk_catalyst_needs_one_wannabee_pick_per_soul_treat(self):
        # the Warden's loot table is one entry, so each pick is 1 catalyst, boosted like a comb: bps per build
        row = self.soul_rows["minecraft:sculk_catalyst"]
        self.assertAlmostEqual(row["needed_per_second"], SOUL_TREATS_PER_SECOND)
        self.assertAlmostEqual(row["bees"], 0.241984, places=5)

    def test_treats_without_catalysts_need_no_wannabee(self):
        needed = bee_resources_per_second(BuildConfig(8, 8, 8, "royal treat"))
        self.assertNotIn("minecraft:sculk_catalyst", needed)
    # endregion Mob Drops

    # region Other Builds
    def test_royal_treat_three_multiblocks(self):
        # 3 * 1408/57 royal treats/sec; supply builds make 1267.2 comb blocks/sec on royal treats
        result = bees_for_treat_resources(BuildConfig(8, 8, 8, "royal treat", multiblocks=3))
        rows = {row["resource"]: row for row in result["resources"]}
        royal_per_second = 3 * SOUL_TREATS_PER_SECOND
        self.assertAlmostEqual(rows["minecraft:honeycomb"]["bees"], royal_per_second / (1267.2 * 4) * 40)
        self.assertAlmostEqual(rows["productivebees:honey (mB)"]["bees"], 250 * royal_per_second / (1267.2 * 400) * 40)
        self.assertAlmostEqual(rows["modularbees:honey_jelly"]["bees"], 3 * royal_per_second / (1267.2 * 0.4) * 40)
        self.assertNotIn("minecraft:dragon_breath", rows)
        self.assertEqual({entry["bee"] for entry in result["bees_by_bee"]},
                         {"minecraft:bee", "productivebees:imperial"})
    # endregion Other Builds


if __name__ == "__main__":
    unittest.main()
