#!/usr/bin/env python3
"""Generate Loot-Bonus-Trees.bl3hotfix from skill definitions."""

LUCK_ATTR = (
    "/Game/GameData/Loot/RarityWeighting/"
    "Att_LocalRarityWeightLevelBias.Att_LocalRarityWeightLevelBias"
)

HEADER = """### Name: Loot-Bonus-Trees
### Version: 1.0.0
### Author: Cursor Agent
### Categories: skill-system, char-siren, char-beastmaster, char-gunner, char-operative
###
### License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
### License URL: https://creativecommons.org/licenses/by-sa/4.0/
###
###
### Gives every Vault Hunter a full skill tree focused on loot bonuses.
### Each character gets Luck (item rarity) bonuses on every passive in one tree:
###   Amara  - Brawl (green)
###   FL4K   - Hunter (green)
###   Moze   - Demolition Woman (blue)
###   Zane   - Gadgeteer (orange)
###
### Luck increases the rarity of dropped gear, similar to Loaded Dice / artifact luck.
### Respec or reload your character after enabling the mod to refresh skill cards.
###

"""

# (tree header, skills)
# Each skill: base_path (without StatusEffect/Passive file), passive_class, status_class,
#             per_grade luck bias, description, optional passive_prefix (Passive vs PassiveSkill)
TREES = [
    (
        "Zane - Gadgeteer (orange / BarrierTree)",
        [
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/Chancer",
                "PassiveSkill_Operative_Chancer",
                "StatusEffect_Operative_Chancer",
                0.08,
                "While Zane's magazine is empty, he gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/PlayingDirty",
                "PassiveSkill_Operative_PlayingDirty",
                "StatusEffect_Operative_PlayingDirty",
                0.05,
                "Zane gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/ConfidentCompetence",
                "PassiveSkill_Operative_ConfidentCompetence",
                "StatusEffect_Operative_ConfidentCompetence",
                0.04,
                "While Zane's shields are active, he gains increased [skillbold]Loot Luck[/skillbold] based on how full his shields are.",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/CoolerHeads",
                "PassiveSkill_Operative_CoolerHeads",
                "StatusEffect_Operative_CoolerHeads",
                0.04,
                "Zane gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/Refreshment",
                "PassiveSkill_Operative_Refreshment",
                "StatusEffect_Operative_Refreshment",
                0.04,
                "[skillbold]Kill Skill.[/skillbold] After killing an enemy, Zane gains increased [skillbold]Loot Luck[/skillbold] for a few seconds.",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/ExtraParts",
                "PassiveSkill_Operative_ExtraParts",
                "StatusEffect_Operative_ExtraParts_DA",
                0.04,
                "Zane gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/CalmCoolCollected",
                "PassiveSkill_Operative_CalmCoolCollected",
                "StatusEffect_Operative_CalmCoolCollected",
                0.04,
                "Zane gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/NervesOfSteel",
                "PassiveSkill_Operative_NervesOfSteel",
                "StatusEffect_Operative_NervesOfSteel",
                0.04,
                "The longer Zane's shield has been full, the greater his [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/NotOrdinaryOrdnance",
                "PassiveSkill_Operative_NotOrdinaryOrdnance",
                "StatusEffect_Operative_NotOrdinaryOrdnance",
                0.04,
                "[skillbold]Kill Skill.[/skillbold] Whenever Zane kills an enemy, he gains increased [skillbold]Loot Luck[/skillbold] for a few seconds.",
            ),
            (
                "/Game/PlayerCharacters/Operative/_Shared/_Design/Passives/BarrierTree/SelfModulatingShields",
                "PassiveSkill_Operative_SelfModulatingShields",
                "StatusEffect_Operative_SelfModulatingShields",
                0.04,
                "Zane gains increased [skillbold]Loot Luck[/skillbold].",
            ),
        ],
    ),
    (
        "Amara - Brawl (green / BrawlTree)",
        [
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/FindYourCenter",
                "PassiveSkill_Siren_FindYourCenter",
                "StatusEffect_Siren_FindYourCenter",
                0.05,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/Mindfulness",
                "PassiveSkill_Siren_Mindfulness",
                "StatusEffect_Siren_Mindfulness",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/Samsara",
                "PassiveSkill_Siren_Samsara",
                "StatusEffect_Siren_Samsara",
                0.04,
                "[skillbold]Kill Skill.[/skillbold] After killing an enemy, Amara gains increased [skillbold]Loot Luck[/skillbold]. This effect stacks.",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/BareKnuckle",
                "PassiveSkill_Siren_BareKnuckle",
                "StatusEffect_Siren_BareKnuckle_DA",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold] for each active [skillbold]Rush[/skillbold] stack.",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/PersonalSpace",
                "PassiveSkill_Siren_PersonalSpace",
                "StatusEffect_Siren_PersonalSpace",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/ArmsDeal",
                "PassiveSkill_Siren_ArmsDeal",
                "StatusEffect_Siren_ArmsDeal",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/OneWithNature",
                "PassiveSkill_Siren_OneWithNature",
                "StatusEffect_Siren_OneWithNature",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/DoUntoOthers",
                "PassiveSkill_Siren_DoUntoOthers",
                "StatusEffect_Siren_DoUntoOthers",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/GuardianAngel",
                "PassiveSkill_Siren_GuardianAngel",
                "StatusEffect_Siren_GuardianAngel",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/SirenBrawler/_Shared/_Design/Passives/BrawlTree/Overrun",
                "PassiveSkill_Siren_Overrun",
                "StatusEffect_Siren_Overrun",
                0.04,
                "Amara gains increased [skillbold]Loot Luck[/skillbold].",
            ),
        ],
    ),
    (
        "FL4K - Hunter (green / HitAndRun)",
        [
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun2",
                "Passive_Beastmaster_HitAndRun_2",
                "StatusEffect_Beastmaster_HitAndRun_2",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun3",
                "Passive_Beastmaster_HitAndRun_3",
                "StatusEffect_Beastmaster_HitAndRun_3",
                0.04,
                "[skillbold]Kill Skill.[/skillbold] After killing an enemy, FL4K gains increased [skillbold]Loot Luck[/skillbold] for a few seconds.",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun5",
                "Passive_Beastmaster_HitAndRun_5",
                "StatusEffect_Beastmaster_HitAndRun_5",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun7",
                "Passive_Beastmaster_HitAndRun_7",
                "StatusEffect_Beastmaster_HitAndRun_7",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun8",
                "Passive_Beastmaster_HitAndRun8",
                "StatusEffect_Beastmaster_HitAndRun8",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun10",
                "Passive_Beastmaster_HitAndRun10",
                "StatusEffect_Beastmaster_HitAndRun10",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun11",
                "Passive_Beastmaster_HitAndRun11",
                "StatusEffect_Beastmaster_HitAndRun11",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun4",
                "Passive_Beastmaster_HitAndRun_4",
                "StatusEffect_Beastmaster_HitAndRun_4",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun9",
                "Passive_Beastmaster_HitAndRun_9",
                "StatusEffect_Beastmaster_HitAndRun_9",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Beastmaster/_Shared/_Design/Passives/HitAndRun6",
                "Passive_Beastmaster_HitAndRun_6",
                "StatusEffect_Beastmaster_HitAndRun_6",
                0.04,
                "FL4K gains increased [skillbold]Loot Luck[/skillbold].",
            ),
        ],
    ),
    (
        "Moze - Demolition Woman (blue / DemolitionWoman)",
        [
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/Grizzled",
                "PassiveSkill_Gunner_Grizzled",
                "StatusEffect_Gunner_Grizzled",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/MeansOfDestruction",
                "PassiveSkill_Gunner_MeansOfDestruction",
                "StatusEffect_Gunner_MeansOfDestruction",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/FireInTheSkagDen",
                "PassiveSkill_Gunner_FireInSkagDen",
                "StatusEffect_Gunner_FireInSkagDen",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/ShortFuse",
                "PassiveSkill_Gunner_ShortFuse",
                "StatusEffect_Gunner_ShortFuse",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/StainlessSteelBear",
                "PassiveSkill_Gunner_StainlessSteelBear",
                "StatusEffect_Gunner_StainlessSteelBear",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/FiveYearPlan",
                "Passive_Gunner_ExplosivePuncutation",
                "StatusEffect_Gunner_ExplosivePunctuation",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/WhyCantICarryAllTheseGrenades",
                "PassiveSkill_Gunner_WhyCantICarryAllTheseGrenades",
                "Status_Gunner_AllTheseGrenades_GrenadeCapacity_DA",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/SteelHardpoints",
                "PassiveSkill_Gunner_SteelHardpoints",
                "StatusEffect_Gunner_SteelHardpoints",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/NewDemoPassive",
                "PassiveSkill_Gunner_NewDemoPassive",
                "StatusEffect_Gunner_NewDemoPassive",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
            (
                "/Game/PlayerCharacters/Gunner/_Shared/_Design/Passives/_Tree_DemolitionWoman/NewDemoPassive2",
                "PassiveSkill_Gunner_NewDemoPassive2",
                "StatusEffect_Gunner_NewDemoPassive2",
                0.04,
                "Moze gains increased [skillbold]Loot Luck[/skillbold].",
            ),
        ],
    ),
]


def spark_patch(obj: str, attr: str, value: str) -> str:
    return f"SparkPatchEntry,(1,1,0,),{obj},{attr},0,,{value}"


def skill_patches(base: str, passive_cls: str, status_cls: str, per_grade: float, desc: str) -> list[str]:
    status_obj = f"{base}/{status_cls}.{status_cls}"
    passive_obj = f"{base}/{passive_cls}.Default__{passive_cls}_C"
    mutator = f"{status_obj}:Mutator_OakPassiveAbilityAttributeEffectMutatorData"
    stat_init = f"{passive_obj}:StatDataItems_UIStatData_OakPassiveAbilityAttributeInitializer"

    per_grade_str = (
        f"(BaseValueConstant={per_grade},"
        "DataTableValue=(DataTable=None,RowName=\"\",ValueName=\"\"),"
        "BaseValueAttribute=None,AttributeInitializer=None,BaseValueScale=1.0)"
    )

    return [
        spark_patch(status_obj, "AttributeEffects.AttributeEffects[0].AttributeData", LUCK_ATTR),
        spark_patch(status_obj, "AttributeEffects.AttributeEffects[0].ModifierType", "PostAdd"),
        spark_patch(mutator, "PerGradeUpgrade", per_grade_str),
        spark_patch(passive_obj, "AbilityDescription", desc),
        spark_patch(stat_init, "Attribute", LUCK_ATTR),
        spark_patch(stat_init, "FormatText", "[skillbold]Loot Luck:[/skillbold] $VALUE$"),
        spark_patch(stat_init, "bDisplayAsPercentage", "true"),
        spark_patch(stat_init, "bDisplayPlusSign", "true"),
    ]


def main() -> None:
    lines = [HEADER]
    for tree_name, skills in TREES:
        lines.append(f"# {tree_name}\n")
        for skill in skills:
            base, passive_cls, status_cls, per_grade, desc = skill
            skill_name = base.rsplit("/", 1)[-1]
            lines.append(f"## {skill_name}\n")
            lines.extend(skill_patches(base, passive_cls, status_cls, per_grade, desc))
            lines.append("")
        lines.append("")

    output = "\n".join(lines).rstrip() + "\n"
    with open("Loot-Bonus-Trees.bl3hotfix", "w", encoding="utf-8") as f:
        f.write(output)
    print(f"Wrote Loot-Bonus-Trees.bl3hotfix ({len(lines)} sections)")


if __name__ == "__main__":
    main()
