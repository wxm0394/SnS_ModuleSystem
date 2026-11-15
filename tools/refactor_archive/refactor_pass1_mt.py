#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 1: Deduplicate shared mission template triggers in module_mission_templates.py
and symbolize mtf_*, mission types, mtef_*, af_*, aif_*, and pilgrim_disguise while
preserving 100% compiled bytecode equivalence.
"""

import ast
import collections
from pathlib import Path

from refactor_pass2_tables import (
    MS_DIR,
    apply_edits,
    compute_line_byte_offsets,
    decompose_flags,
    load_module_ns,
    node_byte_span,
)


DUP_TRIGGER_NAMES = [
    # 0..18: General SnS start / item drops / curses / world mechanics
    (0, "common_before_mission_start_banners", "script_change_banners_and_chest"),
    (1, "common_sns_inventory_always_available", "ti_inventory_key_pressed"),
    (2, "common_sns_drop_khans_fist", "Khan's Fist"),
    (3, "common_sns_check_casanova_harlot_death", "mnu_camp_action_lover_killscasanovaharlot"),
    (4, "common_sns_drop_hades_robe", "Robe of Hades"),
    (5, "common_sns_drop_infinity_stone", "Infinity Stone"),
    (6, "common_sns_drop_imhotep_dagger", "Imhotep"),
    (7, "common_sns_check_poseidon_death", "mnu_poseidondeath"),
    (8, "common_sns_check_silver_present", "$silverpresent"),
    (9, "common_sns_check_salt_present", "$saltpresent"),
    (10, "common_sns_check_reagent_materials", "$ironpresent"),
    (11, "common_sns_terrormask_check", "$Terrormask"),
    (12, "common_sns_blindness_rattle_tick", "snd_rattledanger3"),
    (13, "common_sns_hero_fallen_dark_fate", "mnu_convictexecution1"),
    (14, "common_sns_init_madness_whispers", "$madnesscure"),
    (15, "common_sns_init_blindness_overlay", "prsnt_blindness"),
    (16, "common_sns_key_z_evileye_izanagi", "key_z"),
    (17, "common_sns_init_scene_hurricane_and_hiraeth", "$HiraethGone"),
    (18, "common_sns_sphinx_riddle_check", "$gotsphinx"),
    # 19..37: Bard hotkeys, companion sites, dice/coin/warcry
    (19, "common_sns_bard_key_7_burning_village", "key_7"),
    (20, "common_sns_bard_key_8_cold_hearth", "key_8"),
    (21, "common_sns_bard_key_9_siege_dhorak", "key_9"),
    (22, "common_sns_bard_key_0_wedding_hades", "key_0"),
    (23, "common_sns_bard_key_b_dirge_necropolis", "key_b"),
    (24, "common_sns_bard_key_v_crossbones_dance", "Crossbones chants"),
    (25, "common_sns_bard_key_v_lamia_weeping", "Lamia sings"),
    (26, "common_sns_bard_key_n_hymn_mephistopheles", "key_n"),
    (27, "common_sns_bard_key_m_siren_song", "key_m"),
    (28, "common_sns_bard_key_comma_izanagi_interlude", "key_comma"),
    (29, "common_sns_bard_key_period_shiner", "Shiner plays"),
    (30, "common_sns_bard_key_period_smitty", "Smitty plays"),
    (31, "common_sns_bard_key_period_hiraeth", "sing Hiraeth"),
    (32, "common_sns_bard_key_period_redemption", "sing Redemption"),
    (33, "common_sns_bard_key_x_moon_tooth", "key_x"),
    (34, "common_sns_init_companions_in_scene", "add_troop_to_site"),
    (35, "common_sns_key_6_loaded_dice", "key_6"),
    (36, "common_sns_key_minus_coin_toss", "key_minus"),
    (37, "common_sns_key_f3_warcry", "key_f3"),
    # 38..58: Quests, cauldron rituals, site toggles, HUD
    (38, "common_sns_hide_great_artificer", "$greatartificer"),
    (39, "common_sns_hide_graeae", "$graeaedefeated"),
    (40, "common_sns_cauldron_trident", "$gottrident"),
    (41, "common_sns_cauldron_summon_succubus", "succubus"),
    (42, "common_sns_cauldron_summon_incubus", "incubus"),
    (43, "common_sns_kraken_coursers", "$Kraken"),
    (44, "common_sns_cauldron_marshmallows", "$gotmallows"),
    (45, "common_sns_init_mopsus_site", "$Mopsus"),
    (46, "common_sns_hide_necropolis_npc", "$Necropolis"),
    (47, "common_sns_cauldron_crystal", "snd_Crystal"),
    (48, "common_sns_cauldron_persephone_lyre", "$gotlyre"),
    (49, "common_sns_cauldron_preserving_ointment", "$gotointment"),
    (50, "common_sns_hide_mephistopheles", "$mephistopheles"),
    (51, "common_sns_cauldron_awaken_imhotep", "$mummyrm"),
    (52, "common_sns_init_robin_marian_sites", "$robindead"),
    (53, "common_sns_check_galatea_departure", "$galatea"),
    (54, "common_sns_check_sacrifice_site", "$psacrifice"),
    (55, "common_sns_hp_hud_arm_on_start", "ti_after_mission_start"),
    (56, "common_sns_hp_hud_arm_on_wield", "ti_on_item_wielded"),
    (57, "common_sns_hp_hud_start_presentation", "$g_hp_hud_armed"),
    (58, "common_sns_hp_hud_track_anchor", "$g_hp_hud_anchor_set"),
    # 59..72: Town, duel, nightmare, battle prep
    (59, "common_tab_leave_allowed", "set_trigger_result"),
    (60, "common_sns_tab_cannot_wake_up", "Cannot wake up now."),
    (61, "common_inventory_not_available", "str_cant_use_inventory_now"),
    (62, "common_sns_hp_hud_always_on", "prsnt_hp_hud"),
    (63, "common_sns_duel_hero_fallen_death", "mnu_player_is_death"),
    (64, "common_sns_tab_cannot_leave_consq", "Cannot leave now."),
    (65, "common_sns_nightmare_hero_fallen_death", "mnu_player_is_death"),
    (66, "common_sns_usherwood_hero_fallen_wake", "$dreamdead"),
    (67, "common_town_agent_spawn", "script_init_town_agent"),
    (68, "common_town_on_leave_area", "$g_leave_town"),
    (69, "common_town_tick_walkers", "script_tick_town_walkers"),
    (70, "common_town_center_ambiance", "script_center_ambiance_sounds"),
    (71, "common_sns_tab_cannot_leave_cond", "Cannot leave now."),
    (72, "common_battle_agent_reassign_team", "script_agent_reassign_team"),
    # 73..86: Standard battle triggers (Native + SnS blind order hook)
    (73, "common_battle_tab_press", "str_do_you_want_to_retreat"),
    (74, "common_music_situation_update", "script_combat_music_set_situation_with_culture"),
    (75, "common_battle_check_friendly_kills", "script_check_friendly_kills"),
    (76, "common_battle_check_victory_condition", "str_msg_battle_won"),
    (77, "common_battle_victory_display", "str_msg_battle_won"),
    (78, "common_battle_check_defeat_condition", "script_simulate_retreat"),
    (79, "common_battle_inventory", "str_use_baggage_for_inventory"),
    (80, "common_battle_order_panel", "gk_order_follow"),
    (81, "common_battle_order_panel_tick", "script_update_order_panel_statistics_and_map"),
    (82, "common_inner_siege_question_answered", "ti_question_answered"),
    (83, "common_siege_init_inner", "$g_presentation_battle_active"),
    (84, "common_siege_ai_trigger_init", "$defender_team"),
    (85, "common_inner_siege_check_defeat_condition", "script_simulate_retreat"),
    (86, "common_battle_mission_start", "script_change_banners_and_chest"),
    # 87..100: Standard siege triggers
    (87, "common_siege_question_answered", "str_siege_continues"),
    (88, "common_siege_init", "$defender_reinforcement_stage"),
    (89, "common_siege_ai_trigger_init_2", "$defender_team"),
    (90, "common_siege_ai_trigger_init_after_2_secs", "ti_once"),
    (91, "common_siege_defender_reinforcement_check", "$defender_reinforcement_stage"),
    (92, "common_siege_defender_reinforcement_archer_reposition", "script_siege_move_archers_to_archer_positions"),
    (93, "common_siege_attacker_reinforcement_check", "$attacker_reinforcement_stage"),
    (94, "common_siege_attacker_do_not_stall", "$attacker_team"),
    (95, "common_siege_refill_ammo", "$defender_team"),
    (96, "common_siege_check_defeat_condition", "str_siege_continues"),
    (97, "common_siege_init_ai_and_belfry", "script_siege_init_ai_and_belfry"),
    (98, "common_siege_move_belfry", "script_cf_siege_move_belfry"),
    (99, "common_siege_rotate_belfry", "script_cf_siege_rotate_belfry_platform"),
    (100, "common_siege_assign_men_to_belfry", "script_cf_siege_assign_men_to_belfry"),
    # 101..108: Sneak & training common triggers
    (101, "common_sneak_tab_press", "str_do_you_wish_to_surrender"),
    (102, "common_sneak_question_answered", "mnu_captivity_start_castle_defeat"),
    (103, "common_sneak_caught_music", "snd_sneak_town_halt"),
    (104, "common_sneak_check_defeat", "mnu_captivity_start_castle_defeat"),
    (105, "common_sneak_check_victory", "mnu_sneak_into_town_caught_dispersed_guards"),
    (106, "common_sneak_on_leave_area", "mnu_sneak_into_town_caught_ran_away"),
    (107, "common_arena_inventory_not_available", "str_cant_use_inventory_arena"),
    (108, "common_tab_finish_mission", "finish_mission"),
    # 109..119: Arena / tournament common triggers
    (109, "common_arena_before_mission_start", "$g_arena_training_num_agents_spawned"),
    (110, "common_arena_fight_tab_press", "str_give_up_fight"),
    (111, "common_arena_question_answered", "script_end_tournament_fight"),
    (112, "common_arena_music_situation", "script_music_set_situation_with_culture"),
    (113, "common_arena_ambiance", "snd_arena_ambiance"),
    (114, "common_arena_check_victory", "script_play_victorious_sound"),
    (115, "common_arena_training_init", "prsnt_arena_training"),
    (116, "common_arena_training_music", "$g_arena_training_max_opponents"),
    (117, "common_arena_training_victory", "$g_arena_training_max_opponents"),
    (118, "common_arena_training_spawn_tick", "$g_arena_training_next_spawn_time"),
    (119, "common_arena_training_agent_AI", "$g_arena_training_num_agents_spawned"),
    # 120..124: Custom battle common triggers
    (120, "common_custom_battle_tab_press", "str_give_up_fight"),
    (121, "common_custom_battle_question_answered", "script_custom_battle_end"),
    (122, "custom_battle_check_victory_condition", "str_msg_battle_won"),
    (123, "custom_battle_check_defeat_condition", "script_custom_battle_end"),
    (124, "common_custom_siege_init", "script_music_set_situation_with_culture"),
]

MTEF_TEAMS = {
    0x1000: "mtef_team_0",
    0x2000: "mtef_team_1",
    0x3000: "mtef_team_2",
    0x4000: "mtef_team_3",
    0x5000: "mtef_team_4",
    0x6000: "mtef_team_5",
}

MTEF_FLAGS = [
    ("mtef_enemy_party", 0x00000001),
    ("mtef_ally_party", 0x00000002),
    ("mtef_scene_source", 0x00000004),
    ("mtef_conversation_source", 0x00000008),
    ("mtef_visitor_source", 0x00000010),
    ("mtef_defenders", 0x00000040),
    ("mtef_attackers", 0x00000080),
    ("mtef_leader_only", 0x00000600),
    ("mtef_regulars_only", 0x00000300),
    ("mtef_no_leader", 0x00000100),
    ("mtef_no_companions", 0x00000200),
    ("mtef_no_regulars", 0x00000400),
    ("mtef_team_member_2", 0x00008000),
    ("mtef_infantry_first", 0x00010000),
    ("mtef_archers_first", 0x00020000),
    ("mtef_cavalry_first", 0x00040000),
    ("mtef_reverse_order", 0x01000000),
    ("mtef_use_exact_number", 0x02000000),
]

AF_FLAGS = [
    ("af_override_everything", 0x000001FF),
    ("af_override_all", 0x000001BF),
    ("af_override_all_but_horse", 0x000000BF),
    ("af_override_weapons", 0x0000000F),
    ("af_override_weapon_0", 0x00000001),
    ("af_override_weapon_1", 0x00000002),
    ("af_override_weapon_2", 0x00000004),
    ("af_override_weapon_3", 0x00000008),
    ("af_override_head", 0x00000010),
    ("af_override_body", 0x00000020),
    ("af_override_foot", 0x00000040),
    ("af_override_gloves", 0x00000080),
    ("af_override_horse", 0x00000100),
    ("af_override_fullhelm", 0x00000200),
    ("af_require_civilian", 0x10000000),
]


def format_mtef(val: int, ns: dict) -> str:
    if val == 0:
        return "0"
    parts = []
    team_bits = val & 0x7000
    if team_bits in MTEF_TEAMS:
        parts.append(MTEF_TEAMS[team_bits])
        rem = val & ~0x7000
    else:
        rem = val
    if rem:
        rem_expr = decompose_flags(rem, MTEF_FLAGS, ns)
        parts.extend(rem_expr.split("|"))
    expr = "|".join(parts) if parts else "0"
    assert eval(expr, ns) == val, f"mtef mismatch: {expr} != 0x{val:x}"
    return expr


def format_af(val: int, ns: dict) -> str:
    if val == 0:
        return "0"
    if val == ns["af_castle_lord"]:
        return "af_castle_lord"
    return decompose_flags(val, AF_FLAGS, ns)


def format_aif(val: int, ns: dict) -> str:
    if val == 0:
        return "0"
    return decompose_flags(val, [("aif_start_alarmed", 0x10)], ns)


def format_mt_flags(mt_id: str, val: int, ns: dict) -> str:
    if val == 0:
        return "0"
    rem = val
    parts = []
    if rem & 0x1:
        arena_like = any(k in mt_id for k in ("arena", "duel", "training"))
        parts.append("mtf_arena_fight" if arena_like else "mtf_team_fight")
        rem &= ~0x1
    if rem & 0x2:
        parts.append("mtf_battle_mode")
        rem &= ~0x2
    if rem & 0x10:
        parts.append("mtf_commit_casualties")
        rem &= ~0x10
    if rem & 0x100:
        parts.append("mtf_no_blood")
        rem &= ~0x100
    if rem:
        parts.append(f"0x{rem:x}")
    expr = "|".join(parts)
    assert eval(expr, ns) == val, f"mtf mismatch: {expr} != 0x{val:x}"
    return expr


def dedent_trigger_text(txt: str, orig_val, ns: dict) -> str:
    """Safely dedent 2 spaces on continuation lines while verifying value equality."""
    assert not any(
        isinstance(n, ast.Constant) and isinstance(n.value, str) and n.lineno != n.end_lineno
        for n in ast.walk(ast.parse(txt))
    ), "Unexpected multiline string literal inside trigger"
    lines = txt.split("\n")
    out_lines = [lines[0]]
    for ln in lines[1:]:
        out_lines.append(ln[2:] if ln.startswith("  ") else ln)
    dedented = "\n".join(out_lines)
    assert eval(dedented, ns) == orig_val, "Trigger dedent altered value"
    return dedented


def main():
    path = MS_DIR / "module_mission_templates.py"
    raw_text = path.read_text(encoding="utf-8")
    raw_bytes = raw_text.encode("utf-8")
    line_offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(raw_text, str(path))

    ns = load_module_ns(
        "header_common",
        "header_operations",
        "header_mission_templates",
        "header_animations",
        "header_sounds",
        "header_music",
        "header_items",
        "ID_items",
        "module_constants",
        "header_triggers",
    )
    pilgrim_disguise_val = [
        ns["itm_pilgrim_hood"],
        ns["itm_pilgrim_disguise"],
        ns["itm_practice_staff"],
        ns["itm_throwing_daggers"],
    ]
    ns["pilgrim_disguise"] = pilgrim_disguise_val
    ns["af_castle_lord"] = (
        ns["af_override_horse"] | ns["af_override_weapons"] | ns["af_require_civilian"]
    )

    mt_assign = [
        n
        for n in tree.body
        if isinstance(n, ast.Assign)
        and len(n.targets) == 1
        and isinstance(n.targets[0], ast.Name)
        and n.targets[0].id == "mission_templates"
    ][0]
    mt_list_node = mt_assign.value

    orig_ns = {}
    exec(compile(tree, str(path), "exec"), orig_ns)
    orig_mts = orig_ns["mission_templates"]
    assert len(orig_mts) == len(mt_list_node.elts)

    edits = {}

    # 1. Symbolize mt_flags, mt_type, and spawn record flags/items; collect triggers
    trig_order = []
    trig_counts = collections.Counter()
    trig_val_by_txt = {}
    trig_nodes_by_txt = collections.defaultdict(list)
    stat_counts = collections.Counter()

    for mt_val, mt_node in zip(orig_mts, mt_list_node.elts):
        mt_id = mt_val[0]
        # mt[1] mtf_*
        f_node = mt_node.elts[1]
        if isinstance(f_node, ast.Constant) and isinstance(f_node.value, int) and f_node.value != 0:
            edits[node_byte_span(f_node, line_offsets)] = format_mt_flags(mt_id, f_node.value, ns)
            stat_counts["mt_flags"] += 1

        # mt[2] mt_type (charge == 8)
        type_node = mt_node.elts[2]
        if isinstance(type_node, ast.Constant) and type_node.value == ns["charge"]:
            edits[node_byte_span(type_node, line_offsets)] = "charge"
            stat_counts["mt_type"] += 1

        # mt[4] spawn records
        for sp_val, sp_node in zip(mt_val[4], mt_node.elts[4].elts):
            for idx, fn, stat_key in (
                (1, format_mtef, "sp_mtef"),
                (2, format_af, "sp_af"),
                (3, format_aif, "sp_aif"),
            ):
                en = sp_node.elts[idx]
                if isinstance(en, ast.Constant) and isinstance(en.value, int) and en.value != 0:
                    edits[node_byte_span(en, line_offsets)] = fn(en.value, ns)
                    stat_counts[stat_key] += 1
            eq_node = sp_node.elts[5]
            if isinstance(eq_node, ast.List) and sp_val[5] == pilgrim_disguise_val:
                edits[node_byte_span(eq_node, line_offsets)] = "pilgrim_disguise"
                stat_counts["pilgrim_disguise"] += 1

        # mt[5] triggers
        for t_val, t_node in zip(mt_val[5], mt_node.elts[5].elts):
            assert isinstance(t_node, ast.Tuple), "Expected inline trigger tuple before Pass 1"
            s, e = node_byte_span(t_node, line_offsets)
            txt = raw_bytes[s:e].decode("utf-8")
            if txt not in trig_counts:
                trig_order.append(txt)
                trig_val_by_txt[txt] = t_val
            trig_counts[txt] += 1
            trig_nodes_by_txt[txt].append((s, e))

    # 2. Match duplicated triggers (count >= 2) to curated semantic names
    dup_trigs = [txt for txt in trig_order if trig_counts[txt] >= 2]
    assert len(dup_trigs) == len(DUP_TRIGGER_NAMES) == 125, (
        f"Expected 125 duplicated triggers, got {len(dup_trigs)}"
    )
    names_only = [n for _, n, _ in DUP_TRIGGER_NAMES]
    assert len(set(names_only)) == 125, "Duplicate variable name in DUP_TRIGGER_NAMES"

    top_defs = [
        "# Shared Mission Equipment & Alter Macros",
        "pilgrim_disguise = [itm_pilgrim_hood, itm_pilgrim_disguise, itm_practice_staff, itm_throwing_daggers]",
        "af_castle_lord = af_override_horse | af_override_weapons | af_require_civilian",
        "",
        "# Extracted Common Mission Triggers (deduplicated from inline mission templates)",
    ]

    for (idx, var_name, marker), txt in zip(DUP_TRIGGER_NAMES, dup_trigs):
        assert marker in txt, f"Trigger #{idx} ({var_name}) missing expected marker {marker!r}"
        clean_rhs = dedent_trigger_text(txt, trig_val_by_txt[txt], ns)
        top_defs.append(f"{var_name} = {clean_rhs}\n")
        for span in trig_nodes_by_txt[txt]:
            edits[span] = var_name
            stat_counts["triggers_deduped_refs"] += 1

    # Insert top_defs right before mission_templates = [
    insert_pos = line_offsets[mt_assign.lineno - 1] + mt_assign.col_offset
    edits[(insert_pos, insert_pos)] = "\n".join(top_defs) + "\n"

    apply_edits(path, raw_text, edits)

    # 3. Runtime equivalence verification on the rewritten file
    new_text = path.read_text(encoding="utf-8")
    new_ns = {}
    exec(compile(ast.parse(new_text, str(path)), str(path), "exec"), new_ns)
    assert new_ns["mission_templates"] == orig_mts, "Rewritten mission_templates runtime mismatch!"

    stat_counts["unique_shared_triggers"] = len(dup_trigs)
    stat_counts["lines_before"] = len(raw_text.splitlines())
    stat_counts["lines_after"] = len(new_text.splitlines())
    print("[Pass 1] module_mission_templates.py:", dict(stat_counts))


if __name__ == "__main__":
    main()
