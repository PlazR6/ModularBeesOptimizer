import pandas as pd

from backend.build_model import bps_no_treaters, bps_with_treaters
from backend.constants import TOTAL_BLOCKS, TREAT_BOOSTS


class AviaryOptimizer:
    """
    Tries every way to split `total_blocks` into aviaries / overclockers / treaters
    and ranks them by bps.

    The max_* arguments cap how many of that block type are allowed
    (default: no cap beyond the total block count).
    `treat_boosts` is the {treat name: boost} table to try (default: TREAT_BOOSTS).
    """

    def __init__(
        self,
        total_blocks=TOTAL_BLOCKS,
        min_aviaries=1,
        max_aviaries=None,
        max_overclockers=None,
        max_treaters=None,
        treat_boosts=None,
    ):
        self.total_blocks = total_blocks
        self.min_aviaries = min_aviaries
        self.max_aviaries = max_aviaries if max_aviaries is not None else total_blocks
        self.max_overclockers = max_overclockers if max_overclockers is not None else total_blocks
        self.max_treaters = max_treaters if max_treaters is not None else total_blocks
        self.treat_boosts = treat_boosts if treat_boosts is not None else TREAT_BOOSTS

    def calculate(self):
        """
        Returns (all_results, best), where all_results is a DataFrame of every
        build sorted best-first and best is the top row as a dict.
        """
        rows = []

        for aviaries in range(self.min_aviaries, self.max_aviaries + 1):
            blocks_left = self.total_blocks - aviaries
            if blocks_left < 0:
                continue

            # every block that isn't an aviary is an overclocker or a treater
            for overclockers in range(min(blocks_left, self.max_overclockers) + 1):
                treaters = blocks_left - overclockers
                if treaters > self.max_treaters:
                    continue
                rows.extend(self._rows_for_split(aviaries, overclockers, treaters))

        results = pd.DataFrame(rows).sort_values("bps", ascending=False, ignore_index=True)
        return results, results.iloc[0].to_dict()

    def _rows_for_split(self, aviaries, overclockers, treaters):
        if treaters == 0 or not self.treat_boosts:
            # no treaters (or bitches), so the treat type doesn't matter
            return [self._row("none", 0.0, aviaries, overclockers, treaters,
                              bps_no_treaters(aviaries, overclockers))]
        return [
            self._row(treat_name, treat_boost, aviaries, overclockers, treaters,
                      bps_with_treaters(aviaries, overclockers, treaters, treat_boost))
            for treat_name, treat_boost in self.treat_boosts.items()
        ]

    @staticmethod
    def _row(treat, treat_boost, aviaries, overclockers, treaters, bps):
        return {
            "treat": treat,
            "treat_boost": treat_boost,
            "aviaries": aviaries,
            "overclockers": overclockers,
            "treaters": treaters,
            "bps": bps,
        }

