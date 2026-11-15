#!/usr/bin/env python3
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
        # Invalidate mutable ID_*, module_*, and split data subpackage modules between steps
        for mod_name in list(sys.modules):
            if mod_name != "module_info" and (
                mod_name.startswith(("ID_", "module_", "menus.", "dialogs.", "scripts.", "troops."))
                or mod_name in ("menus", "dialogs", "scripts", "troops")
            ):
                del sys.modules[mod_name]
        importlib.invalidate_caches()
        runpy.run_path(str(script_path), run_name="__main__")

    elapsed = time.perf_counter() - t0
    print(f"=== SnS Single-Process Build Complete in {elapsed:.2f}s ===")


if __name__ == "__main__":
    main()
