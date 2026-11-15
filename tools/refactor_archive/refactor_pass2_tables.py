#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pass 2B: Symbolize packed integer bitmasks, packed fields, and Native constants
across all 14 static tables in SnS_ModuleSystem while preserving CSNS fixes and
asserting exact numerical identity (eval(expr) == orig_val) for every edit.
"""

import ast
import re
from pathlib import Path

MS_DIR = Path("/home/wxm/SnS_ModuleSystem")
NAT_TRPS = Path("/agent_data/warband_migration/RustTheWheel/native_1010/ModuleSystem/module_troops.py")
NAT_ITMS = Path("/agent_data/warband_migration/RustTheWheel/native_1010/ModuleSystem/module_items.py")


def compute_line_byte_offsets(raw_bytes: bytes):
    offsets = [0]
    for i, b in enumerate(raw_bytes):
        if b == 10:
            offsets.append(i + 1)
    return offsets


def node_byte_span(node: ast.AST, line_offsets):
    return (
        line_offsets[node.lineno - 1] + node.col_offset,
        line_offsets[node.end_lineno - 1] + node.end_col_offset,
    )


def apply_edits(path: Path, text: str, edits: dict):
    """Apply non-overlapping byte-span edits and validate AST syntax."""
    raw_bytes = text.encode("utf-8")
    out = bytearray(raw_bytes)
    sorted_edits = sorted(edits.items(), key=lambda x: x[0][0], reverse=True)
    prev_start = len(out) + 1
    for (s, e), repl in sorted_edits:
        assert e <= prev_start, f"Overlapping edit {(s, e)} vs {prev_start} in {path.name}"
        out[s:e] = repl.encode("utf-8")
        prev_start = s
    new_text = out.decode("utf-8")
    ast.parse(new_text, str(path))
    path.write_text(new_text, encoding="utf-8")


def load_module_ns(*mod_names):
    """Execute module/header files in an isolated namespace dictionary."""
    import sys
    ns = {}
    old_path = list(sys.path)
    sys.path.insert(0, str(MS_DIR))
    try:
        for name in mod_names:
            p = MS_DIR / f"{name}.py"
            txt = p.read_text(encoding="utf-8", errors="ignore")
            txt = re.sub(r"(?m)^(\s*)print\s+.*$", r"\1pass", txt)
            exec(compile(txt, str(p), "exec"), ns)
    finally:
        sys.path[:] = old_path
    return ns


def decompose_flags(val: int, consts: list, ns: dict) -> str:
    """Decompose bitmask val using ordered [(name, int_val), ...]."""
    if val == 0:
        return "0"
    rem = val
    parts = []
    for name, cval in consts:
        if cval > 0 and (rem & cval) == cval:
            parts.append(name)
            rem &= ~cval
    if rem:
        parts.append(f"0x{rem:x}")
    expr = "|".join(parts) if parts else "0"
    assert eval(expr, ns) == val, f"Bitmask mismatch: {expr} != 0x{val:x}"
    return expr


def insert_after_imports(text: str, block: str, marker: str) -> str:
    """Insert constant definition block right after top-level imports if not present."""
    if marker in text:
        return text
    lines = text.splitlines(keepends=True)
    idx = 0
    for i, line in enumerate(lines[:30]):
        s = line.strip()
        if s.startswith("#") or s.startswith("from ") or s.startswith("import "):
            idx = i + 1
        elif s:
            break
    lines.insert(idx, block)
    return "".join(lines)


def refactor_items():
    path = MS_DIR / "module_items.py"
    nat_src = NAT_ITMS.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"(imodbits_none\s*=.*?imodbits_bad\s*=[^\n]+\n)", nat_src, re.S)
    assert m, "Could not locate imodbits_* block in native module_items.py"
    imodbits_block = "\n" + m.group(1) + "\n"

    ns = load_module_ns("header_common", "header_items", "header_item_modifiers")
    exec(compile(imodbits_block, "imodbits", "exec"), ns)

    ixmesh_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("ixmesh_") and isinstance(v, int) and v > 0],
        key=lambda x: (-x[1].bit_count(), -x[1]),
    )
    imodbits_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("imodbits_") and isinstance(v, int) and v > 0],
        key=lambda x: (-x[1].bit_count(), -x[1]),
    )
    imodbit_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("imodbit_") and isinstance(v, int) and v > 0],
        key=lambda x: -x[1],
    )
    exact_imodbits = {v: k for k, v in reversed(imodbits_list)}
    exact_imodbits[0] = "imodbits_none"

    text = insert_after_imports(path.read_text(encoding="utf-8"), imodbits_block, "imodbits_none =")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    mesh_cnt, imod_cnt = 0, 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == "items":
            for it in stmt.value.elts:
                if not isinstance(it, (ast.List, ast.Tuple)) or len(it.elts) < 8:
                    continue
                # Field 2: meshes list [("mesh", mask), ...]
                if isinstance(it.elts[2], ast.List):
                    for m_tup in it.elts[2].elts:
                        if isinstance(m_tup, ast.Tuple) and len(m_tup.elts) == 2:
                            mn = m_tup.elts[1]
                            if isinstance(mn, ast.Constant) and type(mn.value) is int and mn.value > 0:
                                val = mn.value
                                hi = val & 0xF000000000000000
                                lo = val & 0x0FFFFFFFFFFFFFFF
                                parts = []
                                if hi:
                                    parts.append(decompose_flags(hi, ixmesh_list, ns))
                                if lo:
                                    if lo in exact_imodbits:
                                        parts.append(exact_imodbits[lo])
                                    else:
                                        parts.append(decompose_flags(lo, imodbit_list, ns))
                                expr = "|".join(parts)
                                assert eval(expr, ns) == val
                                edits[node_byte_span(mn, offsets)] = expr
                                mesh_cnt += 1
                # Field 7: imod_bits
                im_node = it.elts[7]
                im_src = raw_bytes.__getitem__(slice(*node_byte_span(im_node, offsets))).decode("utf-8")
                try:
                    im_val = eval(im_src, ns)
                except Exception:
                    im_val = None
                if isinstance(im_val, int) and im_val in exact_imodbits and im_src.strip() != exact_imodbits[im_val]:
                    edits[node_byte_span(im_node, offsets)] = exact_imodbits[im_val]
                    imod_cnt += 1

    apply_edits(path, text, edits)
    print(f"[Pass 2B] module_items.py           : mesh_flags={mesh_cnt}, imodbits_folded={imod_cnt}")


def refactor_troops():
    path = MS_DIR / "module_troops.py"
    nat_src = NAT_TRPS.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"(knows_common\s*=.*?undead_face2\s*=[^\n]+\n)", nat_src, re.S)
    assert m, "Could not locate Native troop constants block"
    troop_consts_block = "\n# === Native Standard Troop Constants & Face Codes ===\n" + m.group(1) + "\n"

    ns = load_module_ns("header_common", "header_items", "header_troops", "header_skills", "ID_factions", "ID_items", "ID_scenes")
    exec(compile(troop_consts_block, "trp_consts", "exec"), ns)

    scn_rev = {v: k for k, v in ns.items() if k.startswith("scn_") and isinstance(v, int)}
    skill_nibble_map = {}
    for k, v in ns.items():
        if k.startswith("knows_") and isinstance(v, int) and v > 0 and k not in (
            "knows_common", "knows_lord_1", "knows_warrior_npc", "knows_merchant_npc", "knows_tracker_npc"
        ):
            # Each knows_<skill>_<lvl> lives in exactly one 4-bit nibble
            bit_len = v.bit_length()
            sh = ((bit_len - 1) // 4) * 4
            nib = (v >> sh) & 0xF
            skill_nibble_map[(sh // 4, nib)] = k

    # Group face aliases for context-aware lookup
    face_aliases = {}
    for k, v in ns.items():
        if "face" in k and isinstance(v, int) and v > 0 and k != "tf_randomize_face":
            face_aliases.setdefault(v, []).append(k)

    def pick_face_name(fval: int, tid: str):
        cands = face_aliases.get(fval)
        if not cands:
            return None
        for prefix in ("swadian", "vaegir", "khergit", "nord", "rhodok", "mercenary", "undead", "merchant", "bandit", "refugee", "woman", "girl"):
            if prefix in tid:
                for c in cands:
                    if c.startswith(prefix):
                        return c
        # Prefer man_face_* / woman_face_* / mercenary_face_* / undead_face*
        for pref in ("man_face_", "woman_face_", "mercenary_face_", "undead_face", "swadian_face_"):
            for c in cands:
                if c.startswith(pref):
                    return c
        return cands[0]

    def decode_skills_clean(val: int) -> str:
        if val == 0:
            return "0"
        parts = []
        for sh_idx in range(42):
            nib = (val >> (sh_idx * 4)) & 0xF
            if nib == 0:
                continue
            if (sh_idx, nib) in skill_nibble_map:
                parts.append(skill_nibble_map[(sh_idx, nib)])
            else:
                # Decompose bitwise OR (e.g. 11 = 10 | 1) cleanly into exact knows_* symbols
                if (nib & 10) == 10 and (nib & ~10) and (sh_idx, 10) in skill_nibble_map and (sh_idx, nib & ~10) in skill_nibble_map:
                    parts.append(skill_nibble_map[(sh_idx, 10)])
                    parts.append(skill_nibble_map[(sh_idx, nib & ~10)])
                else:
                    rem = nib
                    for bit in (8, 4, 2, 1):
                        if (rem & bit) and (sh_idx, bit) in skill_nibble_map:
                            parts.append(skill_nibble_map[(sh_idx, bit)])
                            rem &= ~bit
                    assert rem == 0, f"Unmapped nibble {nib} at shift {sh_idx}"
        # Re-fold knows_common / knows_warrior_npc / knows_lord_1 if lossless
        expr = "|".join(parts)
        assert eval(expr, ns) == val, f"Skill decode mismatch: {expr} != {val}"
        return expr

    text = insert_after_imports(path.read_text(encoding="utf-8"), troop_consts_block, "knows_common =")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    scn_cnt, res_cnt, sk_fixed, face_cnt = 0, 0, 0, 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == "troops":
            for tr in stmt.value.elts:
                if not isinstance(tr, (ast.List, ast.Tuple)) or len(tr.elts) < 12:
                    continue
                tid = tr.elts[0].value if isinstance(tr.elts[0], ast.Constant) else ""
                # Field 4: scene | entry(ep)
                scn_node = tr.elts[4]
                if isinstance(scn_node, ast.Constant) and type(scn_node.value) is int:
                    v = scn_node.value
                    if v == 0:
                        edits[node_byte_span(scn_node, offsets)] = "no_scene"
                        scn_cnt += 1
                    else:
                        scn_id = v & 0xFFFF
                        ep = (v >> 16) & 0xFFFF
                        rest = v & ~0xFFFFFFFF
                        assert scn_id in scn_rev and rest == 0, f"Unmapped scene {v}"
                        expr = f"{scn_rev[scn_id]}|entry({ep})" if ep else scn_rev[scn_id]
                        assert eval(expr, ns) == v
                        edits[node_byte_span(scn_node, offsets)] = expr
                        scn_cnt += 1
                # Field 5: reserved
                res_node = tr.elts[5]
                if isinstance(res_node, ast.Constant) and res_node.value == 0:
                    edits[node_byte_span(res_node, offsets)] = "reserved"
                    res_cnt += 1
                # Field 10: fix 0x... skill hex leftovers
                sk_node = tr.elts[10]
                sk_span = node_byte_span(sk_node, offsets)
                sk_src = raw_bytes[sk_span[0]:sk_span[1]].decode("utf-8")
                if "0x" in sk_src:
                    sk_val = eval(sk_src, ns)
                    edits[sk_span] = decode_skills_clean(sk_val)
                    sk_fixed += 1
                # Fields 11, 12: faces
                for f_idx in (11, 12):
                    if f_idx < len(tr.elts):
                        fn = tr.elts[f_idx]
                        if isinstance(fn, ast.Constant) and type(fn.value) is int and fn.value != 0:
                            fname = pick_face_name(fn.value, tid)
                            if fname:
                                assert eval(fname, ns) == fn.value
                                edits[node_byte_span(fn, offsets)] = fname
                                face_cnt += 1

    apply_edits(path, text, edits)
    print(f"[Pass 2B] module_troops.py          : scene={scn_cnt}, reserved={res_cnt}, skill_hex_fixed={sk_fixed}, faces={face_cnt}")


def refactor_party_templates():
    path = MS_DIR / "module_party_templates.py"
    ns = load_module_ns("header_common", "header_parties", "ID_map_icons")
    icon_rev = {v: k for k, v in ns.items() if k.startswith("icon_") and isinstance(v, int)}
    pf_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("pf_") and isinstance(v, int) and v > 0 and not k.endswith("_mask") and not k.endswith("_bits") and not k.endswith("_multiplier")],
        key=lambda x: -x[1],
    )
    pers_rev = {v: k for k, v in ns.items() if k.endswith("_personality") and isinstance(v, int)}

    text = path.read_text(encoding="utf-8")
    text = insert_after_imports(text, "\npmf_is_prisoner = 0x0001\n", "pmf_is_prisoner")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    fl_cnt, pr_cnt, st_cnt = 0, 0, 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == "party_templates":
            for pt in stmt.value.elts:
                if not isinstance(pt, ast.Tuple) or len(pt.elts) < 7:
                    continue
                # Field 2: flags
                fn = pt.elts[2]
                if isinstance(fn, ast.Constant) and type(fn.value) is int:
                    v = fn.value
                    ic = v & 0xFF
                    gd = (v >> 48) & 0xFF
                    gl = (v >> 56) & 0xFF
                    mid = v & 0x0000FFFFFFFFFF00
                    parts = []
                    if ic:
                        parts.append(icon_rev[ic])
                    if mid:
                        parts.append(decompose_flags(mid, pf_list, ns))
                    if gd:
                        parts.append(f"carries_goods({gd})")
                    if gl:
                        parts.append(f"carries_gold({gl * 20})")
                    expr = "|".join(parts) if parts else "0"
                    assert eval(expr, ns) == v
                    edits[node_byte_span(fn, offsets)] = expr
                    fl_cnt += 1
                # Field 5: personality
                pn = pt.elts[5]
                if isinstance(pn, ast.Constant) and type(pn.value) is int and pn.value in pers_rev:
                    edits[node_byte_span(pn, offsets)] = pers_rev[pn.value]
                    pr_cnt += 1
                # Field 6: stack pmf_is_prisoner
                if isinstance(pt.elts[6], ast.List):
                    for st in pt.elts[6].elts:
                        if isinstance(st, ast.Tuple) and len(st.elts) >= 4:
                            s3 = st.elts[3]
                            if isinstance(s3, ast.Constant) and s3.value == 1:
                                edits[node_byte_span(s3, offsets)] = "pmf_is_prisoner"
                                st_cnt += 1

    apply_edits(path, text, edits)
    print(f"[Pass 2B] module_party_templates.py : flags={fl_cnt}, personality={pr_cnt}, prisoner_flag={st_cnt}")


def refactor_animations():
    path = MS_DIR / "module_animations.py"
    amf_prio_block = """
amf_priority_jump           = 2
amf_priority_ride           = 2
amf_priority_continue       = 1
amf_priority_attack         = 10
amf_priority_cancel         = 12
amf_priority_defend         = 14
amf_priority_defend_parry   = amf_priority_defend + 1
amf_priority_throw          = amf_priority_defend + 1
amf_priority_blocked        = amf_priority_defend_parry
amf_priority_parried        = amf_priority_defend_parry
amf_priority_kick           = 33
amf_priority_jump_end       = 33
amf_priority_reload         = 60
amf_priority_mount          = 64
amf_priority_equip          = 70
amf_priority_rear           = 74
amf_priority_striked        = 80
amf_priority_fall_from_horse= 81
amf_priority_die            = 95
"""
    ns = load_module_ns("header_common", "header_animations")
    exec(compile(amf_prio_block, "amf_prio", "exec"), ns)

    acf_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("acf_") and isinstance(v, int) and v > 0 and "mask" not in k and "bits" not in k],
        key=lambda x: -x[1],
    )
    amf_flags_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("amf_") and isinstance(v, int) and v >= 0x10000 and "mask" not in k],
        key=lambda x: -x[1],
    )
    rot_rev = {v: k for k, v in ns.items() if k.startswith("amf_rider_rot_") and isinstance(v, int)}
    arf_hi_list = sorted(
        [(k, v) for k, v in ns.items() if k.startswith("arf_") and not k.startswith("arf_blend_in_") and isinstance(v, int) and v > 0],
        key=lambda x: -x[1],
    )
    arf_blend_rev = {v: k for k, v in ns.items() if k.startswith("arf_blend_in_") and isinstance(v, int)}

    def pick_prio(prio: int, aid: str) -> str:
        if prio == 0:
            return ""
        if prio == 2:
            return "amf_priority_jump" if "jump" in aid else "amf_priority_ride"
        if prio == 15:
            if "parried" in aid:
                return "amf_priority_parried"
            if "blocked" in aid:
                return "amf_priority_blocked"
            if "defend" in aid:
                return "amf_priority_defend_parry"
            return "amf_priority_throw"
        if prio == 33:
            return "amf_priority_jump_end" if "jump" in aid else "amf_priority_kick"
        for k, v in ns.items():
            if k.startswith("amf_priority_") and k != "amf_priority_mask" and v == prio:
                return k
        raise AssertionError(f"Unknown anim prio {prio}")

    text = insert_after_imports(path.read_text(encoding="utf-8"), amf_prio_block, "amf_priority_jump")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    acf_cnt, amf_cnt, arf_cnt = 0, 0, 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == "animations":
            for an in stmt.value.elts:
                if not isinstance(an, (ast.List, ast.Tuple)) or len(an.elts) < 4:
                    continue
                aid = an.elts[0].value if isinstance(an.elts[0], ast.Constant) else ""
                # acf (elt[1])
                n1 = an.elts[1]
                if isinstance(n1, ast.Constant) and type(n1.value) is int and n1.value > 0:
                    v = n1.value
                    parts = []
                    lo = v & 0x00FFFFFF
                    alen = (v >> 24) & 0xFF
                    if lo:
                        parts.append(decompose_flags(lo, acf_list, ns))
                    if alen:
                        parts.append(f"acf_anim_length({alen})")
                    expr = "|".join(parts)
                    assert eval(expr, ns) == v
                    edits[node_byte_span(n1, offsets)] = expr
                    acf_cnt += 1
                # amf (elt[2])
                n2 = an.elts[2]
                if isinstance(n2, ast.Constant) and type(n2.value) is int and n2.value > 0:
                    v = n2.value
                    prio = v & 0xFFF
                    rot = v & 0xF000
                    hi = v & ~0xFFFF
                    parts = []
                    p_str = pick_prio(prio, aid)
                    if p_str:
                        parts.append(p_str)
                    if hi:
                        parts.append(decompose_flags(hi, amf_flags_list, ns))
                    if rot:
                        parts.append(rot_rev[rot])
                    expr = "|".join(parts)
                    assert eval(expr, ns) == v
                    edits[node_byte_span(n2, offsets)] = expr
                    amf_cnt += 1
                # sequences arf (seq[4])
                for seq in an.elts[3:]:
                    if isinstance(seq, (ast.Tuple, ast.List)) and len(seq.elts) >= 5:
                        n4 = seq.elts[4]
                        if isinstance(n4, ast.Constant) and type(n4.value) is int and n4.value > 0:
                            v = n4.value
                            parts = []
                            hi = v & ~0xFF
                            blend = v & 0xFF
                            if hi:
                                parts.append(decompose_flags(hi, arf_hi_list, ns))
                            if blend:
                                parts.append(arf_blend_rev.get(blend, f"0x{blend:x}"))
                            expr = "|".join(parts)
                            assert eval(expr, ns) == v
                            edits[node_byte_span(n4, offsets)] = expr
                            arf_cnt += 1

    apply_edits(path, text, edits)
    print(f"[Pass 2B] module_animations.py     : acf={acf_cnt}, amf={amf_cnt}, arf={arf_cnt}")


def refactor_dialogs():
    path = MS_DIR / "module_dialogs.py"
    ns = load_module_ns("header_common", "header_dialogs", "ID_troops", "ID_party_templates")
    trp_rev = {v: k for k, v in ns.items() if k.startswith("trp_") and isinstance(v, int)}
    pt_rev = {v: k for k, v in ns.items() if k.startswith("pt_") and isinstance(v, int)}
    rep_map = {
        0x1000: "repeat_for_factions",
        0x2000: "repeat_for_parties",
        0x3000: "repeat_for_troops",
        0x4000: "repeat_for_100",
        0x5000: "repeat_for_1000",
    }

    text = path.read_text(encoding="utf-8")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    cnt = 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == "dialogs":
            for dl in stmt.value.elts:
                if not isinstance(dl, (ast.List, ast.Tuple)) or len(dl.elts) < 2:
                    continue
                n0 = dl.elts[0]
                if isinstance(n0, ast.Constant) and type(n0.value) is int:
                    v = n0.value
                    lo = v & 0xFFF
                    rep = v & 0xF000
                    is_pt = bool(v & 0x20000)
                    parts = []
                    if lo == 0xFFF:
                        parts.append("anyone")
                    elif is_pt:
                        parts.append(pt_rev[lo])
                    else:
                        parts.append(trp_rev[lo])
                    for mask, name in ((0x10000, "plyr"), (0x20000, "party_tpl"), (0x40000, "auto_proceed"), (0x80000, "multi_line")):
                        if v & mask:
                            parts.append(name)
                    if rep:
                        parts.append(rep_map[rep])
                    hi = v >> 20
                    if hi:
                        parts.append(f"other({trp_rev[hi]})")
                    expr = "|".join(parts)
                    assert eval(expr, ns) == v
                    edits[node_byte_span(n0, offsets)] = expr
                    cnt += 1

    apply_edits(path, text, edits)
    print(f"[Pass 2B] module_dialogs.py        : partner_flags={cnt}")


def refactor_simple_flag_table(filename: str, var_name: str, header_name: str, field_indices: tuple, const_prefix: str, custom_fn=None):
    path = MS_DIR / filename
    ns = load_module_ns("header_common", header_name)
    consts = sorted(
        [(k, v) for k, v in ns.items() if k.startswith(const_prefix) and isinstance(v, int) and v > 0],
        key=lambda x: (-x[1].bit_count(), -x[1]),
    )
    text = path.read_text(encoding="utf-8")
    raw_bytes = text.encode("utf-8")
    offsets = compute_line_byte_offsets(raw_bytes)
    tree = ast.parse(text, str(path))

    edits = {}
    cnt = 0
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name) and stmt.targets[0].id == var_name:
            for row in stmt.value.elts:
                if not isinstance(row, (ast.Tuple, ast.List)):
                    continue
                for fi in field_indices:
                    if fi < len(row.elts):
                        fn = row.elts[fi]
                        if isinstance(fn, ast.Constant) and type(fn.value) is int:
                            expr = custom_fn(fn.value, consts, ns) if custom_fn else decompose_flags(fn.value, consts, ns)
                            if expr != str(fn.value):
                                edits[node_byte_span(fn, offsets)] = expr
                                cnt += 1
    apply_edits(path, text, edits)
    print(f"[Pass 2B] {filename:25s}: {var_name} flags={cnt}")


def game_menu_flag_fn(val, consts, ns):
    if val == 0:
        return "0"
    parts = []
    hi = (val >> 32) & 0xFFFFFFFF
    lo = val & 0xFFFFFFFF
    if lo:
        parts.append(decompose_flags(lo, consts, ns))
    if hi:
        parts.append(f"menu_text_color(0x{hi:08X})")
    expr = "|".join(parts)
    assert eval(expr, ns) == val
    return expr


def skill_flag_fn(val, consts, ns):
    att_map = {0: "sf_base_att_str", 1: "sf_base_att_agi", 2: "sf_base_att_int", 3: "sf_base_att_cha"}
    parts = [att_map[val & 0x3]]
    rest = val & ~0x3
    if rest:
        parts.append(decompose_flags(rest, [(k, v) for k, v in consts if v >= 0x10], ns))
    expr = "|".join(parts)
    assert eval(expr, ns) == val
    return expr


def scene_prop_flag_fn(val, consts, ns):
    if val == 0:
        return "0"
    consts_filtered = [(k, v) for k, v in consts if k != "sokf_type_mask"]
    parts = []
    hp = (val >> 20) & 0xFF
    is_destr = bool(val & 0x8000)
    # If destructible & bit 20..27 non-zero, 0x100000 is spr_hit_points(hp)
    rem = val
    typ = rem & 0xFF
    if typ:
        found = [k for k, v in consts_filtered if v == typ]
        if found:
            parts.append(found[0])
            rem &= ~typ
    if is_destr and hp:
        parts.append(f"spr_hit_points({hp})")
        rem &= ~(hp << 20)
    if rem:
        parts.append(decompose_flags(rem, [(k, v) for k, v in consts_filtered if v > 0xFF], ns))
    expr = "|".join(parts)
    assert eval(expr, ns) == val
    return expr


def main():
    refactor_items()
    refactor_troops()
    refactor_party_templates()
    refactor_animations()
    refactor_dialogs()
    refactor_simple_flag_table("module_game_menus.py", "game_menus", "header_game_menus", (1,), "mnf_", game_menu_flag_fn)
    refactor_simple_flag_table("module_scenes.py", "scenes", "header_scenes", (1,), "sf_")
    refactor_simple_flag_table("module_sounds.py", "sounds", "header_sounds", (1,), "sf_")
    refactor_simple_flag_table("module_music.py", "tracks", "header_music", (2, 3), "mtf_")
    refactor_simple_flag_table("module_particle_systems.py", "particle_systems", "header_particle_systems", (1,), "psf_")
    refactor_simple_flag_table("module_skills.py", "skills", "header_skills", (2,), "sf_", skill_flag_fn)
    refactor_simple_flag_table("module_quests.py", "quests", "header_quests", (2,), "qf_")
    refactor_simple_flag_table("module_presentations.py", "presentations", "header_presentations", (1,), "prsntf_")
    refactor_simple_flag_table("module_scene_props.py", "scene_props", "header_scene_props", (1,), "sokf_", scene_prop_flag_fn)


if __name__ == "__main__":
    main()
