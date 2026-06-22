"""Thin wrapper around the SDK's on-screen notification helper.

``show_hud_message`` lives in the ``ui_utils`` library bundled with the mod
manager. We import it defensively so the rest of the mod still loads (and logs)
even on an install that lacks ui_utils.
"""

from __future__ import annotations

from unrealsdk import logging

try:
    from ui_utils import show_hud_message  # type: ignore
except Exception:  # pragma: no cover
    show_hud_message = None  # type: ignore[assignment]


def notify(title: str, message: str, duration: float = 3.0) -> None:
    """Show a HUD toast if possible; always mirror to the SDK console."""
    logging.info(f"[PrestigeShop] {title}: {message}")
    if show_hud_message is not None:
        try:
            show_hud_message(title, message, duration)
        except Exception as exc:  # pragma: no cover
            logging.warning(f"[PrestigeShop] HUD message failed: {exc}")
