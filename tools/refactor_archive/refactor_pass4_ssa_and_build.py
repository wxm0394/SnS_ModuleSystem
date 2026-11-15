#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 4 Refactoring: Local Variable Naming (`:var_N` -> semantic names).

In M&B Warband `process_operations.py`, each `save_statement_block` compiles a
statement block with its own `local_vars = []`, mapping each local variable name
to `0..K-1` strictly by first appearance order. Any per-block 1-to-1 bijection
among local variable names therefore compiles to 100% identical bytecode.

Uses two tiers per statement block:
  - Tier 1: Native 1.010 structural/opcode-aligned local variable name transfer
  - Tier 2: Static Def-Use, `*_get_slot`, loop range bounds, LHS/RHS opcode signatures

Validates 100% `:var_N` removal across all 10 logic files.
"""

import ast
import collections
import difflib
import re
import sys
from pathlib import Path

from refactor_pass2_tables import (
    MS_DIR,
    apply_edits,
    compute_line_byte_offsets,
    node_byte_span,
)
from refactor_pass3_constants_slots import (
    LOGIC_FILES,
    align_blocks_for_file,
    ast_op_parts,
    block_statement_lists,
    build_symbol_catalog,
    extract_native_blocks,
    norm_op_key,
    ops_compatible,
    parse_op_param_schemas,
)

if str(MS_DIR) not in sys.path:
    sys.path.insert(0, str(MS_DIR))
import header_operations as _ho
from header_operations import lhs_operations as _raw_lhs_ops

LHS_OP_NAMES = {
    _k
    for _k, _v in vars(_ho).items()
    if isinstance(_v, int) and _v in _raw_lhs_ops
}


VAR_RE = re.compile(r"^:var_(\d+)$")

LHS_OP_DEFAULT_NAMES = {
    "get_player_agent_no": ":player_agent",
    "agent_get_troop_id": ":agent_troop",
    "agent_get_party_id": ":agent_party",
    "agent_get_team": ":agent_team",
    "agent_get_horse": ":agent_horse",
    "agent_get_wielded_item": ":wielded_item",
    "agent_get_entry_no": ":entry_no",
    "agent_get_class": ":agent_class",
    "agent_get_kill_count": ":kill_count",
    "agent_get_ammo": ":ammo",
    "store_agent_hit_points": ":hp",
    "store_troop_health": ":hp",
    "store_character_level": ":char_level",
    "store_skill_level": ":skill_level",
    "store_attribute_level": ":attr_level",
    "store_proficiency_level": ":prof_level",
    "store_troop_gold": ":gold",
    "troop_get_xp": ":troop_xp",
    "troop_get_inventory_capacity": ":inv_cap",
    "troop_get_inventory_slot": ":inv_item",
    "troop_get_inventory_slot_modifier": ":inv_imod",
    "troop_inventory_slot_get_item_amount": ":item_amount",
    "troop_inventory_slot_get_item_max_amount": ":item_max_amount",
    "troop_get_type": ":troop_type",
    "store_item_kind_count": ":item_count",
    "store_free_inventory_capacity": ":free_cap",
    "store_faction_of_party": ":faction_no",
    "store_troop_faction": ":faction_no",
    "store_faction_of_troop": ":faction_no",
    "store_relation": ":relation",
    "store_distance_to_party_from_party": ":distance",
    "get_distance_between_positions": ":distance",
    "store_random_in_range": ":rand_val",
    "store_random": ":rand_val",
    "store_current_hours": ":cur_hours",
    "store_current_day": ":cur_day",
    "store_time_of_day": ":time_of_day",
    "party_get_num_companions": ":party_size",
    "party_get_num_prisoners": ":prisoner_count",
    "party_get_num_companion_stacks": ":num_stacks",
    "party_get_num_prisoner_stacks": ":num_prisoner_stacks",
    "party_stack_get_troop_id": ":stack_troop",
    "party_stack_get_size": ":stack_size",
    "party_stack_get_num_wounded": ":num_wounded",
    "party_prisoner_stack_get_troop_id": ":prisoner_troop",
    "party_prisoner_stack_get_size": ":prisoner_size",
    "party_count_members_of_type": ":member_count",
    "party_count_companions_of_type": ":member_count",
    "party_count_prisoners_of_type": ":prisoner_count",
    "party_get_morale": ":morale",
    "party_get_cur_town": ":cur_town",
    "party_get_template_id": ":template_id",
    "party_get_battle_opponent": ":opponent_party",
    "party_get_attached_to": ":attached_party",
    "party_get_num_attached_parties": ":num_attached",
    "party_get_attached_party_with_rank": ":attached_party",
    "position_get_x": ":pos_x",
    "position_get_y": ":pos_y",
    "position_get_z": ":pos_z",
    "position_get_rotation_around_z": ":rot_z",
    "store_add": ":sum_val",
    "store_sub": ":diff_val",
    "store_mul": ":prod_val",
    "store_div": ":quot_val",
    "store_mod": ":mod_val",
    "store_and": ":bit_and",
    "store_or": ":bit_or",
    "store_min": ":min_val",
    "store_max": ":max_val",
    "store_sin": ":sin_val",
    "store_cos": ":cos_val",
    "store_sqrt": ":sqrt_val",
    "store_pow": ":pow_val",
    "store_troop_count_companions": ":companion_count",
    "store_party_size": ":party_size",
    "store_party_size_wo_prisoners": ":party_size",
    "store_num_regular_prisoners": ":num_prisoners",
    "party_get_skill_level": ":party_skill",
    "store_encountered_party": ":encountered_party",
    "store_encountered_party2": ":encountered_party2",
    "store_conversation_troop": ":talk_troop",
    "store_conversation_agent": ":talk_agent",
    "store_partner_faction": ":partner_faction",
    "store_mission_timer_a": ":timer_a",
    "store_mission_timer_b": ":timer_b",
    "store_mission_timer_c": ":timer_c",
    "store_trigger_param_1": ":trigger_param_1",
    "store_trigger_param_2": ":trigger_param_2",
    "store_trigger_param_3": ":trigger_param_3",
    "store_script_param_1": ":script_param_1",
    "store_script_param_2": ":script_param_2",
    "get_scene_boundaries": ":bound_val",
    "prop_instance_get_scene_prop_kind": ":prop_kind",
    "scene_prop_get_num_instances": ":num_instances",
    "scene_prop_get_instance": ":instance_no",
    "get_max_players": ":max_players",
    "entry_point_get_position": ":entry_pos",
    "store_num_parties_created": ":num_parties",
    "store_num_parties_destroyed": ":num_parties",
    "store_num_parties_of_template": ":num_parties",
}

RHS_PARAM_NAMES = {
    "<troop_id>": ":troop_no",
    "[troop_id]": ":troop_no",
    "<troop_id_1>": ":troop_no",
    "<troop_id_2>": ":troop_no",
    "<source_troop_id>": ":source_troop",
    "<target_troop_id>": ":target_troop",
    "<party_id>": ":party_no",
    "[party_id]": ":party_no",
    "<target_party_id>": ":target_party",
    "<destination party_id>": ":dest_party",
    "<party_no>": ":party_no",
    "<agent_id>": ":agent_no",
    "<item_id>": ":item_no",
    "<item_kind_id>": ":item_no",
    "<faction_id>": ":faction_no",
    "<faction_id_1>": ":faction_1",
    "<faction_id_2>": ":faction_2",
    "<quest_id>": ":quest_no",
    "<scene_id>": ":scene_no",
    "<scene_prop_id>": ":instance_no",
    "<prop_instance_id>": ":instance_no",
    "<position_no>": ":pos_no",
    "<overlay_id>": ":overlay_id",
    "<team_no>": ":team_no",
    "<skill_id>": ":skill_no",
    "<attribute_id>": ":attr_no",
    "<proficiency_no>": ":prof_no",
    "<party_template_id>": ":template_no",
    "<presentation_id>": ":prsnt_no",
    "<menu_id>": ":menu_no",
    "<sound_id>": ":sound_no",
    "<track_id>": ":track_no",
    "<mesh_id>": ":mesh_no",
    "<tableau_material_id>": ":tableau_no",
}


def sanitize_local_name(raw_name, fallback_idx):
    """Ensure name has form `:[a-zA-Z_][a-zA-Z0-9_]*` and is NOT `:var_N`."""
    if not raw_name or not isinstance(raw_name, str):
        return f":local_{fallback_idx}"
    body = raw_name[1:] if raw_name.startswith(":") else raw_name
    body = re.sub(r"[^a-zA-Z0-9_]+", "_", body).strip("_")
    body = re.sub(r"_+", "_", body)
    if not body or body[0].isdigit():
        body = f"v_{body}" if body else f"local_{fallback_idx}"
    res = f":{body}"
    if VAR_RE.match(res):
        return f":local_{fallback_idx}"
    return res


def slot_node_to_local(slot_node, dom):
    """Derive a clean local variable name from a slot AST node or domain."""
    if isinstance(slot_node, ast.Name):
        sname = slot_node.id
        for pfx in (
            "slot_troop_", "slot_party_", "slot_town_", "slot_castle_",
            "slot_village_", "slot_center_", "slot_faction_", "slot_quest_",
            "slot_agent_", "slot_item_", "slot_scene_", "slot_party_template_",
            "slot_lord_", "slot_lady_", "slot_",
        ):
            if sname.startswith(pfx):
                trimmed = sname[len(pfx):]
                if trimmed:
                    return f":{trimmed}"
        return f":{sname}"
    return f":{dom}_slot_val"


def infer_loop_var_name(lo_node, hi_node):
    """Infer loop index variable name for try_for_range / try_for_range_backwards."""
    hint = (ast.unparse(hi_node) + " " + ast.unparse(lo_node)).lower()
    rules = [
        ("town", ":cur_town"),
        ("castle", ":cur_castle"),
        ("village", ":cur_village"),
        ("center", ":cur_center"),
        ("lord", ":cur_lord"),
        ("kingdom_hero", ":cur_lord"),
        ("hero", ":cur_hero"),
        ("companion", ":cur_companion"),
        ("pretender", ":cur_pretender"),
        ("kingdom", ":cur_kingdom"),
        ("faction", ":cur_faction"),
        ("quest", ":cur_quest"),
        ("walker", ":walker_no"),
        ("troop", ":cur_troop"),
        ("item", ":cur_item"),
        ("good", ":cur_good"),
        ("party", ":cur_party"),
        ("slot", ":cur_slot"),
        ("skill", ":cur_skill"),
        ("banner", ":cur_banner"),
        ("mesh", ":cur_mesh"),
        ("entry", ":cur_entry"),
        ("agent", ":cur_agent"),
        ("num_stacks", ":i_stack"),
        ("stack", ":i_stack"),
    ]
    for kw, name in rules:
        if kw in hint:
            return name
    return ":i_loop"


def collect_block_vars_and_nodes(block_stmts):
    """Collect all local variable CST nodes and existing non-`:var_N` locals in a block."""
    var_n_nodes = collections.defaultdict(list)
    existing_locals = set()
    root = ast.Module(body=[ast.Expr(ast.List(elts=block_stmts, ctx=ast.Load()))], type_ignores=[])
    for n in ast.walk(root):
        if isinstance(n, ast.Constant) and type(n.value) is str and n.value.startswith(":"):
            if VAR_RE.match(n.value):
                var_n_nodes[n.value].append(n)
            else:
                existing_locals.add(n.value)
    return var_n_nodes, existing_locals


def collect_native_var_votes(sns_blocks, nat_by_key, nat_all, fname, full_ns):
    """Collect Tier 1 Native local variable name votes keyed by id(block_stmts)."""
    aligned_pairs = align_blocks_for_file(fname, sns_blocks, nat_by_key, nat_all, full_ns)
    votes_by_block = {}

    for s_stmts, n_stmts in aligned_pairs:
        s_keys = [norm_op_key(s) for s in s_stmts]
        n_keys = [norm_op_key(s) for s in n_stmts]
        sm = difflib.SequenceMatcher(None, s_keys, n_keys)
        bvotes = collections.defaultdict(collections.Counter)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                iter_pairs = zip(s_stmts[i1:i2], n_stmts[j1:j2])
            elif tag == "replace" and (i2 - i1) == (j2 - j1):
                iter_pairs = zip(s_stmts[i1:i2], n_stmts[j1:j2])
            else:
                continue
            for st_s, st_n in iter_pairs:
                if not (isinstance(st_s, ast.Tuple) and isinstance(st_n, ast.Tuple)):
                    continue
                if not ops_compatible(norm_op_key(st_s), norm_op_key(st_n)):
                    continue
                if len(st_s.elts) != len(st_n.elts):
                    continue
                for a_s, a_n in zip(st_s.elts[1:], st_n.elts[1:]):
                    if (
                        isinstance(a_s, ast.Constant)
                        and type(a_s.value) is str
                        and VAR_RE.match(a_s.value)
                        and isinstance(a_n, ast.Constant)
                        and type(a_n.value) is str
                        and a_n.value.startswith(":")
                        and not VAR_RE.match(a_n.value)
                    ):
                        bvotes[a_s.value][a_n.value] += 1
        if bvotes:
            votes_by_block[id(s_stmts)] = bvotes
    return votes_by_block


def infer_def_use_candidates(block_stmts, var_n_set, op_params, sibling_hints=None):
    """Run static Def-Use + opcode/slot signature inference inside one statement block."""
    lhs_cands = {}
    rhs_cands = {}

    def walk_stmts(stmts):
        for stmt in stmts:
            if not isinstance(stmt, ast.Tuple) or not stmt.elts:
                continue
            _, op_base, _, _ = ast_op_parts(stmt)
            if not op_base:
                continue
            args = stmt.elts[1:]

            # Helper for checking a `:var_N` argument
            def is_target_var(arg):
                return isinstance(arg, ast.Constant) and type(arg.value) is str and arg.value in var_n_set

            # Loops
            if op_base in ("try_for_range", "try_for_range_backwards") and len(args) >= 3:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    lhs_cands[args[0].value] = infer_loop_var_name(args[1], args[2])
            elif op_base == "try_for_agents" and len(args) >= 1:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    lhs_cands[args[0].value] = ":cur_agent"
            elif op_base == "try_for_parties" and len(args) >= 1:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    lhs_cands[args[0].value] = ":cur_party"

            # Explicit script/trigger params with index
            elif op_base == "store_script_param" and len(args) >= 2:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    if isinstance(args[1], ast.Constant) and type(args[1].value) is int:
                        lhs_cands[args[0].value] = f":script_param_{args[1].value}"
                    else:
                        lhs_cands[args[0].value] = ":script_param"
            elif op_base == "store_trigger_param" and len(args) >= 2:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    if isinstance(args[1], ast.Constant) and type(args[1].value) is int:
                        lhs_cands[args[0].value] = f":trigger_param_{args[1].value}"
                    else:
                        lhs_cands[args[0].value] = ":trigger_param"

            # *_get_slot(dst, obj, slot_no)
            elif op_base.endswith("_get_slot") and len(args) >= 3:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    dom = op_base[:-len("_get_slot")]
                    lhs_cands[args[0].value] = slot_node_to_local(args[2], dom)

            # assign(dst, val)
            elif op_base == "assign" and len(args) >= 2:
                if is_target_var(args[0]) and args[0].value not in lhs_cands:
                    rhs = args[1]
                    if isinstance(rhs, ast.Constant) and type(rhs.value) is str and rhs.value.startswith("$"):
                        gname = rhs.value[1:]
                        if gname.startswith("g_"):
                            gname = gname[2:]
                        lhs_cands[args[0].value] = f":{gname}" if gname else ":global_val"
                    elif isinstance(rhs, ast.Name) and re.match(r"^reg\d+$", rhs.id):
                        lhs_cands[args[0].value] = f":{rhs.id}_val"
                    else:
                        lhs_cands[args[0].value] = ":tmp_val"

            # General LHS ops table / overlays
            elif args and is_target_var(args[0]) and (op_base in LHS_OP_DEFAULT_NAMES or op_base in LHS_OP_NAMES):
                if args[0].value not in lhs_cands:
                    if op_base in LHS_OP_DEFAULT_NAMES:
                        lhs_cands[args[0].value] = LHS_OP_DEFAULT_NAMES[op_base]
                    elif op_base.startswith("create_") and "overlay" in op_base:
                        lhs_cands[args[0].value] = ":overlay_id"
                    elif op_base.startswith("store_"):
                        lhs_cands[args[0].value] = f":{op_base[len('store_'):]}"
                    else:
                        lhs_cands[args[0].value] = ":dest_val"

            # RHS parameter inference
            plist = op_params.get(op_base)
            if plist:
                for p_i, arg in enumerate(args):
                    if p_i >= len(plist):
                        break
                    if is_target_var(arg) and arg.value not in rhs_cands:
                        ptag = plist[p_i]
                        if ptag in RHS_PARAM_NAMES:
                            rhs_cands[arg.value] = RHS_PARAM_NAMES[ptag]

    walk_stmts(block_stmts)

    final_cands = {}
    for v in var_n_set:
        m = VAR_RE.match(v)
        v_idx = int(m.group(1)) if m else 0
        # Prefer LHS unless LHS is generic (:tmp_val / :dest_val) and RHS or sibling hint is specific
        cand = lhs_cands.get(v)
        if (not cand or cand in (":tmp_val", ":dest_val")) and sibling_hints and v in sibling_hints:
            cand = sibling_hints[v]
        if (not cand or cand in (":tmp_val", ":dest_val")) and v in rhs_cands:
            cand = rhs_cands[v]
        if not cand:
            cand = f":local_{v_idx}"
        final_cands[v] = sanitize_local_name(cand, v_idx)
    return final_cands


def block_pair_prefix(key):
    """Map condition/consequence companion block keys to a shared pair id for fallback hints."""
    kind = key[0]
    if kind in ("dlg", "trig", "mt_trig", "shared_mt_trig"):
        return key[:-1], key[-1]
    if kind in ("menu_opt_cond", "menu_opt_conseq"):
        return ("menu_opt", key[1], key[2]), (0 if kind == "menu_opt_cond" else 1)
    return None, None


def refactor_file_pass4(path: Path, full_ns, op_params):
    orig_text = path.read_text(encoding="utf-8")
    raw_bytes = orig_text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    _, sns_blocks = block_statement_lists(path, orig_text)

    nat_by_key, nat_all = extract_native_blocks(path.name)
    votes_by_block = collect_native_var_votes(sns_blocks, nat_by_key, nat_all, path.name, full_ns)

    # First verify every `:var_\d+` in the file is inside one of our extracted statement blocks
    all_raw_var_matches = re.findall(r":var_\d+", orig_text)
    block_var_nodes = {}
    block_existing_locals = {}
    seen_spans = set()
    for key, stmts in sns_blocks:
        vnodes, existing = collect_block_vars_and_nodes(stmts)
        block_var_nodes[id(stmts)] = vnodes
        block_existing_locals[id(stmts)] = existing
        for nodes in vnodes.values():
            for n in nodes:
                seen_spans.add(node_byte_span(n, offsets))

    assert len(seen_spans) == len(all_raw_var_matches), (
        f"{path.name}: extracted block var_N nodes ({len(seen_spans)}) != raw count ({len(all_raw_var_matches)})"
    )

    # Order blocks so conditions run before consequences (allows safe weak naming hints)
    paired_cond_maps = {}
    edits = {}
    stats = collections.Counter()

    # Sort blocks so condition sub-blocks (smaller sub_idx) run before consequence sub-blocks
    def sort_key(item):
        key, _ = item
        p, sub = block_pair_prefix(key)
        return (str(p or key), sub if sub is not None else 0)

    ordered_blocks = sorted(sns_blocks, key=sort_key)

    for key, stmts in ordered_blocks:
        bid = id(stmts)
        vnodes = block_var_nodes[bid]
        if not vnodes:
            continue
        used = set(block_existing_locals[bid])
        bvotes = votes_by_block.get(bid, {})

        pair_pfx, sub_idx = block_pair_prefix(key)
        sibling_hints = paired_cond_maps.get(pair_pfx) if pair_pfx is not None else None

        var_keys_sorted = sorted(vnodes.keys(), key=lambda s: int(VAR_RE.match(s).group(1)))
        defuse_cands = infer_def_use_candidates(stmts, set(var_keys_sorted), op_params, sibling_hints=sibling_hints)

        mapping = {}
        for old_var in var_keys_sorted:
            v_idx = int(VAR_RE.match(old_var).group(1))
            chosen_raw = None
            tier = "defuse"
            if old_var in bvotes and bvotes[old_var]:
                top_nat, _ = bvotes[old_var].most_common(1)[0]
                chosen_raw = sanitize_local_name(top_nat, v_idx)
                tier = "native"
            else:
                chosen_raw = defuse_cands[old_var]

            cand = chosen_raw
            suffix = 2
            while cand in used:
                cand = f"{chosen_raw}_{suffix}"
                suffix += 1
            used.add(cand)
            mapping[old_var] = cand
            stats[f"vars_{tier}"] += 1

        # Bijection sanity checks
        assert len(mapping) == len(var_keys_sorted)
        assert len(set(mapping.values())) == len(var_keys_sorted)
        assert set(mapping.values()).isdisjoint(block_existing_locals[bid])

        if pair_pfx is not None and sub_idx in (0, 2, 3):  # cond positions
            paired_cond_maps[pair_pfx] = dict(mapping)

        for old_var, nodes in vnodes.items():
            new_var = mapping[old_var]
            for n in nodes:
                span = node_byte_span(n, offsets)
                quote = chr(raw_bytes[span[0]])
                if quote not in ('"', "'"):
                    quote = '"'
                edits[span] = f"{quote}{new_var}{quote}"
                stats["occs_renamed"] += 1

    apply_edits(path, orig_text, edits)

    new_text = path.read_text(encoding="utf-8")
    leftovers = re.findall(r":var_\d+", new_text)
    assert len(leftovers) == 0, f"{path.name}: {len(leftovers)} :var_N still remain!"
    return dict(stats)


def write_process_all():
    """Generate single-process build runner /home/wxm/SnS_ModuleSystem/process_all.py."""
    content = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Single-process build runner for Solid & Shade ModuleSystem.

Executes all 28 `process_*.py` build scripts sequentially inside one Python 3
interpreter, clearing generated `ID_*` / `module_*` caches between steps so
newly generated ID headers are always picked up cleanly.
"""

import importlib
import runpy
import sys
import time
from pathlib import Path

MS_DIR = Path(__file__).resolve().parent

PROCESS_SCRIPTS = [
    "process_init.py",
    "process_global_variables.py",
    "process_strings.py",
    "process_skills.py",
    "process_music.py",
    "process_animations.py",
    "process_meshes.py",
    "process_sounds.py",
    "process_skins.py",
    "process_map_icons.py",
    "process_factions.py",
    "process_items.py",
    "process_scenes.py",
    "process_troops.py",
    "process_particle_sys.py",
    "process_scene_props.py",
    "process_tableau_materials.py",
    "process_presentations.py",
    "process_party_tmps.py",
    "process_parties.py",
    "process_quests.py",
    "process_info_pages.py",
    "process_scripts.py",
    "process_mission_tmps.py",
    "process_game_menus.py",
    "process_simple_triggers.py",
    "process_dialogs.py",
    "process_global_variables_unused.py",
]


def main():
    t0 = time.perf_counter()
    ms_str = str(MS_DIR)
    if ms_str not in sys.path:
        sys.path.insert(0, ms_str)

    for script in PROCESS_SCRIPTS:
        script_path = MS_DIR / script
        if not script_path.exists():
            raise FileNotFoundError(f"Missing build script: {script_path}")
        # Invalidate mutable ID_* and module_* modules between steps in case an ID file was regenerated
        for mod_name in list(sys.modules):
            if mod_name.startswith(("ID_", "module_")) and mod_name != "module_info":
                del sys.modules[mod_name]
        importlib.invalidate_caches()
        runpy.run_path(str(script_path), run_name="__main__")

    elapsed = time.perf_counter() - t0
    print(f"=== SnS Single-Process Build Complete in {elapsed:.2f}s ===")


if __name__ == "__main__":
    main()
'''
    p = MS_DIR / "process_all.py"
    p.write_text(content, encoding="utf-8")
    p.chmod(0o755)
    print(f"[Pass 4] Generated {p}")


def update_build_module_sh():
    """Update build_module.sh to invoke single-process `python3 -B process_all.py`."""
    content = """#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 -B process_all.py
"""
    p = MS_DIR / "build_module.sh"
    p.write_text(content, encoding="utf-8")
    p.chmod(0o755)
    print(f"[Pass 4] Updated {p}")


def main():
    full_ns, _, _ = build_symbol_catalog()
    op_params = parse_op_param_schemas()

    grand = collections.Counter()
    for fn in LOGIC_FILES:
        path = MS_DIR / fn
        stats = refactor_file_pass4(path, full_ns, op_params)
        for k, v in stats.items():
            grand[k] += v
        print(f"[Pass 4] {fn:28s}: {stats}")
    print(f"[Pass 4] TOTAL: {dict(grand)}")

    write_process_all()
    update_build_module_sh()


if __name__ == "__main__":
    main()
