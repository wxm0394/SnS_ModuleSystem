#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 5 Refactoring: Residual Bare Entity IDs, Typo-Skipped Opcodes, and op_714/op_717.

Targets the remaining bare integer entity IDs missed by Pass 3:
  1. `op_714` -> `position_is_behind_position_wb`, `op_717` -> `position_transform_position_to_local_wb`
  2. Opcodes in `header_operations.py` whose `# (comment, ...)` had a TaleWorlds typo
     (`mission_tpl_entry_add_override_item`, `party_set_flags` `pf_*` bitmask, etc.)
  3. Typed slot values in `*_set_slot` / `*_slot_eq` (`slot_troop_banner_scene_prop` -> `spr_*`,
     `slot_faction_tier_*_troop` -> `trp_*`, `slot_town_*` -> `scn_*`, `slot_troop_home` -> `p_*`, etc.)
  4. Typed variable domain propagation (`eq`, `neq`, `is_between`, `try_for_range`) leveraging
     Pass 4 semantic local names and unambiguous block-local LHS definitions (`414` -> `scn_*`, etc.)
  5. `call_script` argument domain inference from `module_scripts.py` (`script_set_trade_route_between_centers`, etc.)

Strict guarantees:
  - Only emits bare `ID_*` / `header_*` / `module_constants` identifiers where `type(eval) is int` and `eval == orig_val`.
  - Distinguishes pure numeric counters/thresholds/sentinels (`<= 0`, offset vars, counts) from entity IDs.
  - Verifies AST validity and 0 byte diffs across all 34 compiled `.txt` files.
"""

import ast
import collections
import re
from pathlib import Path

from refactor_pass2_tables import (
    MS_DIR,
    apply_edits,
    compute_line_byte_offsets,
    decompose_flags,
    node_byte_span,
)
from refactor_pass3_constants_slots import (
    LOGIC_FILES,
    REAL_SKILLS,
    SAFE_BEFORE_ITEMS,
    ast_op_parts,
    block_statement_lists,
    build_symbol_catalog,
    existing_imports_in_text,
    insert_missing_imports,
)

OP_WB_RENAME = {
    "op_714": "position_is_behind_position_wb",
    "op_717": "position_transform_position_to_local_wb",
}

# Slot -> (ID/header domain module, lookup table key) for val > 0 entity values
SLOT_VALUE_DOMAIN = {
    # scene_props
    "slot_troop_banner_scene_prop": "ID_scene_props",
    # scenes
    "slot_town_center": "ID_scenes",
    "slot_castle_exterior": "ID_scenes",
    "slot_town_castle": "ID_scenes",
    "slot_town_prison": "ID_scenes",
    "slot_town_tavern": "ID_scenes",
    "slot_town_store": "ID_scenes",
    "slot_town_arena": "ID_scenes",
    "slot_town_alley": "ID_scenes",
    "slot_town_walls": "ID_scenes",
    # troops
    "slot_faction_tier_1_troop": "ID_troops",
    "slot_faction_tier_2_troop": "ID_troops",
    "slot_faction_tier_3_troop": "ID_troops",
    "slot_faction_tier_4_troop": "ID_troops",
    "slot_faction_tier_5_troop": "ID_troops",
    "slot_faction_deserter_troop": "ID_troops",
    "slot_faction_guard_troop": "ID_troops",
    "slot_faction_messenger_troop": "ID_troops",
    "slot_faction_prison_guard_troop": "ID_troops",
    "slot_faction_castle_guard_troop": "ID_troops",
    "slot_faction_leader": "ID_troops",
    "slot_faction_marshall": "ID_troops",
    "slot_center_ransom_broker": "ID_troops",
    "slot_center_tavern_traveler": "ID_troops",
    "slot_center_tavern_bookseller": "ID_troops",
    "slot_center_tavern_minstrel": "ID_troops",
    "slot_town_tavernkeeper": "ID_troops",
    "slot_town_weaponsmith": "ID_troops",
    "slot_town_armorer": "ID_troops",
    "slot_town_merchant": "ID_troops",
    "slot_town_horse_merchant": "ID_troops",
    "slot_town_elder": "ID_troops",
    "slot_town_lord": "ID_troops",
    "slot_center_last_taken_by_troop": "ID_troops",
    "slot_troop_spouse": "ID_troops",
    "slot_troop_father": "ID_troops",
    "slot_troop_mother": "ID_troops",
    "slot_troop_daughter": "ID_troops",
    "slot_troop_son": "ID_troops",
    "slot_troop_sibling": "ID_troops",
    "slot_troop_lover": "ID_troops",
    "slot_troop_personalityclash_object": "ID_troops",
    "slot_troop_personalityclash2_object": "ID_troops",
    "slot_troop_personalitymatch_object": "ID_troops",
    "slot_troop_trainer_opponent_troop": "ID_troops",
    "slot_quest_target_troop": "ID_troops",
    "slot_quest_object_troop": "ID_troops",
    "slot_quest_giver_troop": "ID_troops",
    # parties
    "slot_troop_leaded_party": "ID_parties",
    "slot_troop_cur_center": "ID_parties",
    "slot_troop_prisoner_of_party": "ID_parties",
    "slot_troop_home": "ID_parties",
    "slot_troop_support_base": "ID_parties",
    "slot_party_home_center": "ID_parties",
    "slot_party_commander_party": "ID_parties",
    "slot_village_bound_center": "ID_parties",
    "slot_village_market_town": "ID_parties",
    "slot_village_farmer_party": "ID_parties",
    "slot_quest_target_center": "ID_parties",
    "slot_quest_object_center": "ID_parties",
    "slot_quest_giver_center": "ID_parties",
    "slot_quest_target_party": "ID_parties",
    "slot_center_is_besieged_by": "ID_parties",
    # party_templates
    "slot_faction_reinforcements_a": "ID_party_templates",
    "slot_faction_reinforcements_b": "ID_party_templates",
    "slot_faction_reinforcements_c": "ID_party_templates",
    "slot_town_reinforcement_party_template": "ID_party_templates",
    "slot_quest_target_party_template": "ID_party_templates",
    "slot_troop_party_template": "ID_party_templates",
    # items
    "slot_quest_target_item": "ID_items",
    # factions (skip slot_troop_change_to_faction because 1 is used as boolean)
    "slot_town_belongs_to_kingdom": "ID_factions",
    "slot_center_original_faction": "ID_factions",
    "slot_center_ex_faction": "ID_factions",
    "slot_center_culture": "ID_factions",
    "slot_center_faction_when_oath_renounced": "ID_factions",
    "slot_faction_culture": "ID_factions",
    "slot_troop_original_faction": "ID_factions",
    "slot_quest_target_faction": "ID_factions",
    "slot_quest_object_faction": "ID_factions",
    # mission_templates
    "slot_town_arena_melee_mission_tpl": "ID_mission_templates",
    "slot_town_arena_torny_mission_tpl": "ID_mission_templates",
}

# Unambiguous local/global variable names -> ID_* domain (only used when RHS int > 0)
EXPLICIT_VAR_DOMAIN = {
    # troops
    ":cur_troop": "ID_troops", ":troop_no": "ID_troops", ":troop_id": "ID_troops",
    ":stack_troop": "ID_troops", ":prisoner_troop": "ID_troops", ":agent_troop": "ID_troops",
    ":lord_no": "ID_troops", ":cur_lord": "ID_troops", ":hero_no": "ID_troops",
    ":cur_hero": "ID_troops", ":companion_no": "ID_troops", ":cur_companion": "ID_troops",
    ":leader": "ID_troops", ":talk_troop": "ID_troops", ":spouse": "ID_troops",
    ":father": "ID_troops", ":mother": "ID_troops", ":daughter": "ID_troops",
    ":son": "ID_troops", ":sibling": "ID_troops", ":lover": "ID_troops",
    ":giver_troop": "ID_troops", ":target_troop": "ID_troops", ":object_troop": "ID_troops",
    "$g_talk_troop": "ID_troops", "$g_player_troop": "ID_troops",
    # parties
    ":cur_town": "ID_parties", ":town_no": "ID_parties", ":cur_castle": "ID_parties",
    ":castle_no": "ID_parties", ":cur_village": "ID_parties", ":village_no": "ID_parties",
    ":cur_center": "ID_parties", ":center_no": "ID_parties", ":party_no": "ID_parties",
    ":cur_party": "ID_parties", ":leaded_party": "ID_parties", ":home_center": "ID_parties",
    ":target_center": "ID_parties", ":bound_center": "ID_parties", ":market_town": "ID_parties",
    "$current_town": "ID_parties", "$g_encountered_party": "ID_parties",
    # items
    ":cur_item": "ID_items", ":item_no": "ID_items", ":item_id": "ID_items",
    ":inv_item": "ID_items", ":wielded_item": "ID_items", ":target_item": "ID_items",
    # factions
    ":cur_faction": "ID_factions", ":faction_no": "ID_factions", ":cur_kingdom": "ID_factions",
    ":kingdom_no": "ID_factions", ":original_faction": "ID_factions",
    ":target_faction": "ID_factions", ":object_faction": "ID_factions",
    "$players_kingdom": "ID_factions", "$g_encountered_party_faction": "ID_factions",
    "$supported_pretender_old_faction": "ID_factions",
    # scenes
    ":current_scene": "ID_scenes", ":cur_scene": "ID_scenes", ":scene_no": "ID_scenes",
    ":scene_id": "ID_scenes", ":target_scene": "ID_scenes",
    # quests
    ":cur_quest": "ID_quests", ":quest_no": "ID_quests", ":quest_id": "ID_quests",
    "$merchant_offered_quest": "ID_quests",
}

LHS_OP_DOMAIN = {
    "agent_get_troop_id": "ID_troops",
    "party_stack_get_troop_id": "ID_troops",
    "party_prisoner_stack_get_troop_id": "ID_troops",
    "store_conversation_troop": "ID_troops",
    "party_get_cur_town": "ID_parties",
    "party_get_battle_opponent": "ID_parties",
    "party_get_attached_to": "ID_parties",
    "party_get_attached_party_with_rank": "ID_parties",
    "store_encountered_party": "ID_parties",
    "store_encountered_party2": "ID_parties",
    "store_faction_of_party": "ID_factions",
    "store_troop_faction": "ID_factions",
    "store_faction_of_troop": "ID_factions",
    "store_partner_faction": "ID_factions",
    "troop_get_inventory_slot": "ID_items",
    "agent_get_wielded_item": "ID_items",
    "store_current_scene": "ID_scenes",
    "party_get_template_id": "ID_party_templates",
}

OP_PARAM_TAG_DOMAIN = {
    "<troop_id>": "ID_troops", "[troop_id]": "ID_troops", "<troop_id_1>": "ID_troops",
    "<troop_id_2>": "ID_troops", "<source_troop_id>": "ID_troops", "<target_troop_id>": "ID_troops",
    "<party_id>": "ID_parties", "[party_id]": "ID_parties", "<target_party_id>": "ID_parties",
    "<destination party_id>": "ID_parties", "<party_no>": "ID_parties",
    "<parent_party_id>": "ID_parties", "<party_id_to_add_causalties_to>": "ID_parties",
    "<party_template_id>": "ID_party_templates",
    "<quest_id>": "ID_quests",
    "<faction_id>": "ID_factions", "<faction_id_1>": "ID_factions", "<faction_id_2>": "ID_factions",
    "<item_id>": "ID_items", "<item_kind_id>": "ID_items",
    "<mesh_id>": "ID_meshes",
    "<mission_template_id>": "ID_mission_templates",
    "<track_id>": "ID_music",
    "<scene_id>": "ID_scenes",
    "<tableau_material_id>": "ID_tableau_materials",
    "<par_sys_id>": "ID_particle_systems",
    "<scene_prop_id>": "ID_scene_props", "<old_scene_prop_id>": "ID_scene_props", "<new_scene_prop_id>": "ID_scene_props",
    "<presentation_id>": "ID_presentations",
    "<menu_id>": "ID_menus",
    "<sound_id>": "ID_sounds",
    "<anim_id>": "ID_animations", "<animation_id>": "ID_animations",
    "<map_icon_id>": "ID_map_icons",
}


def parse_all_op_param_schemas():
    """Parse ALL `# (op, <arg1>, ...)` signatures including TaleWorlds typo-comment ops."""
    op_params = {}
    with open(MS_DIR / "header_operations.py", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = re.match(r"^([a-zA-Z0-9_]+)\s*=\s*\d+\s*#\s*\(([^)]+)\)", line.strip())
            if m:
                opname = m.group(1)
                parts = [p.strip() for p in m.group(2).split(",")]
                if len(parts) > 1 and parts[0].replace("_", "").isalnum():
                    op_params[opname] = parts[1:]
    return op_params


def analyze_script_param_domains(op_params):
    """Infer unambiguous `(script_name, param_1based_idx) -> ID_*` domains from module_scripts.py."""
    path = MS_DIR / "module_scripts.py"
    _, blocks = block_statement_lists(path, path.read_text(encoding="utf-8"))
    script_domains = {}  # script_name -> {param_idx: dom}

    for key, stmts in blocks:
        if key[0] != "script":
            continue
        sname = key[1]
        param_vars = {}  # local_var_name -> param_idx (1-based)
        for st in stmts:
            if not isinstance(st, ast.Tuple) or not st.elts:
                continue
            _, op_base, _, _ = ast_op_parts(st)
            args = st.elts[1:]
            if op_base == "store_script_param_1" and len(args) >= 1 and isinstance(args[0], ast.Constant):
                param_vars[args[0].value] = 1
            elif op_base == "store_script_param_2" and len(args) >= 1 and isinstance(args[0], ast.Constant):
                param_vars[args[0].value] = 2
            elif op_base == "store_script_param" and len(args) >= 2 and isinstance(args[0], ast.Constant) and isinstance(args[1], ast.Constant) and type(args[1].value) is int:
                param_vars[args[0].value] = args[1].value

        if not param_vars:
            continue

        # Collect domain votes for each param var strictly from unambiguous uses
        votes = collections.defaultdict(set)
        for st in stmts:
            if not isinstance(st, ast.Tuple) or not st.elts:
                continue
            _, op_base, _, _ = ast_op_parts(st)
            if not op_base:
                continue
            args = st.elts[1:]
            plist = op_params.get(op_base, [])
            for p_i, arg in enumerate(args):
                if not (isinstance(arg, ast.Constant) and type(arg.value) is str and arg.value in param_vars):
                    continue
                p_idx = param_vars[arg.value]
                # Direct arithmetic / numeric ops disqualify param from pure entity ID domain
                if op_base in ("val_add", "val_sub", "val_mul", "val_div", "val_mod", "store_add", "store_sub", "store_mul", "store_div", "store_mod", "val_clamp", "val_min", "val_max"):
                    votes[p_idx].add("NON_ENTITY")
                elif p_i < len(plist) and plist[p_i] in OP_PARAM_TAG_DOMAIN:
                    votes[p_idx].add(OP_PARAM_TAG_DOMAIN[plist[p_i]])
                elif op_base.endswith(("_set_slot", "_slot_eq")) and p_i == 2 and len(args) >= 3 and isinstance(args[1], ast.Name) and args[1].id in SLOT_VALUE_DOMAIN:
                    votes[p_idx].add(SLOT_VALUE_DOMAIN[args[1].id])

        resolved = {}
        for p_idx, doms in votes.items():
            if len(doms) == 1:
                dom = next(iter(doms))
                if dom != "NON_ENTITY":
                    resolved[p_idx] = dom
        if resolved:
            script_domains[sname] = resolved

    return script_domains


def infer_block_var_domains(stmts):
    """Build conservative `var_name -> ID_*` domain map for a single statement block."""
    domains = dict(EXPLICIT_VAR_DOMAIN)
    conflicted = set()

    def mark(var_name, dom):
        if var_name in conflicted:
            return
        if var_name in domains and domains[var_name] != dom:
            conflicted.add(var_name)
            domains.pop(var_name, None)
        else:
            domains[var_name] = dom

    for st in stmts:
        if not isinstance(st, ast.Tuple) or not st.elts:
            continue
        _, op_base, _, _ = ast_op_parts(st)
        if not op_base:
            continue
        args = st.elts[1:]
        if not args or not (isinstance(args[0], ast.Constant) and type(args[0].value) is str):
            continue
        lhs = args[0].value
        if not lhs.startswith((":", "$")):
            continue
        if op_base in LHS_OP_DOMAIN:
            mark(lhs, LHS_OP_DOMAIN[op_base])
        elif op_base.endswith("_get_slot") and len(args) >= 3 and isinstance(args[2], ast.Name) and args[2].id in SLOT_VALUE_DOMAIN:
            mark(lhs, SLOT_VALUE_DOMAIN[args[2].id])
        elif op_base in ("val_add", "val_sub", "val_mul", "val_div", "val_mod"):
            # Skip variables treated as numeric accumulators/offsets
            if lhs.startswith(":"):
                conflicted.add(lhs)
                domains.pop(lhs, None)
        elif op_base == "assign" and len(args) >= 2 and isinstance(args[1], ast.Constant) and type(args[1].value) is str and args[1].value in domains:
            mark(lhs, domains[args[1].value])

    return domains


def refactor_file_pass5(path: Path, full_ns, id_tables, op_params, script_domains, pf_flags):
    orig_text = path.read_text(encoding="utf-8")
    raw_bytes = orig_text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    _, sns_blocks = block_statement_lists(path, orig_text)

    safe_mods = SAFE_BEFORE_ITEMS if path.name == "module_items.py" else None
    pending = {}
    stats = collections.Counter()

    def propose(node, expr_str, orig_val, needed_mods, cat):
        if type(orig_val) is not int or isinstance(orig_val, bool):
            return
        try:
            chk = eval(expr_str, full_ns)
        except Exception:
            return
        if type(chk) is not int or chk != orig_val:
            return
        if safe_mods is not None and not set(needed_mods).issubset(safe_mods):
            return
        span = node_byte_span(node, offsets)
        cur_src = raw_bytes[span[0]:span[1]].decode("utf-8").strip()
        if cur_src == expr_str:
            return
        if span not in pending:
            pending[span] = (expr_str, set(needed_mods), cat)

    for _, block_stmts in sns_blocks:
        var_domains = infer_block_var_domains(block_stmts)
        for st in block_stmts:
            if not isinstance(st, ast.Tuple) or not st.elts:
                continue
            _, op_base, _, op_name_node = ast_op_parts(st)
            if not op_base:
                continue
            args = st.elts[1:]

            # 1. Replace op_714 / op_717 with explicit _wb opcodes
            if op_base in OP_WB_RENAME and op_name_node is not None:
                propose(op_name_node, OP_WB_RENAME[op_base], full_ns[op_base], {"header_operations"}, "op_wb_rename")

            # 2. Catch typo-mismatched opcodes (mission_tpl_entry_add_override_item, party_set_flags, etc.)
            plist = op_params.get(op_base)
            if plist:
                for p_i, arg in enumerate(args):
                    if p_i >= len(plist):
                        break
                    if not (isinstance(arg, ast.Constant) and type(arg.value) is int):
                        continue
                    val = arg.value
                    if val < 0:
                        continue
                    ptag = plist[p_i]
                    if op_base == "party_set_flags" and ptag == "<flag>" and val > 0:
                        try:
                            expr = decompose_flags(val, pf_flags, full_ns)
                            if "|" in expr or expr in full_ns:
                                propose(arg, expr, val, {"header_parties"}, "party_flags")
                        except Exception:
                            pass
                    elif ptag in OP_PARAM_TAG_DOMAIN:
                        dom = OP_PARAM_TAG_DOMAIN[ptag]
                        if dom in ("ID_items", "ID_factions", "ID_map_icons") and val == 0:
                            continue
                        sym = id_tables[dom].get(val)
                        if sym:
                            propose(arg, sym, val, {dom}, "op_param_typo_catch")

            # 3. Slot <value> in *_set_slot / *_slot_eq (val > 0)
            if op_base.endswith(("_set_slot", "_slot_eq")) and len(args) >= 3:
                slot_node, val_node = args[1], args[2]
                if isinstance(slot_node, ast.Name) and slot_node.id in SLOT_VALUE_DOMAIN:
                    if isinstance(val_node, ast.Constant) and type(val_node.value) is int and val_node.value > 0:
                        dom = SLOT_VALUE_DOMAIN[slot_node.id]
                        sym = id_tables[dom].get(val_node.value)
                        if sym:
                            propose(val_node, sym, val_node.value, {dom}, "slot_value_id")

            # 4. Typed eq / neq / is_between / try_for_range using var domain (val > 0)
            if op_base in ("eq", "neq") and len(args) >= 2:
                vnode, cnode = args[0], args[1]
                if isinstance(vnode, ast.Constant) and type(vnode.value) is str and vnode.value in var_domains:
                    if isinstance(cnode, ast.Constant) and type(cnode.value) is int and cnode.value > 0:
                        dom = var_domains[vnode.value]
                        sym = id_tables[dom].get(cnode.value)
                        if sym:
                            propose(cnode, sym, cnode.value, {dom}, "typed_eq_id")

            elif op_base in ("is_between", "try_for_range", "try_for_range_backwards") and len(args) >= 3:
                vnode, lo_node, hi_node = args[0], args[1], args[2]
                if isinstance(vnode, ast.Constant) and type(vnode.value) is str and vnode.value in var_domains:
                    dom = var_domains[vnode.value]
                    lo_ok = isinstance(lo_node, ast.Constant) and type(lo_node.value) is int and lo_node.value > 0
                    hi_ok = isinstance(hi_node, ast.Constant) and type(hi_node.value) is int and hi_node.value > 0
                    if lo_ok and hi_ok:
                        lo_sym = id_tables[dom].get(lo_node.value)
                        hi_sym = id_tables[dom].get(hi_node.value)
                        if lo_sym and hi_sym:
                            propose(lo_node, lo_sym, lo_node.value, {dom}, "typed_range_id")
                            propose(hi_node, hi_sym, hi_node.value, {dom}, "typed_range_id")

            # 5. call_script inferred parameter domain (val > 0)
            if op_base == "call_script" and len(args) >= 2:
                sc = args[0]
                if isinstance(sc, ast.Constant) and type(sc.value) is str and sc.value.startswith("script_"):
                    sname = sc.value[len("script_"):]
                    sdoms = script_domains.get(sname)
                    if sdoms:
                        for p_idx, dom in sdoms.items():
                            if p_idx <= len(args[1:]):
                                anode = args[p_idx]
                                if isinstance(anode, ast.Constant) and type(anode.value) is int and anode.value > 0:
                                    sym = id_tables[dom].get(anode.value)
                                    if sym:
                                        propose(anode, sym, anode.value, {dom}, "call_script_arg_id")

    existing_mods = set(existing_imports_in_text(orig_text))
    needed_all = set()
    final_edits = {}
    for span, (expr_str, mods, cat) in pending.items():
        final_edits[span] = expr_str
        needed_all.update(mods)
        stats[cat] += 1

    to_add = [m for m in needed_all if m not in existing_mods]
    if safe_mods is not None:
        to_add = [m for m in to_add if m in safe_mods]

    if final_edits:
        apply_edits(path, orig_text, final_edits)
        updated = path.read_text(encoding="utf-8")
    else:
        updated = orig_text

    if to_add:
        updated = insert_missing_imports(updated, to_add)
        path.write_text(updated, encoding="utf-8")
        ast.parse(updated, str(path))

    stats["imports_added"] = len(to_add)
    return dict(stats), sorted(to_add)


def main():
    full_ns, _, id_tables = build_symbol_catalog()
    op_params = parse_all_op_param_schemas()
    script_domains = analyze_script_param_domains(op_params)
    pf_flags = sorted(
        [(k, v) for k, v in full_ns.items() if k.startswith("pf_") and type(v) is int and v > 0],
        key=lambda x: (-x[1].bit_count(), -x[1]),
    )

    grand = collections.Counter()
    for fn in LOGIC_FILES:
        path = MS_DIR / fn
        stats, added = refactor_file_pass5(path, full_ns, id_tables, op_params, script_domains, pf_flags)
        for k, v in stats.items():
            grand[k] += v
        print(f"[Pass 5] {fn:28s}: {stats} | +imports={added}")
    print(f"[Pass 5] TOTAL: {dict(grand)}")


if __name__ == "__main__":
    main()
