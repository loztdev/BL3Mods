"""The Prestige Shop menu and purchase logic.

The shop lives in the mod's options menu. It is generated from config.UPGRADES,
so editing the catalogue automatically updates the menu. Each upgrade is a
ButtonOption; pressing it buys the next rank if you can afford it. Labels are
refreshed in place after every purchase (and on menu rebuild).
"""

from __future__ import annotations

from mods_base import BoolOption, ButtonOption, GroupedOption, SliderOption

from .config import UPGRADES, Upgrade
from . import integration, state
from .notify import notify


# User-facing tunables (these show up in the menu and persist automatically).
reward_multiplier = SliderOption(
    "Token Reward Multiplier",
    1.0,
    0.25,
    5.0,
    0.25,
    is_integer=False,
    description="Scales how many Prestige Tokens you earn per prestige.",
)

require_confirm = BoolOption(
    "Require Confirmation",
    True,
    description="If on, you must press the prestige key twice to reset.",
)


# Keep references to generated buttons so we can relabel them after purchases.
_status_button: ButtonOption
_upgrade_buttons: dict[str, ButtonOption] = {}


def _upgrade_label(upgrade: Upgrade) -> str:
    rank = state.get_rank(upgrade.identifier)
    if rank >= upgrade.max_rank:
        return f"{upgrade.display_name}: MAX (rank {rank}/{upgrade.max_rank})"
    cost = upgrade.cost_for_rank(rank)
    return (
        f"{upgrade.display_name}: rank {rank}/{upgrade.max_rank} "
        f"- next +{upgrade.per_rank:.0%} for {cost} tokens"
    )


def _upgrade_description(upgrade: Upgrade) -> str:
    rank = state.get_rank(upgrade.identifier)
    total = upgrade.bonus_for_rank(rank)
    return f"{upgrade.description}\nCurrent total bonus: +{total:.0%}."


def _status_label() -> str:
    return (
        f"Tokens: {state.get_tokens()}  |  Prestiges: "
        f"{state.get_prestige_count()}  (press to refresh)"
    )


def refresh_labels() -> None:
    """Update every button's text to reflect current state."""
    if _status_button is not None:
        _status_button.display_name = _status_label()
    for upgrade in UPGRADES:
        button = _upgrade_buttons.get(upgrade.identifier)
        if button is not None:
            button.display_name = _upgrade_label(upgrade)
            button.description = _upgrade_description(upgrade)


def _buy(upgrade: Upgrade) -> None:
    rank = state.get_rank(upgrade.identifier)
    if rank >= upgrade.max_rank:
        notify("Prestige Shop", f"{upgrade.display_name} is already maxed.")
        return
    cost = upgrade.cost_for_rank(rank)
    if not state.spend_tokens(cost):
        notify(
            "Prestige Shop",
            f"Not enough tokens for {upgrade.display_name} "
            f"({cost} needed, {state.get_tokens()} held).",
        )
        return
    state.set_rank(upgrade.identifier, rank + 1)
    integration.apply_all_upgrades()
    refresh_labels()
    notify(
        "Prestige Shop",
        f"{upgrade.display_name} -> rank {rank + 1}. "
        f"{state.get_tokens()} tokens left.",
    )


def _refund_all() -> None:
    refunded = state.reset_all_upgrades()
    integration.apply_all_upgrades()
    refresh_labels()
    notify("Prestige Shop", f"Refunded all upgrades (+{refunded} tokens).")


def build_options() -> list:
    """Build the full shop option tree for build_mod()."""
    global _status_button

    _status_button = ButtonOption(
        "Tokens: 0",
        on_press=lambda _b: (refresh_labels(), notify("Prestige Shop", _status_label())),
        description="Your current Prestige Token balance and prestige count.",
    )

    upgrade_buttons: list = []
    for upgrade in UPGRADES:
        button = ButtonOption(
            _upgrade_label(upgrade),
            on_press=lambda _b, u=upgrade: _buy(u),
            description=_upgrade_description(upgrade),
        )
        _upgrade_buttons[upgrade.identifier] = button
        upgrade_buttons.append(button)

    refund_button = ButtonOption(
        "Refund All Upgrades",
        on_press=lambda _b: _refund_all(),
        description="Reset every upgrade to rank 0 and refund the tokens spent.",
    )

    shop_group = GroupedOption(
        "Prestige Shop",
        [_status_button, *upgrade_buttons, refund_button],
    )

    settings_group = GroupedOption(
        "Prestige Settings",
        [reward_multiplier, require_confirm],
    )

    # GroupedOption is ignored by build_mod() auto-discovery, so these must be
    # passed explicitly via the options= argument (see __init__.py).
    return [shop_group, settings_group]
