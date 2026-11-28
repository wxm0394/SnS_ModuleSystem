#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static & export-level integrity checks for SnS_ModuleSystem."""

import ast
import glob
import re
import sys
from pathlib import Path

MS_DIR = Path(__file__).resolve().parent.parent
for _sub in (MS_DIR, MS_DIR / "ID", MS_DIR / "headers", MS_DIR / "process"):
    sys.path.insert(0, str(_sub))

from module_info import export_dir  # noqa: E402
import module_constants as mc  # noqa: E402
import module_dialogs  # noqa: E402
import module_troops  # noqa: E402
import ID_factions  # noqa: E402
import ID_items  # noqa: E402
import ID_map_icons  # noqa: E402
import ID_menus  # noqa: E402
import ID_meshes  # noqa: E402
import ID_parties  # noqa: E402
import ID_quests  # noqa: E402
import ID_scene_props  # noqa: E402
import ID_scenes  # noqa: E402
import ID_scripts  # noqa: E402
import ID_strings  # noqa: E402
import ID_troops  # noqa: E402

PREFIX_TO_ID_MOD = {
    "trp_": ID_troops,
    "itm_": ID_items,
    "p_": ID_parties,
    "fac_": ID_factions,
    "scn_": ID_scenes,
    "qst_": ID_quests,
    "str_": ID_strings,
    "mesh_": ID_meshes,
    "icon_": ID_map_icons,
    "spr_": ID_scene_props,
}

# Pre-existing SnS 1.011 write-only globals kept intentionally
KNOWN_WRITE_ONLY_GLOBALS = {
    "lamentcraftrm",
    "draculanightrm",
    "liveryhowlrm",
    "safehouse",
    "currentlivestock",
}


def source_py_files() -> list[Path]:
    files = []
    for p in sorted(MS_DIR.rglob("*.py")):
        rel = p.relative_to(MS_DIR).as_posix()
        if rel.startswith(("tools/", "Switchyard/", "ID/", "headers/", "process/", "ID_", "header_", "process_")):
            continue
        files.append(p)
    return files


def check_constants_anchors(errors: list[str]) -> None:
    mc_tree = ast.parse((MS_DIR / "module_constants.py").read_text(encoding="utf-8"))
    seen_consts: dict[str, int] = {}
    for node in mc_tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    if t.id in seen_consts:
                        errors.append(f"Duplicate constant definition in module_constants.py: {t.id} at line {node.lineno}")
                    seen_consts[t.id] = node.lineno
    resolved = {}
    for k in dir(mc):
        v = getattr(mc, k)
        if isinstance(v, int):
            resolved[k] = v
        elif isinstance(v, str):
            for pfx, mod in PREFIX_TO_ID_MOD.items():
                if v.startswith(pfx):
                    if not hasattr(mod, v):
                        errors.append(f"Missing anchor in module_constants: {k} = {v!r}")
                    else:
                        resolved[k] = getattr(mod, v)
                    break

    for k, start_v in resolved.items():
        if not k.endswith("_begin"):
            continue
        stem = k[:-6]
        for suffix in ("_end", "_end_minus_one"):
            ek = stem + suffix
            if ek in resolved and start_v > resolved[ek]:
                errors.append(f"Inverted constant range: {k}={start_v} > {ek}={resolved[ek]}")


def check_code_hygiene_and_refs(files: list[Path], errors: list[str]) -> set[str]:
    defined_scripts = {k[7:] for k in dir(ID_scripts) if k.startswith("script_")}
    defined_menus = {
        (k[5:] if k.startswith("menu_") else k[4:])
        for k in dir(ID_menus)
        if k.startswith(("mnu_", "menu_"))
    }
    used_globals = set()

    for p in files:
        txt = p.read_text(encoding="utf-8", errors="replace")
        rel = p.relative_to(MS_DIR).as_posix()

        for m in re.finditer(r"\bop_\d+\b", txt):
            errors.append(f"Residual raw opcode {m.group(0)} in {rel}")
            break
        for m in re.finditer(r'":var_\d+"', txt):
            errors.append(f"Residual compiler var {m.group(0)} in {rel}")
            break
        for m in re.finditer(r"\b\d{15,}\b", txt):
            errors.append(f"Residual 64-bit raw tag mask {m.group(0)} in {rel}")
            break
        for m in re.finditer(r"\(\s*(?:troop|party|faction|scene|item|agent|quest|party_template)_(?:set_slot|get_slot|slot_eq|slot_ge|slot_neq)\s*,\s*[^,]+,\s*(\d+)\b", txt):
            errors.append(f"Raw numeric slot index {m.group(1)} in {rel}")
            break

        for m in re.finditer(r'\(\s*call_script\s*,\s*"script_([^"]+)"', txt):
            if m.group(1) not in defined_scripts:
                errors.append(f"Undefined script {m.group(1)!r} in {rel}")

        for m in re.finditer(r'\(\s*(?:jump_to_menu|change_screen_map_conversation)\s*,\s*"mnu_([^"]+)"', txt):
            if m.group(1) not in defined_menus:
                errors.append(f"Undefined menu mnu_{m.group(1)} in {rel}")

        for m in re.finditer(r'"\$(\w+)"', txt):
            used_globals.add(m.group(1))

    return used_globals


def check_dialogs_and_troops(errors: list[str]) -> None:
    input_states = {d[1] for d in module_dialogs.dialogs}
    valid_targets = input_states | {"close_window", "end"}
    for idx, d in enumerate(module_dialogs.dialogs):
        out_state = d[4]
        if out_state not in valid_targets:
            errors.append(f"Broken dialog target at index {idx}: {out_state!r}")

    upgrade_file = MS_DIR / "troops" / "troops_upgrades.py"
    troop_ids = {t[0] for t in module_troops.troops}
    if upgrade_file.exists():
        tree = ast.parse(upgrade_file.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) in ("upgrade", "upgrade2"):
                for arg in node.args[1:]:
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                        if arg.value not in troop_ids:
                            errors.append(f"Missing troop in upgrade rule: {arg.value!r}")


def check_variables_txt(used_globals: set[str], errors: list[str]) -> None:
    vpath = Path(export_dir) / "variables.txt"
    if not vpath.exists():
        errors.append(f"Missing variables.txt at {vpath}")
        return
    txt_vars = [l.strip() for l in vpath.read_text(encoding="utf-8").splitlines() if l.strip()]
    zombies = [v for v in txt_vars if v not in used_globals]
    if zombies:
        errors.append(
            f"{len(zombies)} dead entries in variables.txt not referenced in Python: {zombies[:8]}"
        )


def main() -> int:
    errors: list[str] = []
    files = source_py_files()
    check_constants_anchors(errors)
    used_globals = check_code_hygiene_and_refs(files, errors)
    check_dialogs_and_troops(errors)
    check_variables_txt(used_globals, errors)

    if errors:
        print(f"[check_module_integrity] FAILED ({len(errors)} errors):", file=sys.stderr)
        for e in errors[:40]:
            print("  -", e, file=sys.stderr)
        return 1

    print(
        f"[check_module_integrity] OK: files={len(files)}, "
        f"dialogs={len(module_dialogs.dialogs)}, troops={len(module_troops.troops)}, "
        f"globals={len(used_globals)} (write-only known={len(KNOWN_WRITE_ONLY_GLOBALS)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
