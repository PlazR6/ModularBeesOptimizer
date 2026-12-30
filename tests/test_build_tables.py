"""The material.csv and treater_combinations.csv tables (built in memory, nothing is written)."""

import unittest

from backend.build_tables import build_no_treater_table, build_treater_table


class TestBuildTables(unittest.TestCase):

    # region No Treater Table
    def test_no_treater_table_has_one_row_per_overclocker_count(self):
        self.assertEqual(len(build_no_treater_table()), 23)

    def test_no_treater_row(self):
        # 8 overclockers, 16 aviaries: 1.6 * 16 * 11; 80 bees -> 67 damage/tick
        row = next(row for row in build_no_treater_table() if row["overclockers"] == 8)
        self.assertAlmostEqual(row["bps"], 281.6)
        self.assertAlmostEqual(row["lifetime (s)"], round(30000 / 67 / 20, 2))
    # endregion No Treater Table

    # region Treater Table
    def test_treater_table_covers_every_split(self):
        # overclockers 1..22, treaters 0..(23 - overclockers): 23 + 22 + ... + 2
        self.assertEqual(len(build_treater_table()), 275)

    def test_8_8_8_row(self):
        row = next(row for row in build_treater_table() if row["overclockers"] == row["treaters"] == 8)
        self.assertAlmostEqual(row["bps (none)"], 140.8)
        self.assertAlmostEqual(row["bps (soul treat)"], 4083.2)
        self.assertAlmostEqual(row["electrodes/sec"], 0.06)
        self.assertAlmostEqual(row["gold"], 8.27)
    # endregion Treater Table


if __name__ == "__main__":
    unittest.main()
