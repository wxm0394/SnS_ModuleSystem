#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 2A: AST-guided exact operand symbolization across SnS_ModuleSystem.
Replaces untagged posN/sN registers, key_*/gk_* codes, color ints -> 0x...,
and trigger interval floats -> ti_* constants while guaranteeing identical bytecode.
"""

import ast
import re
from pathlib import Path

MS_DIR = Path("/home/wxm/SnS_ModuleSystem")

TARGET_FILES = [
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

# 0-based argument indices after the opcode element
POS_OPS = {
    "init_position": [0],
    "get_trigger_object_position": [0],
    "agent_get_position": [0],
    "agent_get_look_position": [0],
    "agent_get_scripted_destination": [0],
    "entry_point_get_position": [0],
    "party_get_position": [0],
    "party_get_ai_target_position": [0],
    "prop_instance_get_position": [0],
    "prop_instance_get_starting_position": [0],
    "prop_instance_get_scale": [0],
    "team_get_order_position": [0],
    "mouse_get_position": [0],
    "mission_cam_set_position": [0],
    "mission_cam_get_position": [0],
    "mission_cam_animate_to_position": [0],
    "mission_cam_animate_to_position_and_aparture": [0],
    "cur_tableau_set_camera_position": [0],
    "set_spawn_position": [0],
    "position_move_x": [0],
    "position_move_y": [0],
    "position_move_z": [0],
    "position_rotate_x": [0],
    "position_rotate_y": [0],
    "position_rotate_z": [0],
    "position_set_x": [0],
    "position_set_y": [0],
    "position_set_z": [0],
    "position_set_z_to_ground_level": [0],
    "copy_position": [0, 1],
    "position_copy_origin": [0, 1],
    "position_copy_rotation": [0, 1],
    "position_is_behind_position": [0, 1],
    "get_scene_boundaries": [0, 1],
    "map_get_random_position_around_position": [0, 1],
    "map_get_land_position_around_position": [0, 1],
    "map_get_water_position_around_position": [0, 1],
    "position_transform_position_to_local": [0, 1, 2],
    "position_transform_position_to_parent": [0, 1, 2],
    "agent_set_position": [1],
    "agent_set_scripted_destination": [1],
    "party_set_position": [1],
    "party_set_ai_target_position": [1],
    "prop_instance_set_position": [1],
    "prop_instance_animate_to_position": [1],
    "position_get_x": [1],
    "position_get_y": [1],
    "position_get_z": [1],
    "position_get_scale_x": [1],
    "position_get_scale_y": [1],
    "position_get_scale_z": [1],
    "position_get_rotation_around_z": [1],
    "position_normalize_origin": [1],
    "overlay_set_position": [1],
    "overlay_set_size": [1],
    "overlay_set_area_size": [1],
    "overlay_set_mesh_rotation": [1],
    "particle_system_burst": [1],
    "particle_system_add_new": [1],  # optional 2nd arg
    "cur_tableau_add_horse": [1],
    "cur_tableau_add_troop": [1],
    "cur_tableau_add_mesh": [1],
    "cur_tableau_add_mesh_with_vertex_color": [1],
    "cur_tableau_add_map_icon": [1],
    "cur_tableau_add_point_light": [1],
    "cur_tableau_add_sun_light": [1],
    "get_distance_between_positions": [1, 2],
    "cur_tableau_add_mesh_with_scale_and_vertex_color": [1, 2],
    "team_set_order_position": [2],
    "overlay_animate_to_position": [2],
    "overlay_animate_to_size": [2],
    "cur_tableau_add_tableau_mesh": [2],
    "set_game_menu_tableau_mesh": [2],
}

STR_OPS = {
    "str_clear": [0],
    "str_store_string": [0, 1],
    "str_store_string_reg": [0, 1],
    "str_store_troop_name": [0],
    "str_store_troop_name_plural": [0],
    "str_store_troop_name_by_count": [0],
    "str_store_troop_name_link": [0],
    "str_store_item_name": [0],
    "str_store_item_name_plural": [0],
    "str_store_item_name_by_count": [0],
    "str_store_party_name": [0],
    "str_store_party_name_link": [0],
    "str_store_agent_name": [0],
    "str_store_faction_name": [0],
    "str_store_faction_name_link": [0],
    "str_store_quest_name": [0],
    "str_store_quest_name_link": [0],
    "str_store_info_page_name": [0],
    "str_store_info_page_name_link": [0],
    "str_store_date": [0],
    "str_store_class_name": [0],
    "add_faction_note_from_sreg": [2],
    "add_party_note_from_sreg": [2],
    "add_quest_note_from_sreg": [2],
    "add_troop_note_from_sreg": [2],
    "create_button_overlay": [1],
    "create_game_button_overlay": [1],
    "create_text_overlay": [1],
    "dialog_box": [0, 1],
    "display_log_message": [0],
    "display_message": [0],
    "faction_set_name": [1],
    "overlay_add_item": [1],
    "overlay_set_text": [1],
    "party_set_extra_text": [1],
    "party_set_name": [1],
    "question_box": [0, 1, 2],
    "set_result_string": [0],
    "setup_quest_giver": [1],
    "talk_info_set_line": [1],
    "tutorial_box": [0, 1],
    "tutorial_message": [0],
}

COLOR_OPS = {
    "set_fog_distance": [1],
    "cur_tableau_set_background_color": [0],
    "faction_set_color": [1],
    "overlay_set_color": [1],
    "overlay_set_hilight_color": [1],
    "overlay_animate_to_color": [2],
    "display_message": [1],
    "display_log_message": [1],
    "tutorial_message": [1],
}


def load_trigger_consts():
    """Load ti_*, key_*, gk_* mappings directly from header_triggers.py."""
    ns = {}
    exec((MS_DIR / "header_triggers.py").read_text(encoding="utf-8"), ns)
    key_map = {}
    gk_map = {}
    ti_map = {}
    for k, v in ns.items():
        if k.startswith("key_") and isinstance(v, int):
            if v not in key_map or k == "key_back_space":
                key_map[v] = k
        elif k.startswith("gk_") and isinstance(v, int):
            gk_map[v] = k
        elif k.startswith("ti_") and isinstance(v, (int, float)):
            fv = float(v)
            if fv not in ti_map or k == "ti_on_scene_prop_init":
                ti_map[fv] = k
    return key_map, gk_map, ti_map


def extract_opcode_name(node: ast.AST):
    """Return opcode name if AST node is op or modifier|...|op."""
    cur = node
    while isinstance(cur, ast.BinOp) and isinstance(cur.op, ast.BitOr):
        cur = cur.right
    if isinstance(cur, ast.Name):
        return cur.id
    return None


def eval_num_node(node: ast.AST):
    """Return int or float if node is a numeric literal (possibly negated)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        inner = eval_num_node(node.operand)
        if inner is not None:
            return -inner
    return None


def compute_line_byte_offsets(raw_bytes: bytes):
    """Map 1-based line numbers to byte start offsets."""
    offsets = [0]
    for i, b in enumerate(raw_bytes):
        if b == 10:  # '\n'
            offsets.append(i + 1)
    return offsets


def node_byte_span(node: ast.AST, line_offsets):
    start = line_offsets[node.lineno - 1] + node.col_offset
    end = line_offsets[node.end_lineno - 1] + node.end_col_offset
    return start, end


def ensure_header_imports(src_text: str):
    """Ensure header_common and header_triggers wildcard imports exist."""
    lines = src_text.splitlines(keepends=True)
    need_hc = "from header_common import *" not in src_text
    need_ht = "from header_triggers import *" not in src_text
    if not need_hc and not need_ht:
        return src_text
    insert_idx = 0
    for i, line in enumerate(lines[:20]):
        s = line.strip()
        if s.startswith("#") or s.startswith("from ") or s.startswith("import "):
            insert_idx = i + 1
        elif s:
            break
    adds = []
    if need_hc:
        adds.append("from header_common import *\n")
    if need_ht:
        adds.append("from header_triggers import *\n")
    lines[insert_idx:insert_idx] = adds
    return "".join(lines)


def format_color_hex(val: int) -> str:
    return f"0x{val:06X}" if val <= 0xFFFFFF else f"0x{val:08X}"


def collect_trigger_nodes(tree: ast.AST, fname: str):
    """Find (node, float_val) targets inside trigger timer slots based on file schema."""
    trig_nodes = []

    def add_timer(n):
        trig_nodes.append(n)

    def check_trig_list(lst_node, timer_indices):
        if not isinstance(lst_node, ast.List):
            return
        for tr in lst_node.elts:
            if isinstance(tr, ast.Tuple) and len(tr.elts) >= max(timer_indices) + 2:
                for ti in timer_indices:
                    add_timer(tr.elts[ti])

    for stmt in getattr(tree, "body", []):
        if not isinstance(stmt, ast.Assign) or len(stmt.targets) != 1 or not isinstance(stmt.targets[0], ast.Name):
            continue
        var_name = stmt.targets[0].id
        val = stmt.value
        if not isinstance(val, ast.List):
            continue
        if fname == "module_triggers.py" and var_name == "triggers":
            check_trig_list(val, (0, 1, 2))
        elif fname == "module_simple_triggers.py" and var_name == "simple_triggers":
            check_trig_list(val, (0,))
        elif fname == "module_mission_templates.py" and var_name == "mission_templates":
            for mt in val.elts:
                if isinstance(mt, ast.Tuple) and len(mt.elts) >= 6:
                    check_trig_list(mt.elts[5], (0, 1, 2))
        elif fname == "module_presentations.py" and var_name == "presentations":
            for pr in val.elts:
                if isinstance(pr, ast.Tuple) and len(pr.elts) >= 4:
                    check_trig_list(pr.elts[3], (0,))
        elif fname == "module_scene_props.py" and var_name == "scene_props":
            for sp in val.elts:
                if isinstance(sp, ast.Tuple) and len(sp.elts) >= 5:
                    check_trig_list(sp.elts[4], (0,))
        elif fname == "module_items.py" and var_name == "items":
            for it in val.elts:
                if isinstance(it, (ast.List, ast.Tuple)) and len(it.elts) >= 9:
                    if isinstance(it.elts[8], ast.List):
                        check_trig_list(it.elts[8], (0,))
        elif fname == "module_map_icons.py" and var_name == "map_icons":
            for mi in val.elts:
                if isinstance(mi, ast.Tuple) and len(mi.elts) >= 9:
                    if isinstance(mi.elts[8], ast.List):
                        check_trig_list(mi.elts[8], (0,))
    return trig_nodes


def process_file(path: Path, key_map, gk_map, ti_map):
    orig_text = path.read_text(encoding="utf-8")
    text = ensure_header_imports(orig_text)
    raw_bytes = text.encode("utf-8")
    line_offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}  # (start_byte, end_byte) -> new_str
    stats = {"pos": 0, "sreg": 0, "key": 0, "gk": 0, "color": 0, "ti": 0}

    # 1. Trigger intervals
    for tnode in collect_trigger_nodes(tree, path.name):
        v = eval_num_node(tnode)
        if v is not None:
            fv = float(v)
            if fv in ti_map and (fv < 0 or fv >= 100000000.0):
                span = node_byte_span(tnode, line_offsets)
                edits[span] = ti_map[fv]
                stats["ti"] += 1

    # 2. Operation tuple operands
    for node in ast.walk(tree):
        if not isinstance(node, ast.Tuple) or len(node.elts) < 2:
            continue
        op = extract_opcode_name(node.elts[0])
        if not op:
            continue
        args = node.elts[1:]

        if op in POS_OPS:
            for idx in POS_OPS[op]:
                if idx < len(args) and isinstance(args[idx], ast.Constant) and type(args[idx].value) is int:
                    v = args[idx].value
                    if 0 <= v <= 64:
                        span = node_byte_span(args[idx], line_offsets)
                        edits[span] = "pos_belfry_begin" if v == 64 else f"pos{v}"
                        stats["pos"] += 1

        if op in STR_OPS:
            for idx in STR_OPS[op]:
                if idx < len(args) and isinstance(args[idx], ast.Constant) and type(args[idx].value) is int:
                    v = args[idx].value
                    if 0 <= v <= 67:
                        span = node_byte_span(args[idx], line_offsets)
                        edits[span] = f"s{v}"
                        stats["sreg"] += 1

        if op in ("key_clicked", "key_is_down") and len(args) >= 1:
            a0 = args[0]
            if isinstance(a0, ast.Constant) and type(a0.value) is int and a0.value in key_map:
                edits[node_byte_span(a0, line_offsets)] = key_map[a0.value]
                stats["key"] += 1

        if op in ("game_key_clicked", "game_key_is_down") and len(args) >= 1:
            a0 = args[0]
            if isinstance(a0, ast.Constant) and type(a0.value) is int and a0.value in gk_map:
                edits[node_byte_span(a0, line_offsets)] = gk_map[a0.value]
                stats["gk"] += 1

        if op in COLOR_OPS:
            for idx in COLOR_OPS[op]:
                if idx < len(args) and isinstance(args[idx], ast.Constant) and type(args[idx].value) is int:
                    v = args[idx].value
                    if v > 255:
                        edits[node_byte_span(args[idx], line_offsets)] = format_color_hex(v)
                        stats["color"] += 1

        if op == "troop_set_slot" and len(args) >= 3:
            a0, a1, a2 = args[0], args[1], args[2]
            is_banner_color = False
            if isinstance(a0, ast.Constant) and a0.value == "trp_banner_background_color_array":
                is_banner_color = True
            elif isinstance(a1, ast.Name) and "custom_banner" in a1.id and "color" in a1.id:
                is_banner_color = True
            if is_banner_color and isinstance(a2, ast.Constant) and type(a2.value) is int and a2.value > 255:
                edits[node_byte_span(a2, line_offsets)] = format_color_hex(a2.value)
                stats["color"] += 1

    # Apply edits in reverse byte order and verify non-overlap
    sorted_edits = sorted(edits.items(), key=lambda x: x[0][0], reverse=True)
    out = bytearray(raw_bytes)
    prev_start = len(out) + 1
    for (s, e), repl in sorted_edits:
        assert e <= prev_start, f"Overlapping edit span {(s, e)} vs {prev_start} in {path.name}"
        out[s:e] = repl.encode("utf-8")
        prev_start = s

    new_text = out.decode("utf-8")
    # Sanity parse
    ast.parse(new_text, str(path))
    path.write_text(new_text, encoding="utf-8")
    return stats


def main():
    key_map, gk_map, ti_map = load_trigger_consts()
    totals = {"pos": 0, "sreg": 0, "key": 0, "gk": 0, "color": 0, "ti": 0}
    for fn in TARGET_FILES:
        st = process_file(MS_DIR / fn, key_map, gk_map, ti_map)
        for k in totals:
            totals[k] += st[k]
        print(f"[Pass 2A] {fn:28s}: {st}")
    print(f"[Pass 2A TOTAL]: {totals}")


if __name__ == "__main__":
    main()
