"""The UI's API layer: routing, parameter checks and the payloads it returns."""

import json
import unittest

from backend.ui.api import dispatch, dispatch_json

BUILD_8_8_8_SOUL = {"aviaries": "8", "overclockers": "8", "treaters": "8", "treat": "soul treat"}


class TestApi(unittest.TestCase):

    # region Routing
    def test_unknown_route(self):
        status, body = dispatch("/api/nothing", {})
        self.assertEqual(status, 404)
        self.assertIn("error", body)

    def test_dispatch_json(self):
        response = json.loads(dispatch_json("/api/build", json.dumps(BUILD_8_8_8_SOUL)))
        self.assertEqual(response["status"], 200)
        self.assertAlmostEqual(response["body"]["bps_total"], 4083.2)
    # endregion Routing

    # region Parameter Checks
    def test_missing_required_parameter(self):
        status, body = dispatch("/api/build", {"overclockers": "8"})
        self.assertEqual(status, 400)
        self.assertIn("aviaries", body["error"])

    def test_unknown_treat(self):
        status, _ = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "treat": "cake"})
        self.assertEqual(status, 400)

    def test_non_numeric_parameter(self):
        status, _ = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "aviaries": "eight"})
        self.assertEqual(status, 400)

    def test_below_minimum(self):
        status, _ = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "aviaries": "0"})
        self.assertEqual(status, 400)

    def test_unknown_comb_type(self):
        status, _ = dispatch("/api/wax", {"bees": "40", "comb_type": "maybe"})
        self.assertEqual(status, 400)
    # endregion Parameter Checks

    # region Build Payload
    def test_build_8_8_8_soul_treat(self):
        status, body = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "multiblocks": "2"})
        self.assertEqual(status, 200)
        self.assertAlmostEqual(body["bps_per_multiblock"], 4083.2)
        self.assertAlmostEqual(body["bps_total"], 8166.4)
        self.assertEqual(body["bees_total"], 80)
        self.assertEqual(body["build"]["total_blocks"], 24)
        self.assertAlmostEqual(body["treats_per_second"], 2 * 3520 / 142.5)
        self.assertAlmostEqual(body["electrodes_per_second"], 2 * 8 / (30000 / 11 / 20))

    def test_treat_comparison_lists_every_treat(self):
        _, body = dispatch("/api/build", BUILD_8_8_8_SOUL)
        bps_by_treat = {row["treat"]: row["bps"] for row in body["treat_comparison"]}
        self.assertAlmostEqual(bps_by_treat["none"], 140.8)
        self.assertAlmostEqual(bps_by_treat["royal treat"], 1267.2)
        self.assertEqual(len(bps_by_treat), 8)

    def test_treat_ingredients(self):
        _, body = dispatch("/api/build", BUILD_8_8_8_SOUL)
        per_second = {row["ingredient"]: row["per_second"] for row in body["treat_ingredients"]}
        self.assertEqual(len(per_second), 9)
        self.assertAlmostEqual(per_second["modularbees:honey_jelly"], 17 * 1408 / 57)
        self.assertAlmostEqual(per_second["minecraft:sculk_catalyst"], 1408 / 57)

    def test_no_treat_ingredients_without_a_treat(self):
        _, body = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "treat": "none"})
        self.assertEqual(body["treat_ingredients"], [])

    def test_treat_resource_bees(self):
        _, body = dispatch("/api/build", BUILD_8_8_8_SOUL)
        bees = body["treat_resource_bees"]
        self.assertAlmostEqual(bees["bees_total"], 29.7338, places=3)
        self.assertEqual(bees["bees_rounded_total"], 33)
        json.dumps(bees)   # must be JSON-ready

    def test_treat_resource_bees_use_stability_upgrades(self):
        _, body = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "stability_upgrades": "4"})
        by_bee = {entry["bee"]: entry for entry in body["treat_resource_bees"]["bees_by_bee"]}
        self.assertEqual(by_bee["productivebees:imperial"]["bees_rounded"], 2)

    def test_honey_jelly_route_parameter(self):
        _, body = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "honey_jelly_route": "honey block"})
        self.assertEqual(body["honey_jelly_route"], "honey block")
        by_bee = {entry["bee"]: entry for entry in body["treat_resource_bees"]["bees_by_bee"]}
        self.assertNotIn("productivebees:imperial", by_bee)
        self.assertAlmostEqual(body["treat_resource_bees"]["bees_total"], 122.2928, places=3)

    def test_honey_jelly_route_defaults_to_imperial(self):
        _, body = dispatch("/api/build", BUILD_8_8_8_SOUL)
        self.assertEqual(body["honey_jelly_route"], "imperial")

    def test_unknown_honey_jelly_route(self):
        status, body = dispatch("/api/build", {**BUILD_8_8_8_SOUL, "honey_jelly_route": "beekeeping"})
        self.assertEqual(status, 400)
        self.assertIn("honey jelly route", body["error"])
    # endregion Build Payload

    # region Other Payloads
    def test_meta(self):
        status, body = dispatch("/api/meta", {})
        self.assertEqual(status, 200)
        self.assertEqual(body["default_total_blocks"], 24)
        self.assertEqual(body["centrifuge_free_blocks"], 18)

    def test_optimizer_filters_by_treat_and_limit(self):
        status, body = dispatch("/api/optimize", {"total_blocks": "6", "treat": "soul treat", "limit": "5"})
        self.assertEqual(status, 200)
        self.assertLessEqual(len(body["rows"]), 5)
        self.assertTrue(all(row["treat"] == "soul treat" for row in body["rows"]))

    def test_wax(self):
        status, body = dispatch("/api/wax", {"bees": "40", "overclockers": "8", "treaters": "8",
                                             "treat": "soul treat"})
        self.assertEqual(status, 200)
        self.assertAlmostEqual(body["wax_per_second"], 1440)

    def test_bee_production(self):
        status, body = dispatch("/api/bee-production", {"bee": "productivebees:copper", "bees": "40",
                                                        "overclockers": "8", "treaters": "8",
                                                        "treat": "soul treat"})
        self.assertEqual(status, 200)
        self.assertAlmostEqual(body["comb_blocks_per_second"], 4083.2)
    # endregion Other Payloads


if __name__ == "__main__":
    unittest.main()
