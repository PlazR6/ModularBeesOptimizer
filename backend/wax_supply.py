"""Gearbox wax needed to centrifuge the comb blocks that a number of bees produce."""

import math

from backend.build_model import BuildConfig
from backend.centrifuge_model import FREE_BLOCKS, centrifuge_stats
from backend.constants import BEES_PER_AVIARY, WAX_PER_WAX_BLOCK


def wax_requirement(bee_count, overclockers=0, treaters=0, treat="none", probabilistic=False,
                    gearboxes=FREE_BLOCKS, centrifuge_overclockers=0, centrifuge_multiblocks=1,
                    aviary_multiblocks=1):
    """
    Wax needed per second/hour to centrifuge the comb blocks of `aviary_multiblocks` aviary multiblocks,
    each holding `bee_count` bees, in `centrifuge_multiblocks` centrifuges, each with `gearboxes` gearboxes and `centrifuge_overclockers` overclockers.
    The centrifuges can only process so many blocks per second; any supply beyond that is not
    centrifuged and burns no wax. `centrifuges_needed` is the (rounded up) count that would keep up.
    """
    build = BuildConfig(bee_count / BEES_PER_AVIARY, overclockers, treaters, treat)
    centrifuge = centrifuge_stats(gearboxes, centrifuge_overclockers, probabilistic)

    comb_blocks_per_second = build.bps * aviary_multiblocks
    capacity = centrifuge["blocks_per_second"] * centrifuge_multiblocks
    processed = min(comb_blocks_per_second, capacity)
    wax_per_second = processed * centrifuge["wax_per_comb_block"]
    return {
        "bees_per_multiblock": bee_count,
        "aviary_multiblocks": aviary_multiblocks,
        "total_bees": bee_count * aviary_multiblocks,
        "comb_blocks_per_second": comb_blocks_per_second,
        "centrifuge_multiblocks": centrifuge_multiblocks,
        "capacity_blocks_per_second": capacity,
        "processed_blocks_per_second": processed,
        "loadout": "3 Stability + Omega" if probabilistic else "3 Speedier + Omega",
        "centrifuge": centrifuge,
        "centrifuges_needed": math.ceil(comb_blocks_per_second / centrifuge["blocks_per_second"]),
        "wax_per_second": wax_per_second,
        "wax_per_hour": wax_per_second * 3600,
        "wax_blocks_per_second": wax_per_second / WAX_PER_WAX_BLOCK,
        "wax_blocks_per_hour": wax_per_second * 3600 / WAX_PER_WAX_BLOCK,
    }
