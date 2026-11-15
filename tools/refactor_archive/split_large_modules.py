#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Split large ModuleSystem files into clean domain packages with 0-byte parity."""

import ast
from pathlib import Path

MS_DIR = Path(__file__).resolve().parent.parent.parent


def split_list_module(
    filename: str,
    attr: str,
    pkg_name: str,
    chunks: list[tuple[str, int, int]],
    extra_preamble: str = "",
) -> None:
    path = MS_DIR / filename
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    tree = ast.parse("".join(lines))

    assign_node = next(
        n for n in tree.body
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and getattr(n.targets[0], "id", None) == attr
    )
    list_node = assign_node.value
    assert isinstance(list_node, ast.List)
    elts = list_node.elts
    assert chunks[0][1] == 0 and chunks[-1][2] == len(elts)
    for a, b in zip(chunks, chunks[1:]):
        assert a[2] == b[1]

    # Preamble before `attr = [`
    preamble = "".join(lines[: assign_node.lineno - 1])
    if extra_preamble:
        preamble = preamble.rstrip() + "\n" + extra_preamble.lstrip()

    pkg_dir = MS_DIR / pkg_name
    pkg_dir.mkdir(exist_ok=True)
    (pkg_dir / "__init__.py").write_text(
        f"# -*- coding: utf-8 -*-\n\"\"\"Modularized {attr} package.\"\"\"\n",
        encoding="utf-8",
    )

    # Opening boundary for element 0 starts right after `attr = [` line
    list_open_line = list_node.lineno  # 1-indexed line with `[`
    for mod_name, start_idx, end_idx in chunks:
        if start_idx == 0:
            slice_start = list_open_line + 1
        else:
            slice_start = elts[start_idx - 1].end_lineno + 1
        slice_end = elts[end_idx - 1].end_lineno
        body_lines = "".join(lines[slice_start - 1 : slice_end])
        # Ensure last element line inside slice ends with newline (and strip nothing inside)
        if not body_lines.endswith("\n"):
            body_lines += "\n"
        out_code = (
            f"{preamble.rstrip()}\n\n"
            f"{attr} = [\n"
            f"{body_lines}"
            f"]\n"
        )
        (pkg_dir / f"{mod_name}.py").write_text(out_code, encoding="utf-8")

    return preamble, lines[list_node.end_lineno :]


def main() -> None:
    # 1. module_game_menus.py (1312)
    split_list_module(
        "module_game_menus.py",
        "game_menus",
        "menus",
        [
            ("menus_01_start_camp", 0, 250),
            ("menus_02_camp_occult", 250, 498),
            ("menus_03_battle_centers", 498, 650),
            ("menus_04_rituals_masks", 650, 900),
            ("menus_05_village_craft", 900, 1150),
            ("menus_06_cards_misc", 1150, 1312),
        ],
    )
    (MS_DIR / "module_game_menus.py").write_text(
        "# -*- coding: utf-8 -*-\n"
        "from menus.menus_01_start_camp import game_menus as _menus_01\n"
        "from menus.menus_02_camp_occult import game_menus as _menus_02\n"
        "from menus.menus_03_battle_centers import game_menus as _menus_03\n"
        "from menus.menus_04_rituals_masks import game_menus as _menus_04\n"
        "from menus.menus_05_village_craft import game_menus as _menus_05\n"
        "from menus.menus_06_cards_misc import game_menus as _menus_06\n\n"
        "game_menus = (\n"
        "    _menus_01 + _menus_02 + _menus_03 +\n"
        "    _menus_04 + _menus_05 + _menus_06\n"
        ")\n",
        encoding="utf-8",
    )

    # 2. module_dialogs.py (3413)
    split_list_module(
        "module_dialogs.py",
        "dialogs",
        "dialogs",
        [
            ("dialogs_01_special_npcs_a", 0, 550),
            ("dialogs_02_special_npcs_b", 550, 1150),
            ("dialogs_03_companions_party", 1150, 1750),
            ("dialogs_04_lords_quests", 1750, 2450),
            ("dialogs_05_ladies_town_bandits", 2450, 3413),
        ],
    )
    (MS_DIR / "module_dialogs.py").write_text(
        "# -*- coding: utf-8 -*-\n"
        "from dialogs.dialogs_01_special_npcs_a import dialogs as _dialogs_01\n"
        "from dialogs.dialogs_02_special_npcs_b import dialogs as _dialogs_02\n"
        "from dialogs.dialogs_03_companions_party import dialogs as _dialogs_03\n"
        "from dialogs.dialogs_04_lords_quests import dialogs as _dialogs_04\n"
        "from dialogs.dialogs_05_ladies_town_bandits import dialogs as _dialogs_05\n\n"
        "dialogs = (\n"
        "    _dialogs_01 + _dialogs_02 + _dialogs_03 +\n"
        "    _dialogs_04 + _dialogs_05\n"
        ")\n",
        encoding="utf-8",
    )

    # 3. module_scripts.py (361)
    split_list_module(
        "module_scripts.py",
        "scripts",
        "scripts",
        [
            ("scripts_01_game_hooks", 0, 29),
            ("scripts_02_world_economy", 29, 160),
            ("scripts_03_combat_ai", 160, 222),
            ("scripts_04_town_quests", 222, 295),
            ("scripts_05_companions_notes", 295, 361),
        ],
    )
    (MS_DIR / "module_scripts.py").write_text(
        "# -*- coding: utf-8 -*-\n"
        "from scripts.scripts_01_game_hooks import scripts as _scripts_01\n"
        "from scripts.scripts_02_world_economy import scripts as _scripts_02\n"
        "from scripts.scripts_03_combat_ai import scripts as _scripts_03\n"
        "from scripts.scripts_04_town_quests import scripts as _scripts_04\n"
        "from scripts.scripts_05_companions_notes import scripts as _scripts_05\n\n"
        "scripts = (\n"
        "    _scripts_01 + _scripts_02 + _scripts_03 +\n"
        "    _scripts_04 + _scripts_05\n"
        ")\n",
        encoding="utf-8",
    )

    # 4. module_troops.py (850 + presets + upgrades)
    troop_lines = (MS_DIR / "module_troops.py").read_text(encoding="utf-8").splitlines(keepends=True)
    troop_tree = ast.parse("".join(troop_lines))
    troop_assign = next(
        n for n in troop_tree.body
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and getattr(n.targets[0], "id", None) == "troops"
    )
    presets_code = "".join(troop_lines[: troop_assign.lineno - 1]).rstrip() + "\n"
    upgrades_lines = [l for l in troop_lines[troop_assign.value.end_lineno :] if l.strip() and not l.strip().startswith("#")]

    # Temporarily slice troops using split_list_module, importing troops_presets
    troop_imports_end = max(n.end_lineno for n in troop_tree.body if isinstance(n, ast.ImportFrom))
    # Rewrite module_troops.py header? No, let's put presets into troops/troops_presets.py first!
    troops_dir = MS_DIR / "troops"
    troops_dir.mkdir(exist_ok=True)
    (troops_dir / "__init__.py").write_text(
        "# -*- coding: utf-8 -*-\n\"\"\"Modularized troops package.\"\"\"\n",
        encoding="utf-8",
    )
    (troops_dir / "troops_presets.py").write_text(presets_code, encoding="utf-8")

    upg_body = "\n".join("    " + l.strip() for l in upgrades_lines)
    (troops_dir / "troops_upgrades.py").write_text(
        "# -*- coding: utf-8 -*-\n"
        "from header_troops import upgrade, upgrade2\n\n\n"
        "def apply_troop_upgrades(troops):\n"
        f"{upg_body}\n",
        encoding="utf-8",
    )

    # Slice troop chunks manually from AST
    troop_elts = troop_assign.value.elts
    troop_header = "".join(troop_lines[:troop_imports_end]).rstrip() + "\nfrom troops.troops_presets import *\n"
    t_chunks = [
        ("troops_01_sns_regulars", 0, 323),
        ("troops_02_heroes_lords", 323, 513),
        ("troops_03_npcs_centers", 513, 850),
    ]
    list_open_line = troop_assign.value.lineno
    for mod_name, start_idx, end_idx in t_chunks:
        slice_start = (list_open_line + 1) if start_idx == 0 else (troop_elts[start_idx - 1].end_lineno + 1)
        slice_end = troop_elts[end_idx - 1].end_lineno
        body_lines = "".join(troop_lines[slice_start - 1 : slice_end])
        if not body_lines.endswith("\n"):
            body_lines += "\n"
        (troops_dir / f"{mod_name}.py").write_text(
            f"{troop_header.rstrip()}\n\n"
            f"troops = [\n"
            f"{body_lines}"
            f"]\n",
            encoding="utf-8",
        )

    (MS_DIR / "module_troops.py").write_text(
        "# -*- coding: utf-8 -*-\n"
        "from troops.troops_presets import *\n"
        "from troops.troops_01_sns_regulars import troops as _troops_01\n"
        "from troops.troops_02_heroes_lords import troops as _troops_02\n"
        "from troops.troops_03_npcs_centers import troops as _troops_03\n"
        "from troops.troops_upgrades import apply_troop_upgrades\n\n"
        "troops = _troops_01 + _troops_02 + _troops_03\n"
        "apply_troop_upgrades(troops)\n",
        encoding="utf-8",
    )
    print("[split] Modularized menus/, dialogs/, scripts/, troops/ successfully.")


if __name__ == "__main__":
    main()
