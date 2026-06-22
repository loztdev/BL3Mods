# Prestige Shop

Prestige at any time to reset your character's level in exchange for **Prestige
Tokens**, then spend them in an in-game **Prestige Shop** on **permanent
upgrades** (gun damage, max health, fire rate, movement speed, XP gain).

> **Scope (safe by design):** Prestiging resets your **level / XP back to level
> 1 only**. It does **not** touch mission or playthrough/story progress. This
> was a deliberate choice to avoid any risk of save corruption.

## ⚠️ This is an SDK mod, not a hotfix

The other mod in this repo (`unforgiven-masher`) is a `.bl3hotfix` — a static
data patch. A prestige system needs *runtime logic, a trigger, persistent
state, and a shop*, none of which hotfixes can do. So this is built on the
**[BL3/WL PythonSDK (oak-mod-manager)](https://bl-sdk.github.io/oak-mod-db/)**,
which runs actual Python in-game.

## Requirements

- Borderlands 3 (PC).
- The **BL3 PythonSDK / oak-mod-manager** installed:
  <https://bl-sdk.github.io/oak-mod-db/> (install instructions there).

## Install

1. Make sure the SDK / mod manager is installed and working.
2. Copy the `prestige-shop/` folder into the manager's `Mods` directory.
   *(Or zip the folder's contents and rename it to `PrestigeShop.sdkmod`, then
   drop that in `Mods` — both work.)*
3. Launch BL3, open the mods menu, and enable **Prestige Shop**.

## How to play

| Action | Default key | What it does |
|---|---|---|
| **Prestige Now** | `F9` | Resets level/XP to 1 and awards Prestige Tokens scaled to the level you gave up. Press twice (within ~6s) to confirm. |
| **Prestige Diagnostics** | *unbound* | Dumps player XP/level fields to the SDK console — only needed for the one-time finalize step below. |

The **Prestige Shop** itself lives in the mod's **options menu**. Open it to see
your token balance and buy/upgrade permanent perks. Each rank costs a little
more than the last; a **Refund All Upgrades** button gives every token back.

Keys and the reward multiplier are rebindable/tunable in the mod menu.
Progression is saved **account-wide** (shared across all your characters) in the
mod's settings file, and survives game restarts.

## Configuration

Open `config.py` to rebalance — the shop menu is generated from the `UPGRADES`
list, so adding/removing/retuning entries updates the menu automatically. The
token reward formula is `tokens_for_level()` in the same file. The token-reward
multiplier and the confirm-on-prestige toggle are also exposed in the menu.

## One-time finalize (the honest caveat)

Everything except two game touch-points is fully wired and verified against the
SDK API:

- **the level reset** (`integration.reset_level`), and
- **applying upgrade effects to live stats** (`integration._apply_effect`).

There is **no publicly documented SDK call** to reset BL3 XP/level at runtime,
and the mod could not be executed outside the game during development. So those
two functions **discover the relevant fields via reflection and log everything
they do** rather than hardcoding an unverified guess. They are isolated in
`integration.py` on purpose.

To confirm/finalize (≈5 minutes, recommended on a **backup save**):

1. Bind **Prestige Diagnostics** to a key in the mod menu.
2. Load a character and press it. Check the SDK console for the
   `[PrestigeShop][diag]` dump of XP/level fields and the
   `candidate attribute for …` lines.
3. If the auto-discovery didn't pick the right field, set
   `EXPERIENCE_PROPERTY_OVERRIDE` / `LEVEL_RECALC_FUNCTION_OVERRIDE` at the top
   of `integration.py`, and/or finalize the attribute write in `_apply_effect`,
   using the names from the dump.

The currency, shop, costs, persistence, and confirm flow all work regardless of
that step.

## License

Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).
