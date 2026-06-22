# BL3Mods

A series of mods for Borderlands 3.

## Unforgiven-Masher

Lets the **Unforgiven** legendary Jakobs pistol spawn with the **Masher grip** (`Grip_04`, +4 pellets per shot) and Masher barrel accessories, so you can get true Masher rolls while keeping the Unforgiven's unique barrel and card effects.

**File:** `unforgiven-masher/Unforgiven-Masher.bl3hotfix`

**How to use:** Load with [OpenHotfixLoader](https://github.com/BLCM/OpenHotfixLoader), [BLCMM](https://github.com/BLCM/BLCMods), or another BL3 hotfix mod manager.

## Prestige Shop

Prestige at any time to reset your character's **level/XP** in exchange for **Prestige Tokens**, then spend them in an in-game **Prestige Shop** on **permanent upgrades** (gun damage, max health, fire rate, movement speed, XP gain). Level reset only — mission/playthrough progress is untouched.

Unlike the hotfix above, a prestige system needs runtime logic, persistent state, and a shop UI, so this is a **PythonSDK mod** rather than a hotfix.

**Folder:** `prestige-shop/`

**How to use:** Requires the [BL3 PythonSDK / oak-mod-manager](https://bl-sdk.github.io/oak-mod-db/). See [`prestige-shop/README.md`](prestige-shop/README.md) for install and setup.
