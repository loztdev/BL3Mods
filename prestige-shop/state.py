"""Persistent state for the Prestige Shop.

Progression is stored account-wide (one balance + one set of upgrade ranks,
shared across all of your characters) using ``mods_base``'s ``HiddenOption``.
HiddenOptions never appear in the menu and persist to the mod's settings JSON
on disk, surviving game restarts.

Why account-wide and not per-character? It is the only approach that needs no
unverified game internals, so the persistence layer is rock solid. Per-character
balances would be a natural v2 using the ``save_options`` library.
"""

from __future__ import annotations

from mods_base import HiddenOption

from .config import UPGRADES_BY_ID

# Prestige Token balance. HiddenOption stores any JSON-encodable value and
# exposes .save() to flush the mod's settings file immediately.
_tokens = HiddenOption[int]("tokens", 0)

# Number of times the player has prestiged (cosmetic / bragging rights).
_prestige_count = HiddenOption[int]("prestige_count", 0)

# Mapping of upgrade identifier -> ranks owned.
_ranks = HiddenOption[dict]("upgrade_ranks", {})


def _save() -> None:
    """Flush every option to disk. Any one HiddenOption.save() writes the whole
    mod settings file, but we call on the balance for clarity."""
    _tokens.save()


# --------------------------------------------------------------------------- #
# Tokens
# --------------------------------------------------------------------------- #


def get_tokens() -> int:
    return int(_tokens.value)


def add_tokens(amount: int) -> int:
    _tokens.value = get_tokens() + int(amount)
    _save()
    return get_tokens()


def spend_tokens(amount: int) -> bool:
    """Deduct ``amount`` tokens. Returns False (and changes nothing) if the
    player cannot afford it."""
    if get_tokens() < amount:
        return False
    _tokens.value = get_tokens() - int(amount)
    _save()
    return True


# --------------------------------------------------------------------------- #
# Prestige count
# --------------------------------------------------------------------------- #


def get_prestige_count() -> int:
    return int(_prestige_count.value)


def increment_prestige_count() -> int:
    _prestige_count.value = get_prestige_count() + 1
    _save()
    return get_prestige_count()


# --------------------------------------------------------------------------- #
# Upgrade ranks
# --------------------------------------------------------------------------- #


def get_rank(upgrade_id: str) -> int:
    return int(_ranks.value.get(upgrade_id, 0))


def set_rank(upgrade_id: str, rank: int) -> None:
    # Copy-on-write so the change is unambiguous and definitely re-serialized.
    new_ranks = dict(_ranks.value)
    new_ranks[upgrade_id] = int(rank)
    _ranks.value = new_ranks
    _save()


def all_ranks() -> dict[str, int]:
    """All owned ranks, keyed by upgrade id, restricted to known upgrades."""
    return {
        uid: get_rank(uid) for uid in UPGRADES_BY_ID if get_rank(uid) > 0
    }


def reset_all_upgrades() -> int:
    """Refund every owned rank and return the number of tokens returned."""
    refunded = 0
    for uid, rank in list(all_ranks().items()):
        upgrade = UPGRADES_BY_ID[uid]
        for owned in range(rank):
            refunded += upgrade.cost_for_rank(owned)
    _ranks.value = {}
    add_tokens(refunded)  # add_tokens already saves
    return refunded


def options() -> list[HiddenOption]:
    """The HiddenOptions to hand to build_mod so they get registered/loaded."""
    return [_tokens, _prestige_count, _ranks]
