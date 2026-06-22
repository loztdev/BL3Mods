"""Prestige Shop - prestige at any time to reset your level for Prestige Tokens,
then spend them on permanent upgrades.

Scope (deliberately safe): prestiging resets your character's level/XP back to
level 1 ONLY. It never touches mission or playthrough progress.

This file wires the mod together. The interesting logic lives in:
  - config.py       upgrade catalogue + tunables
  - state.py        persistent tokens / ranks (account-wide)
  - shop.py         the shop menu + purchase logic
  - integration.py  the only code that touches BL3 internals (reset + effects)
  - notify.py       on-screen messages
"""

from __future__ import annotations

import time

from mods_base import build_mod, keybind
from unrealsdk import logging

from .config import PRESTIGE_KEY, DIAGNOSTICS_KEY, CONFIRM_WINDOW, tokens_for_level
from . import integration, shop, state
from .notify import notify

__version__ = "1.0.0"

# Timestamp of the last prestige key press, for the two-press confirm flow.
_pending_confirm_at: float = 0.0


@keybind("Prestige Now", key=PRESTIGE_KEY)
def prestige_now() -> None:
    """Reset the active character's level for Prestige Tokens."""
    global _pending_confirm_at

    level = integration.read_level()
    reward = tokens_for_level(level, shop.reward_multiplier.value)

    if shop.require_confirm.value:
        now = time.time()
        if now - _pending_confirm_at > CONFIRM_WINDOW:
            _pending_confirm_at = now
            notify(
                "Prestige?",
                f"Level {level} -> +{reward} tokens. Press again to confirm.",
                duration=CONFIRM_WINDOW,
            )
            return
        # Second press within the window - fall through and do it.
        _pending_confirm_at = 0.0

    if not integration.reset_level():
        notify(
            "Prestige Failed",
            "Could not reset level. See SDK console / run Diagnostics.",
        )
        return

    new_balance = state.add_tokens(reward)
    count = state.increment_prestige_count()
    # Re-apply permanent upgrades, since the reset re-initialized the character.
    integration.apply_all_upgrades()
    shop.refresh_labels()
    notify(
        "Prestige!",
        f"Prestige #{count}. +{reward} tokens (total {new_balance}). "
        f"Spend them in the Prestige Shop menu.",
        duration=5.0,
    )


@keybind("Prestige Diagnostics", key=DIAGNOSTICS_KEY, is_hidden=False)
def prestige_diagnostics() -> None:
    """Dump player XP/level fields to the SDK console (for finalizing the
    integration). Unbound by default - assign a key in the menu if needed."""
    integration.dump_player_state()


def _on_enable() -> None:
    """Runs when the mod is enabled (including on game launch). Re-applies any
    purchased upgrades so they persist across restarts."""
    logging.info(
        f"[PrestigeShop] Enabled. Tokens: {state.get_tokens()}, "
        f"prestiges: {state.get_prestige_count()}."
    )
    shop.refresh_labels()
    integration.apply_all_upgrades()


# GroupedOptions (the shop) and HiddenOptions (the saved state) are not picked
# up by auto-discovery, so pass everything explicitly.
mod = build_mod(
    name="Prestige Shop",
    author="loztdev",
    version=__version__,
    description=(
        "Prestige at any time to reset your level in exchange for Prestige "
        "Tokens, then spend them in the Prestige Shop on permanent upgrades. "
        "Level/XP reset only - mission and playthrough progress are untouched."
    ),
    options=[*shop.build_options(), *state.options()],
    on_enable=_on_enable,
)
