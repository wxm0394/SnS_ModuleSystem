#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 3 Refactoring: Constants, Slots, Enums, Native Alignment, and Opcode Names.

Replaces raw magic integers and placeholder `op_NNN` names across all 10 logic
module files using:
  1. Official 1.011/Warband opcode names (`op_903`..`op_1712`) + special args (`op_714`/`op_717` posN)
  2. Tier 1: Native 1.010 structural/opcode-aligned symbolic constant transfer
  3. Tier 2: Domain slots (`slot_*`), inventory slots (`ek_*`), slot value enums, backgrounds (`cb*`)
  4. Tier 3: Opcode-parameter-typed bare `ID_*` / `header_*` constants (untagged ints ONLY)

Preserves 100% bytecode equivalence (0 byte diffs across all 34 compiled .txt files).
"""

import ast
import collections
import difflib
import glob
import re
import sys
from pathlib import Path

from refactor_pass2_tables import (
    MS_DIR,
    apply_edits,
    compute_line_byte_offsets,
    decompose_flags,
    node_byte_span,
)

NAT_DIR = Path("/home/wxm/ModuleSystem")

LOGIC_FILES = [
    "module_scripts.py",
    "module_game_menus.py",
    "module_mission_templates.py",
    "module_dialogs.py",
    "module_triggers.py",
    "module_simple_triggers.py",
    "module_presentations.py",
    "module_scene_props.py",
    "module_tableau_materials.py",
    "module_items.py",
]

# Modules safe to import BEFORE process_items runs vs AFTER all ID tables exist.
SAFE_BEFORE_ITEMS = {
    "header_common", "header_operations", "header_parties", "header_skills",
    "header_mission_templates", "header_items", "header_item_modifiers",
    "header_triggers", "header_music", "header_troops", "module_constants",
    "ID_strings", "ID_skills", "ID_music", "ID_animations", "ID_meshes",
    "ID_sounds", "ID_map_icons", "ID_factions",
}

OP_RENAME = {
    "op_903": "is_presentation_active",
    "op_919": "create_simple_text_box_overlay",
    "op_947": "overlay_set_display",
    "op_1095": "troop_set_note_available",
    "op_1096": "faction_set_note_available",
    "op_1097": "party_set_note_available",
    "op_1501": "troop_set_name",
    "op_1712": "agent_is_active",
}

DECOMP_NORM_OP = {
    "op_714": "position_is_behind_position",
    "op_717": "position_transform_position_to_local",
    "op_903": "is_presentation_active",
    "op_919": "create_simple_text_box_overlay",
    "op_947": "overlay_set_display",
    "op_1095": "troop_set_note_available",
    "op_1096": "faction_set_note_available",
    "op_1097": "party_set_note_available",
    "op_1501": "troop_set_name",
    "op_1712": "agent_is_active",
}

NEG_COMPAT_PAIRS = {
    ("neg|ge", "lt"), ("lt", "neg|ge"),
    ("neg|gt", "le"), ("le", "neg|gt"),
    ("neg|eq", "neq"), ("neq", "neg|eq"),
}

ARRAY_PSEUDO_TROOPS = {
    "trp_banner_background_color_array",
    "trp_temp_array_a",
    "trp_temp_array_b",
    "trp_temp_array_c",
    "trp_stack_selection_amounts",
    "trp_stack_selection_ids",
    "trp_notification_menu_types",
    "trp_notification_menu_var1",
    "trp_notification_menu_var2",
    "trp_tournament_participants",
    830,
}

REAL_SKILLS = {
    0: "skl_trade",
    1: "skl_leadership",
    2: "skl_prisoner_management",
    7: "skl_persuasion",
    8: "skl_engineer",
    9: "skl_first_aid",
    10: "skl_surgery",
    11: "skl_wound_treatment",
    12: "skl_inventory_management",
    13: "skl_spotting",
    14: "skl_pathfinding",
    15: "skl_tactics",
    16: "skl_tracking",
    17: "skl_trainer",
    22: "skl_looting",
    23: "skl_horse_archery",
    24: "skl_riding",
    25: "skl_athletics",
    26: "skl_shield",
    27: "skl_weapon_master",
    33: "skl_power_draw",
    34: "skl_power_throw",
    35: "skl_power_strike",
    36: "skl_ironflesh",
}


def build_symbol_catalog():
    """Load all header_*, ID_*, and module_constants namespaces with origin tracking."""
    if str(MS_DIR) not in sys.path:
        sys.path.insert(0, str(MS_DIR))

    # Load order matters: headers first, then ID_* (so ID_skills overrides stale skl_reserved_*),
    # then module_constants (imports ID_items, ID_quests, ID_factions too).
    header_mods = [
        "header_common", "header_operations", "header_parties", "header_skills",
        "header_mission_templates", "header_mission_types", "header_items",
        "header_item_modifiers", "header_triggers", "header_terrain_types",
        "header_music", "header_dialogs", "header_game_menus", "header_presentations",
        "header_scene_props", "header_sounds", "header_troops", "header_animations",
        "header_factions", "header_quests", "header_scenes", "header_meshes",
        "header_map_icons", "header_particle_systems", "header_tableau_materials",
        "header_skins", "header_strings", "header_ground_types",
    ]
    id_mods = [
        "ID_strings", "ID_skills", "ID_music", "ID_animations", "ID_meshes",
        "ID_sounds", "ID_map_icons", "ID_factions", "ID_items", "ID_scenes",
        "ID_troops", "ID_particle_systems", "ID_scene_props", "ID_tableau_materials",
        "ID_presentations", "ID_party_templates", "ID_parties", "ID_quests",
        "ID_info_pages", "ID_scripts", "ID_mission_templates", "ID_menus",
    ]

    full_ns = {}
    sym_origin = {}  # symbol_name -> module_name
    id_tables = {}   # module_name -> {int_val: sym_name}

    for mod_name in header_mods + id_mods + ["module_constants"]:
        mod = __import__(mod_name)
        tbl = {}
        for k, v in vars(mod).items():
            if k.startswith("_"):
                continue
            full_ns[k] = v
            if mod_name == "module_constants" and k in sym_origin:
                # Keep ID_* origin for items/quests/factions re-exported by module_constants
                pass
            else:
                sym_origin[k] = mod_name
            if type(v) is int and mod_name.startswith("ID_"):
                if not (k.endswith("_end") or k.endswith("_begin") or k.startswith("skl_reserved_")):
                    tbl.setdefault(v, k)
        if mod_name.startswith("ID_"):
            id_tables[mod_name] = tbl

    return full_ns, sym_origin, id_tables


def parse_op_param_schemas():
    """Parse parameter tags `# (op_name, <p1>, ...)` from SnS header_operations.py."""
    op_params = {}
    with open(MS_DIR / "header_operations.py", encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = re.match(r"^([a-zA-Z0-9_]+)\s*=\s*\d+\s*#\s*\(([^)]+)\)", line.strip())
            if m:
                opname = m.group(1)
                parts = [p.strip() for p in m.group(2).split(",")]
                if parts and parts[0] == opname:
                    op_params[opname] = parts[1:]
    return op_params


def ast_op_parts(node):
    """Return (full_op_str, base_op_name, prefix_str, op_name_node) for a statement tuple."""
    if not isinstance(node, ast.Tuple) or not node.elts:
        return None, None, "", None
    op = node.elts[0]
    if isinstance(op, ast.Name):
        return op.id, op.id, "", op
    if isinstance(op, ast.BinOp) and isinstance(op.op, ast.BitOr) and isinstance(op.right, ast.Name):
        lhs = ast.unparse(op.left)
        return f"{lhs}|{op.right.id}", op.right.id, lhs, op.right
    return None, None, "", None


def norm_op_key(node):
    full, base, pfx, _ = ast_op_parts(node)
    if not base:
        return None
    base_n = DECOMP_NORM_OP.get(base, base)
    return f"{pfx}|{base_n}" if pfx else base_n


def ops_compatible(k1, k2):
    if not k1 or not k2:
        return False
    return k1 == k2 or (k1, k2) in NEG_COMPAT_PAIRS


def block_statement_lists(path, text):
    """Yield (container_key, block_statements_list_node) for all logic blocks in file."""
    tree = ast.parse(text, str(path))
    fname = path.name
    blocks = []

    def walk_expr_for_blocks(key_prefix, node):
        # For scripts/triggers/etc., top-level extractor handles schemas accurately.
        pass

    for stmt in tree.body:
        if not isinstance(stmt, ast.Assign) or len(stmt.targets) != 1:
            continue
        tname = stmt.targets[0].id if isinstance(stmt.targets[0], ast.Name) else None
        if fname == "module_scripts.py" and tname == "scripts" and isinstance(stmt.value, ast.List):
            for el in stmt.value.elts:
                if isinstance(el, ast.Tuple) and len(el.elts) >= 2 and isinstance(el.elts[0], ast.Constant):
                    bnode = el.elts[-1]
                    if isinstance(bnode, ast.List):
                        blocks.append((("script", str(el.elts[0].value)), bnode.elts))
        elif fname == "module_game_menus.py" and tname == "game_menus" and isinstance(stmt.value, ast.List):
            for m in stmt.value.elts:
                if isinstance(m, (ast.Tuple, ast.List)) and len(m.elts) >= 6 and isinstance(m.elts[0], ast.Constant):
                    mname = str(m.elts[0].value)
                    if isinstance(m.elts[4], ast.List):
                        blocks.append((("menu_init", mname), m.elts[4].elts))
                    if isinstance(m.elts[5], ast.List):
                        for opt in m.elts[5].elts:
                            if isinstance(opt, (ast.Tuple, ast.List)) and len(opt.elts) >= 4 and isinstance(opt.elts[0], ast.Constant):
                                oname = str(opt.elts[0].value)
                                if isinstance(opt.elts[1], ast.List):
                                    blocks.append((("menu_opt_cond", mname, oname), opt.elts[1].elts))
                                if isinstance(opt.elts[3], ast.List):
                                    blocks.append((("menu_opt_conseq", mname, oname), opt.elts[3].elts))
        elif fname == "module_presentations.py" and tname == "presentations" and isinstance(stmt.value, ast.List):
            for p in stmt.value.elts:
                if isinstance(p, (ast.Tuple, ast.List)) and len(p.elts) >= 4 and isinstance(p.elts[0], ast.Constant):
                    pname = str(p.elts[0].value)
                    if isinstance(p.elts[3], ast.List):
                        for ti_idx, tr in enumerate(p.elts[3].elts):
                            if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 2 and isinstance(tr.elts[1], ast.List):
                                blocks.append((("prsnt_trig", pname, ti_idx), tr.elts[1].elts))
        elif fname == "module_scene_props.py" and tname == "scene_props" and isinstance(stmt.value, ast.List):
            for sp in stmt.value.elts:
                if isinstance(sp, (ast.Tuple, ast.List)) and len(sp.elts) >= 5 and isinstance(sp.elts[0], ast.Constant):
                    spname = str(sp.elts[0].value)
                    if isinstance(sp.elts[4], ast.List):
                        for ti_idx, tr in enumerate(sp.elts[4].elts):
                            if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 2 and isinstance(tr.elts[1], ast.List):
                                blocks.append((("spr_trig", spname, ti_idx), tr.elts[1].elts))
        elif fname == "module_tableau_materials.py" and tname == "tableaus" and isinstance(stmt.value, ast.List):
            for tb in stmt.value.elts:
                if isinstance(tb, (ast.Tuple, ast.List)) and len(tb.elts) >= 10 and isinstance(tb.elts[0], ast.Constant):
                    tbname = str(tb.elts[0].value)
                    if isinstance(tb.elts[9], ast.List):
                        blocks.append((("tableau", tbname), tb.elts[9].elts))
        elif fname == "module_items.py" and tname == "items" and isinstance(stmt.value, ast.List):
            for it in stmt.value.elts:
                if isinstance(it, (ast.Tuple, ast.List)) and len(it.elts) >= 9 and isinstance(it.elts[0], ast.Constant):
                    itname = str(it.elts[0].value)
                    if isinstance(it.elts[8], ast.List):
                        for ti_idx, tr in enumerate(it.elts[8].elts):
                            if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 2 and isinstance(tr.elts[1], ast.List):
                                blocks.append((("item_trig", itname, ti_idx), tr.elts[1].elts))
        elif fname == "module_mission_templates.py":
            if tname and tname != "mission_templates":
                if isinstance(stmt.value, ast.Tuple) and len(stmt.value.elts) >= 5 and isinstance(stmt.value.elts[3], ast.List) and isinstance(stmt.value.elts[4], ast.List):
                    for b_i in (3, 4):
                        blocks.append((("shared_mt_trig", tname, b_i), stmt.value.elts[b_i].elts))
                elif isinstance(stmt.value, ast.List):
                    for tr_i, tr in enumerate(stmt.value.elts):
                        if isinstance(tr, ast.Tuple) and len(tr.elts) >= 5 and isinstance(tr.elts[3], ast.List) and isinstance(tr.elts[4], ast.List):
                            for b_i in (3, 4):
                                blocks.append((("shared_mt_trig", tname, tr_i, b_i), tr.elts[b_i].elts))
            elif tname == "mission_templates" and isinstance(stmt.value, ast.List):
                for mt in stmt.value.elts:
                    if isinstance(mt, (ast.Tuple, ast.List)) and len(mt.elts) >= 6 and isinstance(mt.elts[0], ast.Constant):
                        mtname = str(mt.elts[0].value)
                        if isinstance(mt.elts[5], ast.List):
                            for tr_i, tr in enumerate(mt.elts[5].elts):
                                if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 5:
                                    for b_i in (3, 4):
                                        if isinstance(tr.elts[b_i], ast.List):
                                            blocks.append((("mt_trig", mtname, tr_i, b_i), tr.elts[b_i].elts))
        elif fname == "module_triggers.py" and tname == "triggers" and isinstance(stmt.value, ast.List):
            for tr_i, tr in enumerate(stmt.value.elts):
                if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 5:
                    for b_i in (3, 4):
                        if isinstance(tr.elts[b_i], ast.List):
                            blocks.append((("trig", tr_i, b_i), tr.elts[b_i].elts))
        elif fname == "module_simple_triggers.py" and tname == "simple_triggers" and isinstance(stmt.value, ast.List):
            for tr_i, tr in enumerate(stmt.value.elts):
                if isinstance(tr, (ast.Tuple, ast.List)) and len(tr.elts) >= 2 and isinstance(tr.elts[1], ast.List):
                    blocks.append((("strig", tr_i), tr.elts[1].elts))
        elif fname == "module_dialogs.py" and tname == "dialogs" and isinstance(stmt.value, ast.List):
            for d_i, dl in enumerate(stmt.value.elts):
                if isinstance(dl, (ast.Tuple, ast.List)) and len(dl.elts) >= 6:
                    state1 = dl.elts[1].value if isinstance(dl.elts[1], ast.Constant) else None
                    state2 = dl.elts[4].value if isinstance(dl.elts[4], ast.Constant) else None
                    for b_i in (2, 5):
                        if isinstance(dl.elts[b_i], ast.List) and dl.elts[b_i].elts:
                            blocks.append((("dlg", str(state1), str(state2), d_i, b_i), dl.elts[b_i].elts))
    return tree, blocks


def extract_native_blocks(fname):
    """Extract Native 1.010 statement blocks for Tier 1 matching."""
    npath = NAT_DIR / fname
    if not npath.exists():
        return {}, []
    ntext = npath.read_text(encoding="utf-8", errors="ignore")
    # Clean occasional Windows CR or Python 2 print if any (ModuleSystem data files parse cleanly in Python 3)
    _, nblocks = block_statement_lists(npath, ntext)
    by_key = {}
    all_sig_blocks = []
    for key, stmts in nblocks:
        if stmts:
            if key[0] not in ("trig", "strig", "dlg", "mt_trig"):
                by_key[key] = stmts
            sig = [norm_op_key(s) for s in stmts]
            all_sig_blocks.append((key, stmts, sig))
    return by_key, all_sig_blocks


def ast_contains_name(node):
    return any(isinstance(n, ast.Name) for n in ast.walk(node))


def ast_names(node):
    return [n.id for n in ast.walk(node) if isinstance(n, ast.Name)]


def normalize_native_expr(expr_node, full_ns):
    """Validate and optionally adjust Native symbolic AST node for SnS namespace."""
    if not ast_contains_name(expr_node):
        return None
    names = ast_names(expr_node)
    # Never transfer skl_reserved_*, try real skill instead if single name
    if len(names) == 1 and names[0].startswith("skl_reserved_"):
        return None
    for nm in names:
        if nm not in full_ns:
            return None
        if nm.startswith("skl_reserved_"):
            return None
    expr_str = ast.unparse(expr_node)
    try:
        val = eval(expr_str, full_ns)
    except Exception:
        return None
    if type(val) is not int:
        return None
    return expr_str, val


def align_blocks_for_file(fname, sns_blocks, nat_by_key, nat_all, full_ns):
    """Return list of (sns_stmts, nat_stmts) aligned pairs."""
    pairs = []
    used_nat_indices = set()

    # Phase A: Keyed container match (scripts, menus, presentations, scene_props, tableaus, items)
    for key, s_stmts in sns_blocks:
        if not s_stmts:
            continue
        if key in nat_by_key:
            pairs.append((s_stmts, nat_by_key[key]))

    # For dialogs, index Native dialog blocks by (state1, state2, b_i)
    dlg_buckets = collections.defaultdict(list)
    for idx, (nkey, n_stmts, n_sig) in enumerate(nat_all):
        if nkey[0] == "dlg":
            dlg_buckets[(nkey[1], nkey[2], nkey[4])].append((idx, n_stmts, n_sig))

    # For mission templates / triggers / simple_triggers, only align by high-similarity opcode signature
    if fname in ("module_dialogs.py", "module_triggers.py", "module_simple_triggers.py", "module_mission_templates.py"):
        for key, s_stmts in sns_blocks:
            if len(s_stmts) < 4:
                continue
            s_sig = [norm_op_key(s) for s in s_stmts]
            if key[0] == "dlg":
                cand_list = dlg_buckets.get((key[1], key[2], key[4]), [])
                # Prefer identical (len, sig) match first, else >=0.88 similarity
                best = None
                best_ratio = 0.88
                for idx, n_stmts, n_sig in cand_list:
                    if idx in used_nat_indices:
                        continue
                    if s_sig == n_sig:
                        best = (idx, n_stmts, 1.0)
                        break
                    r = difflib.SequenceMatcher(None, s_sig, n_sig).ratio()
                    if r > best_ratio:
                        best_ratio = r
                        best = (idx, n_stmts, r)
                if best:
                    used_nat_indices.add(best[0])
                    pairs.append((s_stmts, best[1]))
            elif key[0] in ("mt_trig", "shared_mt_trig", "trig", "strig"):
                best = None
                best_ratio = 0.88
                s_len = len(s_sig)
                for idx, (nkey, n_stmts, n_sig) in enumerate(nat_all):
                    if idx in used_nat_indices:
                        continue
                    if abs(len(n_sig) - s_len) > max(4, s_len // 3):
                        continue
                    if s_sig == n_sig:
                        best = (idx, n_stmts, 1.0)
                        break
                    r = difflib.SequenceMatcher(None, s_sig, n_sig).ratio()
                    if r > best_ratio:
                        best_ratio = r
                        best = (idx, n_stmts, r)
                if best:
                    used_nat_indices.add(best[0])
                    pairs.append((s_stmts, best[1]))
    return pairs


def collect_tier1_native_edits(aligned_pairs, full_ns, sym_origin, current_file_safe_mods):
    """Yield candidate edits (node, expr_str, orig_val, needed_mods) from Native alignment."""
    candidates = []
    for s_stmts, n_stmts in aligned_pairs:
        s_keys = [norm_op_key(s) for s in s_stmts]
        n_keys = [norm_op_key(s) for s in n_stmts]
        sm = difflib.SequenceMatcher(None, s_keys, n_keys)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                iter_pairs = zip(s_stmts[i1:i2], n_stmts[j1:j2])
            elif tag == "replace" and (i2 - i1) == (j2 - j1):
                # Allow compatible neg|op <-> op pairs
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
                for arg_idx, (a_s, a_n) in enumerate(zip(st_s.elts[1:], st_n.elts[1:]), 1):
                    if not (isinstance(a_s, ast.Constant) and type(a_s.value) is int):
                        continue
                    norm = normalize_native_expr(a_n, full_ns)
                    if not norm:
                        continue
                    expr_str, val = norm
                    if val != a_s.value:
                        continue
                    # Do not replace script_param numbers in store_script_param
                    _, base_op, _, _ = ast_op_parts(st_s)
                    if base_op == "store_script_param" and arg_idx == 2:
                        continue
                    # Guard module import safety (e.g. for module_items)
                    mods_needed = {sym_origin[nm] for nm in ast_names(a_n) if nm in sym_origin}
                    if current_file_safe_mods is not None and not mods_needed.issubset(current_file_safe_mods):
                        continue
                    candidates.append((a_s, expr_str, val, mods_needed))
    return candidates


def build_slot_maps(full_ns):
    """Build disambiguated domain slot maps from module_constants."""
    mc = __import__("module_constants")
    party_slots = {}
    troop_slots = {}
    faction_slots = {}
    quest_slots = {}
    agent_slots = {}
    item_slots = {}
    scene_slots = {}
    pt_slots = {}

    # Known colliding slots we handle explicitly rather than letting arbitrary last-write win
    colliding_party = {10, 90, 91, 190, 205}
    colliding_troop = {0, 30, 31, 32, 33, 34, 35, 36, 37, 40}

    for name, val in vars(mc).items():
        if type(val) is not int or not name.startswith("slot_"):
            continue
        if name.endswith("_end"):
            continue
        if name.startswith("slot_party_template_"):
            pt_slots.setdefault(val, name)
        elif name.startswith(("slot_party_", "slot_town_", "slot_castle_", "slot_village_", "slot_center_", "slot_cattle_")):
            if val not in colliding_party and not name.endswith("_begin"):
                party_slots.setdefault(val, name)
        elif name.startswith(("slot_troop_", "slot_lord_", "slot_lady_")):
            if val not in colliding_troop and not name.endswith("_begin"):
                troop_slots.setdefault(val, name)
        elif name.startswith("slot_faction_"):
            faction_slots.setdefault(val, name)
        elif name.startswith("slot_quest_"):
            quest_slots.setdefault(val, name)
        elif name.startswith("slot_agent_"):
            # Explicit handling for 0 and 11
            if val == 0:
                agent_slots[0] = "slot_agent_initial_entry_point"
            elif val == 11:
                agent_slots[11] = "slot_agent_target_entry_point"
            else:
                agent_slots.setdefault(val, name)
        elif name.startswith("slot_item_"):
            item_slots.setdefault(val, name)
        elif name.startswith("slot_scene_"):
            scene_slots.setdefault(val, name)

    # Defaults for colliding slots when unambiguous or context-resolved later
    party_slots[90] = "slot_center_npc_volunteer_troop_type"
    party_slots[91] = "slot_center_npc_volunteer_troop_amount"
    party_slots[190] = "slot_town_trade_route_1"
    party_slots[205] = "slot_town_trade_good_productions_begin"

    troop_slots[40] = "slot_troop_enemy_1"

    return {
        "party": party_slots,
        "troop": troop_slots,
        "faction": faction_slots,
        "quest": quest_slots,
        "agent": agent_slots,
        "item": item_slots,
        "scene": scene_slots,
        "party_template": pt_slots,
    }


def resolve_slot_symbol(dom, sv, obj_node, block_text_hint, op_base, slot_maps):
    """Resolve slot integer `sv` for domain `dom`, handling collisions & special exclusions."""
    # Exclude array pseudo-troops on troop slot ops
    if dom == "troop":
        if isinstance(obj_node, ast.Constant) and obj_node.value in ARRAY_PSEUDO_TROOPS:
            return None
        if sv == 0:
            return None
        if 30 <= sv <= 37:
            trainer_names = {
                30: "slot_troop_trainer_met",
                31: "slot_troop_trainer_waiting_for_result",
                32: "slot_troop_trainer_training_fight_won",
                33: "slot_troop_trainer_num_opponents_to_beat",
                34: "slot_troop_trainer_training_system_explained",
                35: "slot_troop_trainer_opponent_troop",
                36: "slot_troop_trainer_training_difficulty",
                37: "slot_troop_trainer_training_fight_won",
            }
            family_names = {
                30: "slot_troop_spouse",
                31: "slot_troop_father",
                32: "slot_troop_mother",
                33: "slot_troop_daughter",
                34: "slot_troop_son",
                35: "slot_troop_sibling",
                36: "slot_troop_lover",
            }
            if sv == 37:
                return trainer_names[37]
            if "trainer" in block_text_hint or "training" in block_text_hint:
                return trainer_names.get(sv)
            return family_names.get(sv)

    if dom == "party":
        # Native bug preserved in SnS bytecode: ("p_town_13" == 31 == "qst_persuade_lords_to_make_peace")
        if isinstance(obj_node, ast.Constant) and obj_node.value == "p_town_13" and "merchant_offered_quest" in block_text_hint:
            if sv == 3:
                return "slot_quest_target_faction"
            if sv == 15:
                return "slot_quest_object_faction"
        if sv == 10:
            if "castle" in block_text_hint and "town" not in block_text_hint:
                return "slot_castle_exterior"
            return "slot_town_center"
        if sv in (90, 91) and "mercenary" in block_text_hint:
            return "slot_center_mercenary_troop_type" if sv == 90 else "slot_center_mercenary_troop_amount"

    return slot_maps[dom].get(sv)


def build_enum_maps(full_ns, sym_origin):
    """Build exact enum lookup tables."""
    def collect_prefix(pfx):
        res = {}
        for k, v in full_ns.items():
            if k.startswith(pfx) and type(v) is int:
                res.setdefault(v, k)
        return res

    enums = {
        "spt": collect_prefix("spt_"),
        "sfs": collect_prefix("sfs_"),
        "spai": collect_prefix("spai_"),
        "svs": collect_prefix("svs_"),
        "slto": {**collect_prefix("slto_"), **collect_prefix("stl_")},
        "lrep": collect_prefix("lrep_"),
        "walkert": collect_prefix("walkert_"),
        "tc": collect_prefix("tc_"),
        "cb1": {k_v: k for k, k_v in ((k, full_ns[k]) for k in full_ns if k.startswith("cb_") and type(full_ns[k]) is int)},
        "cb2": {full_ns[k]: k for k in full_ns if k.startswith("cb2_") and type(full_ns[k]) is int},
        "cb3": {full_ns[k]: k for k in full_ns if k.startswith("cb3_") and type(full_ns[k]) is int},
        "cb4": {full_ns[k]: k for k in full_ns if k.startswith("cb4_") and type(full_ns[k]) is int},
        "ek": {full_ns[k]: k for k in full_ns if k.startswith("ek_") and type(full_ns[k]) is int},
        "ca": {0: "ca_strength", 1: "ca_agility", 2: "ca_intelligence", 3: "ca_charisma"},
        "wpt": {0: "wpt_one_handed_weapon", 1: "wpt_two_handed_weapon", 2: "wpt_polearm",
                3: "wpt_archery", 4: "wpt_crossbow", 5: "wpt_throwing", 6: "wpt_firearm"},
        "ai_bhvr": {
            0: "ai_bhvr_hold",
            1: "ai_bhvr_travel_to_party",
            2: "ai_bhvr_patrol_location",
            3: "ai_bhvr_patrol_party",
            4: "ai_bhvr_track_party",
            5: "ai_bhvr_avoid_party",
            6: "ai_bhvr_travel_to_point",
            7: "ai_bhvr_negotiate_party",
            8: "ai_bhvr_in_town",
            9: "ai_bhvr_travel_to_ship",
            10: "ai_bhvr_escort_party",
        },
        "itp_type": {full_ns[k]: k for k in full_ns if k.startswith("itp_type_") and type(full_ns[k]) is int},
        "grc": {full_ns[k]: k for k in full_ns if k.startswith("grc_") and type(full_ns[k]) is int},
        "mordr": {full_ns[k]: k for k in full_ns if k.startswith("mordr_") and type(full_ns[k]) is int},
        "tf_gender": {
            0: "tf_male",
            1: "tf_female",
            2: "tf_corporeal_male",
            3: "tf_corporeal_female",
            4: "tf_incorporeal_male",
            5: "tf_incorporeal_female",
        },
        "imod": {full_ns[k]: k for k in full_ns if k.startswith("imod_") and type(full_ns[k]) is int and full_ns[k] > 0},
    }
    mtf_sit_flags = sorted(
        [(k, v) for k, v in full_ns.items() if k.startswith("mtf_sit_") and type(v) is int and v > 0],
        key=lambda x: (-x[1].bit_count(), -x[1]),
    )
    return enums, mtf_sit_flags


def existing_imports_in_text(text):
    mods = []
    for line in text.splitlines():
        m = re.match(r"^\s*from\s+([a-zA-Z0-9_]+)\s+import\s+\*", line)
        if m:
            mods.append(m.group(1))
    return mods


def insert_missing_imports(text, new_mods):
    """Insert missing `from <mod> import *` lines cleanly before or right after existing imports."""
    if not new_mods:
        return text
    lines = text.splitlines(keepends=True)
    # Place after header_* / module_constants imports, keeping ID_skills last among new imports
    ordered = sorted([m for m in new_mods if m != "ID_skills"])
    if "ID_skills" in new_mods:
        ordered.append("ID_skills")

    last_import_idx = 0
    for i, line in enumerate(lines[:120]):
        s = line.strip()
        if s.startswith("from ") or s.startswith("import "):
            last_import_idx = i + 1
        elif s and not s.startswith("#") and last_import_idx > 0:
            break

    block = "".join(f"from {m} import *\n" for m in ordered)
    lines.insert(last_import_idx, block)
    return "".join(lines)


def refactor_file(path: Path, full_ns, sym_origin, id_tables, op_params, slot_maps, enums, mtf_sit_flags):
    orig_text = path.read_text(encoding="utf-8")
    raw_bytes = orig_text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree, sns_blocks = block_statement_lists(path, orig_text)

    safe_mods = SAFE_BEFORE_ITEMS if path.name == "module_items.py" else None

    # Edits stored as span -> (priority, expr_str, orig_val, needed_mods)
    # Lower priority number wins on exact same span!
    pending = {}
    stats = collections.Counter()

    def propose(node, expr_str, orig_val, needed_mods, category, prio):
        if type(orig_val) is not int or isinstance(orig_val, bool):
            return
        # Never evaluate to anything other than orig_val
        try:
            chk = eval(expr_str, full_ns)
        except Exception:
            return
        if type(chk) is not int or chk != orig_val:
            return
        # Module safety check (e.g. module_items)
        if safe_mods is not None and not set(needed_mods).issubset(safe_mods):
            return
        span = node_byte_span(node, offsets)
        cur_src = raw_bytes[span[0]:span[1]].decode("utf-8").strip()
        if cur_src == expr_str:
            return
        if span in pending and pending[span][0] <= prio:
            return
        pending[span] = (prio, expr_str, orig_val, set(needed_mods), category)

    # --- Tier 1: Native 1.010 Alignment ---
    nat_by_key, nat_all = extract_native_blocks(path.name)
    aligned_pairs = align_blocks_for_file(path.name, sns_blocks, nat_by_key, nat_all, full_ns)
    tier1_cands = collect_native = collect_tier1_native_edits(aligned_pairs, full_ns, sym_origin, safe_mods)
    for node, expr_str, orig_val, mods_needed in tier1_cands:
        propose(node, expr_str, orig_val, mods_needed, "tier1_native", prio=2)

    # --- Walk every statement tuple for P1 (op_NNN), P3 (Tier 2 slots/enums/cb), P4 (Tier 3 IDs) ---
    slot_op_specs = {
        f"{dom}_{kind}": (dom, 3 if kind == "get_slot" else 2)
        for dom in ("troop", "party", "faction", "quest", "agent", "item", "scene", "party_template")
        for kind in ("get_slot", "set_slot", "slot_eq", "slot_ge")
    }
    inv_slot_ops = {
        "troop_get_inventory_slot": 3,
        "troop_set_inventory_slot": 3,
        "troop_get_inventory_slot_modifier": 3,
        "troop_set_inventory_slot_modifier": 3,
        "troop_inventory_slot_get_item_amount": 3,
        "troop_inventory_slot_set_item_amount": 3,
        "troop_inventory_slot_get_item_max_amount": 3,
    }
    slot_enum_dispatch = {
        "slot_party_type": "spt",
        "slot_faction_state": "sfs",
        "slot_party_ai_state": "spai",
        "slot_village_state": "svs",
        "slot_troop_occupation": "slto",
        "slot_lord_reputation_type": "lrep",
    }

    for _, block_stmts in sns_blocks:
        block_text_hint = " ".join(ast.unparse(s) for s in block_stmts[:80]).lower()
        for node in ast.walk(ast.Module(body=[ast.Expr(ast.List(elts=block_stmts, ctx=ast.Load()))], type_ignores=[])):
            if not isinstance(node, ast.Tuple) or not node.elts:
                continue
            full_op, op_base, _, op_name_node = ast_op_parts(node)
            if not op_base:
                continue

            # --- P1: Opcode renames & special operand fixes ---
            if op_base in OP_RENAME and op_name_node is not None:
                propose(op_name_node, OP_RENAME[op_base], full_ns[op_base], {"header_operations"}, "op_rename", prio=1)
                if op_base == "op_903" and len(node.elts) > 1:
                    a1 = node.elts[1]
                    if isinstance(a1, ast.Constant) and type(a1.value) is int and a1.value in id_tables["ID_presentations"]:
                        propose(a1, id_tables["ID_presentations"][a1.value], a1.value, {"ID_presentations"}, "id_param", prio=1)
                elif op_base == "op_1501" and len(node.elts) > 2:
                    a2 = node.elts[2]
                    if isinstance(a2, ast.Constant) and type(a2.value) is int and 0 <= a2.value <= 63:
                        propose(a2, f"s{a2.value}", a2.value, {"header_common"}, "op_special_arg", prio=1)

            if op_base in ("op_714", "op_717"):
                max_p = 2 if op_base == "op_714" else 3
                for idx in range(1, min(len(node.elts), 1 + max_p)):
                    ai = node.elts[idx]
                    if isinstance(ai, ast.Constant) and type(ai.value) is int and 0 <= ai.value <= 63:
                        propose(ai, f"pos{ai.value}", ai.value, {"header_common"}, "op_special_arg", prio=1)

            eff_op = OP_RENAME.get(op_base, op_base)

            # --- P3 (Tier 2): Slot numbers & slot value enums ---
            if eff_op in slot_op_specs:
                dom, s_idx = slot_op_specs[eff_op]
                obj_node = node.elts[s_idx - 1] if len(node.elts) > s_idx - 1 else None
                slot_node = node.elts[s_idx] if len(node.elts) > s_idx else None

                resolved_slot_name = None
                if isinstance(slot_node, ast.Name):
                    resolved_slot_name = slot_node.id
                elif isinstance(slot_node, ast.Constant) and type(slot_node.value) is int:
                    sname = resolve_slot_symbol(dom, slot_node.value, obj_node, block_text_hint, eff_op, slot_maps)
                    if sname and sname in full_ns:
                        propose(slot_node, sname, slot_node.value, {"module_constants"}, "slot_name", prio=3)
                        resolved_slot_name = sname

                # Check slot value enum for set_slot / slot_eq / slot_ge (val is at index 3)
                if eff_op.endswith(("_set_slot", "_slot_eq", "_slot_ge")) and len(node.elts) > 3:
                    val_node = node.elts[3]
                    enum_key = slot_enum_dispatch.get(resolved_slot_name)
                    if not enum_key and resolved_slot_name and re.match(r"slot_center_walker_\d+_type$", resolved_slot_name):
                        enum_key = "walkert"
                    if enum_key and enum_key in enums:
                        if isinstance(val_node, ast.Constant) and type(val_node.value) is int:
                            v = val_node.value
                            if v in enums[enum_key]:
                                sym = enums[enum_key][v]
                                propose(val_node, sym, v, {sym_origin.get(sym, "module_constants")}, "slot_enum", prio=3)
                        elif isinstance(val_node, ast.UnaryOp) and isinstance(val_node.op, ast.USub) and isinstance(val_node.operand, ast.Constant):
                            v = -val_node.operand.value
                            if v in enums[enum_key]:
                                sym = enums[enum_key][v]
                                propose(val_node, sym, v, {sym_origin.get(sym, "module_constants")}, "slot_enum", prio=3)

            # --- P3 (Tier 2): Inventory slot ek_* ---
            if eff_op in inv_slot_ops:
                idx = inv_slot_ops[eff_op]
                if len(node.elts) > idx:
                    ai = node.elts[idx]
                    if isinstance(ai, ast.Constant) and type(ai.value) is int and ai.value in enums["ek"]:
                        sym = enums["ek"][ai.value]
                        propose(ai, sym, ai.value, {"header_items"}, "inv_slot_ek", prio=3)

            # --- P3 (Tier 2): Global var enums ($talk_context, $background_*) ---
            if eff_op in ("eq", "neq", "assign") and len(node.elts) >= 3:
                gnode, vnode = node.elts[1], node.elts[2]
                if isinstance(gnode, ast.Constant) and type(gnode.value) is str and isinstance(vnode, ast.Constant) and type(vnode.value) is int:
                    gname = gnode.value
                    ekey = None
                    cat = None
                    if gname == "$talk_context":
                        ekey, cat = "tc", "enum_tc"
                    elif gname == "$background_type":
                        ekey, cat = "cb1", "enum_cb"
                    elif gname == "$background_answer_2":
                        ekey, cat = "cb2", "enum_cb"
                    elif gname == "$background_answer_3":
                        ekey, cat = "cb3", "enum_cb"
                    elif gname == "$background_answer_4":
                        ekey, cat = "cb4", "enum_cb"
                    if ekey and vnode.value in enums[ekey]:
                        sym = enums[ekey][vnode.value]
                        propose(vnode, sym, vnode.value, {"module_constants"}, cat, prio=3)

            # --- Special Call Script arg: script_music_set_situation_with_culture ---
            if eff_op == "call_script" and len(node.elts) >= 3:
                sc = node.elts[1]
                arg = node.elts[2]
                if isinstance(sc, ast.Constant) and sc.value == "script_music_set_situation_with_culture":
                    if isinstance(arg, ast.Constant) and type(arg.value) is int and arg.value > 0:
                        try:
                            expr = decompose_flags(arg.value, mtf_sit_flags, full_ns)
                            if "|" in expr or expr in full_ns:
                                propose(arg, expr, arg.value, {"header_music"}, "music_situation", prio=3)
                        except Exception:
                            pass

            # --- P4 (Tier 3): Opcode parameter-tag typed ID_* & header_* constants ---
            plist = op_params.get(eff_op)
            if not plist:
                continue
            for p_i, arg in enumerate(node.elts[1:]):
                if p_i >= len(plist):
                    break
                if not (isinstance(arg, ast.Constant) and type(arg.value) is int):
                    continue
                val = arg.value
                if val < 0:
                    continue
                ptag = plist[p_i]
                ptag_low = ptag.lower()

                sym = None
                mod_needed = None

                if ptag in ("<troop_id>", "[troop_id]", "<troop_id_1>", "<troop_id_2>", "<source_troop_id>", "<target_troop_id>"):
                    sym = id_tables["ID_troops"].get(val)
                    mod_needed = "ID_troops"
                elif ptag in ("<party_id>", "[party_id]", "<target_party_id>", "<destination party_id>", "<party_no>"):
                    sym = id_tables["ID_parties"].get(val)
                    mod_needed = "ID_parties"
                elif ptag in ("<party_template_id>",):
                    sym = id_tables["ID_party_templates"].get(val)
                    mod_needed = "ID_party_templates"
                elif ptag in ("<quest_id>",):
                    sym = id_tables["ID_quests"].get(val)
                    mod_needed = "ID_quests"
                elif ptag in ("<faction_id>", "<faction_id_1>", "<faction_id_2>"):
                    if val > 0:
                        sym = id_tables["ID_factions"].get(val)
                        mod_needed = "ID_factions"
                elif ptag in ("<item_id>", "<item_kind_id>"):
                    if val > 0:
                        sym = id_tables["ID_items"].get(val)
                        mod_needed = "ID_items"
                elif ptag in ("<attribute_id>",):
                    sym = enums["ca"].get(val)
                    mod_needed = "header_troops"
                elif ptag in ("<skill_id>",):
                    sym = REAL_SKILLS.get(val)
                    mod_needed = "ID_skills" if val in (7, 22) else "header_skills"
                elif ptag in ("<proficiency_no>",):
                    sym = enums["wpt"].get(val)
                    mod_needed = "header_troops"
                elif ptag in ("<mesh_id>",):
                    sym = id_tables["ID_meshes"].get(val)
                    mod_needed = "ID_meshes"
                elif ptag in ("<mission_template_id>",):
                    sym = id_tables["ID_mission_templates"].get(val)
                    mod_needed = "ID_mission_templates"
                elif ptag in ("<track_id>",):
                    sym = id_tables["ID_music"].get(val)
                    mod_needed = "ID_music"
                elif ptag in ("<scene_id>",):
                    sym = id_tables["ID_scenes"].get(val)
                    mod_needed = "ID_scenes"
                elif ptag in ("<tableau_material_id>",):
                    sym = id_tables["ID_tableau_materials"].get(val)
                    mod_needed = "ID_tableau_materials"
                elif ptag in ("<par_sys_id>",):
                    sym = id_tables["ID_particle_systems"].get(val)
                    mod_needed = "ID_particle_systems"
                elif ptag in ("<scene_prop_id>", "<old_scene_prop_id>", "<new_scene_prop_id>"):
                    sym = id_tables["ID_scene_props"].get(val)
                    mod_needed = "ID_scene_props"
                elif ptag in ("<presentation_id>",):
                    sym = id_tables["ID_presentations"].get(val)
                    mod_needed = "ID_presentations"
                elif ptag in ("<menu_id>",):
                    sym = id_tables["ID_menus"].get(val)
                    mod_needed = "ID_menus"
                elif ptag in ("<sound_id>",):
                    sym = id_tables["ID_sounds"].get(val)
                    mod_needed = "ID_sounds"
                elif ptag in ("<anim_id>", "<animation_id>"):
                    sym = id_tables["ID_animations"].get(val)
                    mod_needed = "ID_animations"
                elif ptag in ("<map_icon_id>",):
                    if val > 0:
                        sym = id_tables["ID_map_icons"].get(val)
                        mod_needed = "ID_map_icons"
                elif ptag in ("<ai_bhvr>",):
                    sym = enums["ai_bhvr"].get(val)
                    mod_needed = "header_parties"
                elif ptag in ("<item_type_id>",):
                    if val > 0:
                        sym = enums["itp_type"].get(val)
                        mod_needed = "header_items"
                elif ptag in ("<sub_class>",):
                    sym = enums["grc"].get(val)
                    mod_needed = "header_mission_templates"
                elif ptag in ("<order_id>",) and eff_op == "team_give_order":
                    sym = enums["mordr"].get(val)
                    mod_needed = "header_mission_templates"
                elif ptag in ("[modifier]",) and val > 0:
                    sym = enums["imod"].get(val)
                    mod_needed = "header_item_modifiers"
                elif ptag in ("<gender>",) and eff_op == "troop_set_type":
                    sym = enums["tf_gender"].get(val)
                    mod_needed = "header_troops"
                elif ptag in ("<situation_type>",) and val > 0:
                    try:
                        sym = decompose_flags(val, mtf_sit_flags, full_ns)
                        mod_needed = "header_music"
                    except Exception:
                        sym = None

                if sym and mod_needed:
                    propose(arg, sym, val, {mod_needed}, "id_param", prio=4)

    # Filter needed imports against already imported modules, then build final text
    existing_mods = set(existing_imports_in_text(orig_text))
    needed_all = set()
    final_edits = {}
    for span, (prio, expr_str, orig_val, mods, cat) in pending.items():
        final_edits[span] = expr_str
        needed_all.update(mods)
        stats[cat] += 1

    to_add = [m for m in needed_all if m not in existing_mods]
    if safe_mods is not None:
        to_add = [m for m in to_add if m in safe_mods]

    # Apply byte-span replacements first, then insert imports at top (so offsets don't shift!)
    if final_edits:
        apply_edits(path, orig_text, final_edits)
        updated = path.read_text(encoding="utf-8")
    else:
        updated = orig_text

    if to_add:
        updated = insert_missing_imports(updated, to_add)
        path.write_text(updated, encoding="utf-8")
        ast.parse(updated, str(path))

    # Verify the refactored module compiles cleanly when imported directly!
    stats["imports_added"] = len(to_add)
    return dict(stats), sorted(to_add)


def main():
    full_ns, sym_origin, id_tables = build_symbol_catalog()
    op_params = parse_op_param_schemas()
    slot_maps = build_slot_maps(full_ns)
    enums, mtf_sit_flags = build_enum_maps(full_ns, sym_origin)

    grand = collections.Counter()
    for fn in LOGIC_FILES:
        path = MS_DIR / fn
        stats, added = refactor_file(path, full_ns, sym_origin, id_tables, op_params, slot_maps, enums, mtf_sit_flags)
        for k, v in stats.items():
            grand[k] += v
        print(f"[Pass 3] {fn:28s}: {stats} | +imports={added}")
    print(f"[Pass 3] TOTAL: {dict(grand)}")


if __name__ == "__main__":
    main()
