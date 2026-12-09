"""
What a modular aviary build is, what it produces and what it burns through.

    bps = BPS_PER_AVIARY * aviaries * (1 + 1.25 * overclockers) * (1 + treaters * treat_boost)

Electrodes take damage every tick, and the damage grows with the number of bees.
Treaters eat once per hive cycle: each treater feeds one treat to every bee.
"""

import math
from dataclasses import dataclass

import pandas as pd

from backend.constants import (
    BEES_PER_AVIARY, BPS_PER_AVIARY, ELECTRODE_DURABILITY, HIVE_CYCLE_SECONDS, MATERIALS_PER_ELECTRODE,
    OVERCLOCKER_BOOST, TICKS_PER_SECOND, TREAT_BOOSTS,
)

# region Helpers
def bps_no_treaters(aviaries, overclockers):
    """Output per second of a build that has no treaters."""
    return BPS_PER_AVIARY * aviaries * (1 + OVERCLOCKER_BOOST * overclockers)

def bps_with_treaters(aviaries, overclockers, treaters, treat_boost):
    """Output per second of a build with `treaters` treaters using a treat worth `treat_boost` each."""
    return bps_no_treaters(aviaries, overclockers) * (1 + treaters * treat_boost)

def electrode_damage(bees):
    """Durability an electrode loses per tick when the build has `bees` bees."""
    return math.floor((bees / 15 + 1) * (1.03 ** bees))

def electrode_lifetime_seconds(aviaries):
    """How many seconds one electrode lasts in a build with this many aviaries."""
    bees = aviaries * BEES_PER_AVIARY
    return (ELECTRODE_DURABILITY / electrode_damage(bees)) / TICKS_PER_SECOND

def material_cost_per_second(overclockers, lifetime, multiblocks=1):
    """Materials/sec (a Series indexed by material) to keep every overclocker's electrode replaced."""
    materials_for_all_electrodes = pd.Series(MATERIALS_PER_ELECTRODE) * overclockers
    return materials_for_all_electrodes / lifetime * multiblocks

def hive_cycles_per_second(overclockers):
    """Hive cycles per second; overclockers shorten the cycle the same way they raise bps."""
    return (1 + OVERCLOCKER_BOOST * overclockers) / HIVE_CYCLE_SECONDS

def treat_consumption(aviaries, overclockers, treaters):
    """Treats/sec one build eats. Every hive cycle, each treater feeds one treat to every bee."""
    return treaters * aviaries * BEES_PER_AVIARY * hive_cycles_per_second(overclockers)
# endregion Helpers

# region Build Configuration
@dataclass(frozen=True)
class BuildConfig:
    """One multiblock configuration: how many of each block, which treat, and how many copies."""
    aviaries: int
    overclockers: int
    treaters: int = 0
    treat: str = "none"
    multiblocks: int = 1

    @property
    def treat_boost(self):
        return TREAT_BOOSTS[self.treat] if self.treaters else 0.0

    @property
    def bps(self):
        return bps_with_treaters(self.aviaries, self.overclockers, self.treaters, self.treat_boost)

    @property
    def materials_per_second(self):
        """Materials/sec (a Series) needed to keep every electrode of every multiblock replaced."""
        lifetime = electrode_lifetime_seconds(self.aviaries)
        return material_cost_per_second(self.overclockers, lifetime, self.multiblocks)

    @property
    def treats_per_second(self):
        """Treats/sec eaten by every multiblock together (0 when the build has no treat)."""
        if self.treat == "none":
            return 0.0
        return treat_consumption(self.aviaries, self.overclockers, self.treaters) * self.multiblocks
# endregion Build Configuration
