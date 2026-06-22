"""Static configuration for the Prestige Shop mod.

Everything in here is plain data: the upgrade catalogue, the cost curve, and a
few tunables. None of it touches the game, so it is safe to edit by hand if you
want to rebalance the mod.
"""

from __future__ import annotations

from dataclasses import dataclass


# --------------------------------------------------------------------------- #
# General tunables
# --------------------------------------------------------------------------- #

#: Default key for the "Prestige now" action. Rebindable in the mod menu.
PRESTIGE_KEY = "F9"

#: Default key for the diagnostics dump (unbound by default - set it in the
#: keybinds menu if you need to confirm the level-reset integration in-game).
DIAGNOSTICS_KEY = None

#: How long (seconds) the second confirmation press is accepted for.
CONFIRM_WINDOW = 6.0

#: BL3's hard level cap. Used purely to scale the token reward.
MAX_LEVEL = 72


# --------------------------------------------------------------------------- #
# Upgrade catalogue
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Upgrade:
    """A single permanent, rank-able upgrade sold in the shop."""

    identifier: str
    display_name: str
    description: str
    #: Fractional bonus granted *per rank* (0.05 == +5% per rank).
    per_rank: float
    max_rank: int
    #: Cost of the first rank, in Prestige Tokens.
    base_cost: int
    #: How much each subsequent rank costs more than the last.
    cost_step: int
    #: Logical effect bucket - consumed by integration.apply_all_upgrades().
    effect: str

    def cost_for_rank(self, current_rank: int) -> int:
        """Token cost to buy the rank *after* ``current_rank``."""
        return self.base_cost + self.cost_step * current_rank

    def bonus_for_rank(self, rank: int) -> float:
        """Total fractional bonus once ``rank`` ranks are owned."""
        return self.per_rank * rank


#: The shop catalogue. Add/remove entries freely - the shop UI is generated
#: from this list, so the menu updates automatically.
UPGRADES: tuple[Upgrade, ...] = (
    Upgrade(
        identifier="gun_damage",
        display_name="Gun Damage",
        description="Permanent bonus to all gun damage.",
        per_rank=0.05,
        max_rank=20,
        base_cost=1,
        cost_step=1,
        effect="gun_damage",
    ),
    Upgrade(
        identifier="max_health",
        display_name="Max Health",
        description="Permanent bonus to maximum health.",
        per_rank=0.08,
        max_rank=15,
        base_cost=1,
        cost_step=1,
        effect="max_health",
    ),
    Upgrade(
        identifier="fire_rate",
        display_name="Fire Rate",
        description="Permanent bonus to weapon fire rate.",
        per_rank=0.04,
        max_rank=15,
        base_cost=2,
        cost_step=1,
        effect="fire_rate",
    ),
    Upgrade(
        identifier="move_speed",
        display_name="Movement Speed",
        description="Permanent bonus to movement speed.",
        per_rank=0.03,
        max_rank=10,
        base_cost=2,
        cost_step=1,
        effect="move_speed",
    ),
    Upgrade(
        identifier="xp_gain",
        display_name="XP Gain",
        description="Earn experience faster, so re-leveling after a "
        "prestige is quicker.",
        per_rank=0.10,
        max_rank=10,
        base_cost=3,
        cost_step=2,
        effect="xp_gain",
    ),
)


#: Map identifier -> Upgrade for quick lookups.
UPGRADES_BY_ID: dict[str, Upgrade] = {u.identifier: u for u in UPGRADES}


def tokens_for_level(level: int, multiplier: float) -> int:
    """How many Prestige Tokens prestiging at ``level`` awards.

    Scales with the level you are giving up, so prestiging later is worth more.
    A flat +5 bonus is added for reaching the level cap. ``multiplier`` is the
    user-facing reward slider (1.0 == default).
    """
    level = max(1, int(level))
    base = level // 4
    if level >= MAX_LEVEL:
        base += 5
    return max(1, int(round(base * multiplier)))
