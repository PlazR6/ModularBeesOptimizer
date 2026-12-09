"""
How fast a heated Modular Centrifuge processes comb blocks and how much gearbox wax it burns.

The centrifuge is the layout from CLAUDE.md: core, ME import hatch, ME export hatch and heater, with
the other 18 blocks split between gearboxes and overclockers. It carries 1 Omega Productivity upgrade
plus 3 Speedier upgrades (guaranteed combs) or 3 Stability upgrades (probability-based combs).
"""

import math

from backend.constants import (
    CENTRIFUGE_BASE_TICKS, CENTRIFUGE_CORE_INPUT_SLOTS, CENTRIFUGE_FIXED_BLOCKS, CENTRIFUGE_HEATER_SPEED,
    CENTRIFUGE_MULTIBLOCK_SIZE, CENTRIFUGE_OMEGA_PARALLEL, CENTRIFUGE_OVERCLOCKER_SPEED,
    CENTRIFUGE_SPEED_UPGRADE_BONUS, GEARBOX_BOOST, GEARBOX_WAX_PER_BATCH, ME_HATCH_SLOTS, ME_SLOT_CAPACITY,
    STACK_SIZE, TICKS_PER_SECOND,
)

FREE_BLOCKS = CENTRIFUGE_MULTIBLOCK_SIZE - CENTRIFUGE_FIXED_BLOCKS
SPEEDIER_UPGRADES_FOR_GUARANTEED_COMBS = 3   # each counts as 2 Speed upgrades


def _java_round(value):
    """java.lang.Math.round: floor(x + 0.5); Python's round() is banker's rounding."""
    return math.floor(value + 0.5)


def centrifuge_stats(gearboxes, overclockers, probabilistic):
    """
    Throughput and wax use of one centrifuge with `gearboxes` gearboxes and `overclockers` overclockers
    (together at most FREE_BLOCKS; unused blocks stay empty). `probabilistic` picks the Stability
    loadout instead of the Speedier one.
    """
    if gearboxes < 0 or overclockers < 0 or gearboxes + overclockers > FREE_BLOCKS:
        raise ValueError(f"gearboxes + overclockers must be at most {FREE_BLOCKS} "
                         f"(got {gearboxes} + {overclockers} = {gearboxes + overclockers})")

    speed_upgrades = 0 if probabilistic else 2 * SPEEDIER_UPGRADES_FOR_GUARANTEED_COMBS
    speed_bonus = CENTRIFUGE_SPEED_UPGRADE_BONUS * speed_upgrades
    upgrade_speed = 1.0 / (1.0 - speed_bonus) if speed_bonus < 1.0 else 2.0 * CENTRIFUGE_BASE_TICKS
    machine_speed = CENTRIFUGE_HEATER_SPEED + overclockers * CENTRIFUGE_OVERCLOCKER_SPEED

    batch_size = _java_round(CENTRIFUGE_OMEGA_PARALLEL * (1.0 + GEARBOX_BOOST * gearboxes))
    input_pool = (CENTRIFUGE_CORE_INPUT_SLOTS * STACK_SIZE) + ME_HATCH_SLOTS * ME_SLOT_CAPACITY
    blocks_per_batch = min(batch_size, input_pool)
    ticks_per_batch = max(1, math.ceil(CENTRIFUGE_BASE_TICKS / (upgrade_speed * machine_speed) - 1e-9))

    return {
        "gearboxes": gearboxes,
        "overclockers": overclockers,
        "blocks_per_batch": blocks_per_batch,
        "ticks_per_batch": ticks_per_batch,
        "blocks_per_second": blocks_per_batch / ticks_per_batch * TICKS_PER_SECOND,
        "wax_per_comb_block": gearboxes * GEARBOX_WAX_PER_BATCH / blocks_per_batch,
    }
