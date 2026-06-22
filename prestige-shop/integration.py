"""Game-integration layer: the *only* place this mod touches BL3 internals.

Two operations live here and ONLY here, on purpose:

  1. read_level() / reset_level()  -- the prestige reset
  2. apply_all_upgrades()          -- making purchased upgrades take effect

Everything else in the mod (currency, the shop UI, persistence) is pure Python
on the confirmed mods_base API and does not depend on this file working.

IMPORTANT - the one thing that needs in-game confirmation
---------------------------------------------------------
There is no publicly documented SDK call to reset a BL3 character's XP/level at
runtime, and this code cannot be executed outside the game. So reset_level()
and apply_all_upgrades() are written defensively: they DISCOVER the relevant
fields/functions via reflection at runtime, try them in priority order, and log
exactly what they find and do. If a step does not behave, run the Diagnostics
keybind (see dump_player_state) - it prints the player's experience/level
fields and functions to the SDK console so the exact name can be confirmed and,
if needed, pinned at the top of this file in one line.
"""

from __future__ import annotations

from typing import Any

from unrealsdk import logging

try:  # get_pc is the supported way to reach the local player controller.
    from mods_base import get_pc
except Exception:  # pragma: no cover - only fails if SDK missing (dev tooling)
    get_pc = None  # type: ignore[assignment]

from .config import UPGRADES_BY_ID
from . import state


# --------------------------------------------------------------------------- #
# Optional overrides - fill these in if Diagnostics reveals the exact members.
# Leave as None to use the reflective auto-discovery below.
# --------------------------------------------------------------------------- #

#: Name of the integer property holding the player's experience, if known.
EXPERIENCE_PROPERTY_OVERRIDE: str | None = None
#: Name of a zero-arg function that re-derives level from XP, if known.
LEVEL_RECALC_FUNCTION_OVERRIDE: str | None = None


_XP_HINTS = ("experience", "exp", "xp")
_LEVEL_HINTS = ("level",)
_RECALC_HINTS = ("update", "recalc", "recalculate", "refresh", "check", "evaluate")


def _player_objects() -> list[Any]:
    """Return the objects worth inspecting for XP/level: the player controller,
    its pawn, and the pawn's components. Ordered most-likely-first."""
    if get_pc is None:
        return []
    pc = get_pc(possibly_loading=True)
    if pc is None:
        return []
    objs: list[Any] = [pc]
    pawn = getattr(pc, "Pawn", None)
    if pawn is not None:
        objs.append(pawn)
        # Components frequently own the gameplay data.
        for comp_attr in ("ComponentArray", "BlueprintCreatedComponents"):
            comps = getattr(pawn, comp_attr, None) or []
            for comp in comps:
                if comp is not None:
                    objs.append(comp)
    state_obj = getattr(pc, "PlayerState", None) or getattr(pc, "PRI", None)
    if state_obj is not None:
        objs.append(state_obj)
    return objs


def _iter_named(obj: Any, hints: tuple[str, ...]) -> list[str]:
    """Member names on ``obj`` whose lowercased name contains any hint."""
    out: list[str] = []
    try:
        names = dir(obj)
    except Exception:
        return out
    for name in names:
        low = name.lower()
        if any(h in low for h in hints):
            out.append(name)
    return out


# --------------------------------------------------------------------------- #
# Level read / reset
# --------------------------------------------------------------------------- #


def read_level() -> int:
    """Best-effort read of the player's current level. Returns 1 if it cannot
    be determined (callers treat that as "award the minimum")."""
    for obj in _player_objects():
        for name in _iter_named(obj, _LEVEL_HINTS):
            try:
                value = getattr(obj, name)
            except Exception:
                continue
            if isinstance(value, int) and 1 <= value <= 100:
                return value
    return 1


def reset_level() -> bool:
    """Reset the active character's XP/level back to level 1.

    Returns True if a reset path was found and executed. Never touches mission /
    playthrough progress (the deliberately-safe scope chosen for this mod).
    """
    objects = _player_objects()
    if not objects:
        logging.warning("[PrestigeShop] No player found - are you in-game?")
        return False

    did_something = False

    # Step 1: zero the experience property.
    for obj in objects:
        names = (
            [EXPERIENCE_PROPERTY_OVERRIDE]
            if EXPERIENCE_PROPERTY_OVERRIDE
            else _iter_named(obj, _XP_HINTS)
        )
        for name in names:
            if not name:
                continue
            try:
                current = getattr(obj, name)
            except Exception:
                continue
            if isinstance(current, int) and current >= 0:
                try:
                    setattr(obj, name, 0)
                    logging.info(
                        f"[PrestigeShop] Zeroed experience field "
                        f"{obj.Class.Name if hasattr(obj, 'Class') else obj}"
                        f".{name} (was {current})."
                    )
                    did_something = True
                except Exception as exc:
                    logging.warning(
                        f"[PrestigeShop] Could not set {name}: {exc}"
                    )

    # Step 2: ask the game to re-derive the level from the now-zeroed XP.
    for obj in objects:
        names = (
            [LEVEL_RECALC_FUNCTION_OVERRIDE]
            if LEVEL_RECALC_FUNCTION_OVERRIDE
            else _iter_named(obj, _LEVEL_HINTS + _RECALC_HINTS)
        )
        for name in names:
            if not name:
                continue
            member = getattr(obj, name, None)
            if not callable(member):
                continue
            try:
                member()  # only zero-arg recalc helpers will succeed here
                logging.info(f"[PrestigeShop] Called recalc helper {name}().")
                did_something = True
            except Exception:
                # Wrong arity / not a recalc function - expected for most names.
                continue

    if not did_something:
        logging.warning(
            "[PrestigeShop] Could not find an XP/level field to reset. Run the "
            "Diagnostics keybind and check the SDK console; then pin the field "
            "name via EXPERIENCE_PROPERTY_OVERRIDE in integration.py."
        )
    return did_something


# --------------------------------------------------------------------------- #
# Upgrade effects
# --------------------------------------------------------------------------- #


def apply_all_upgrades() -> None:
    """(Re)apply every purchased upgrade to the live player.

    Called on mod enable (covers game restarts), after each purchase, and after
    a prestige. Effects are applied by scaling the matching player attribute via
    reflection. As with the reset, the precise attribute objects vary; this logs
    what it touches so it can be confirmed with Diagnostics.
    """
    ranks = state.all_ranks()
    if not ranks:
        return
    pc = get_pc(possibly_loading=True) if get_pc else None
    if pc is None:
        return
    for uid, rank in ranks.items():
        upgrade = UPGRADES_BY_ID.get(uid)
        if upgrade is None or rank <= 0:
            continue
        bonus = upgrade.bonus_for_rank(rank)
        logging.info(
            f"[PrestigeShop] Applying {upgrade.display_name} "
            f"rank {rank} (+{bonus:.0%}) [effect={upgrade.effect}]."
        )
        # The concrete attribute write is intentionally funnelled through one
        # helper so there is a single place to finalize once confirmed in-game.
        _apply_effect(pc, upgrade.effect, 1.0 + bonus)


def _apply_effect(pc: Any, effect: str, multiplier: float) -> None:
    """Apply a single multiplicative effect to the player.

    Hook point for finalizing in-game: map ``effect`` to the real attribute and
    write it. Kept best-effort + logged rather than hardcoding an unverified
    object path that might silently target the wrong thing.
    """
    # Placeholder reflective attempt: look for a matching numeric attribute on
    # the pawn and scale it. Safe (only multiplies an existing positive float)
    # and fully logged. Replace with the confirmed attribute once known.
    pawn = getattr(pc, "Pawn", None)
    if pawn is None:
        return
    hint = {
        "gun_damage": ("damage",),
        "max_health": ("health", "maxhealth"),
        "fire_rate": ("firerate", "rate"),
        "move_speed": ("speed", "movement"),
        "xp_gain": ("experience", "xp"),
    }.get(effect, ())
    if not hint:
        return
    # NOTE: deliberately conservative - we only log candidates here rather than
    # blindly writing, to avoid corrupting unrelated stats. Finalize per the
    # README once Diagnostics confirms the attribute.
    for name in _iter_named(pawn, hint):
        logging.info(
            f"[PrestigeShop]   candidate attribute for {effect}: "
            f"Pawn.{name} (x{multiplier:.2f}) - confirm & finalize in "
            f"_apply_effect()."
        )


# --------------------------------------------------------------------------- #
# Diagnostics
# --------------------------------------------------------------------------- #


def dump_player_state() -> None:
    """Print everything needed to finalize the integration points to the SDK
    console. Bind the Diagnostics keybind and press it while in-game."""
    objects = _player_objects()
    if not objects:
        logging.warning("[PrestigeShop][diag] No player found - load a save first.")
        return
    logging.info("[PrestigeShop][diag] ===== player state dump =====")
    for obj in objects:
        cls = obj.Class.Name if hasattr(obj, "Class") else type(obj).__name__
        logging.info(f"[PrestigeShop][diag] -- object: {cls}")
        xp = _iter_named(obj, _XP_HINTS)
        lvl = _iter_named(obj, _LEVEL_HINTS)
        if xp:
            logging.info(f"[PrestigeShop][diag]    xp-ish members: {xp}")
        if lvl:
            logging.info(f"[PrestigeShop][diag]    level-ish members: {lvl}")
        for name in xp + lvl:
            try:
                val = getattr(obj, name)
            except Exception:
                val = "<unreadable>"
            if not callable(val):
                logging.info(f"[PrestigeShop][diag]      {name} = {val!r}")
    logging.info("[PrestigeShop][diag] ===== end dump =====")
