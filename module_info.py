# -*- coding: utf-8 -*-
import os

_default_dir = "/agent_data/GOG Games/Mount Blade Warband/game/Modules/SolidAndShade_Rebuilt/"
_env_dir = os.environ.get("SNS_EXPORT_DIR")

if _env_dir:
    export_dir = _env_dir if _env_dir.endswith(("/", "\\")) else _env_dir + "/"
elif os.path.isdir(_default_dir):
    export_dir = _default_dir
else:
    _fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_output")
    if not os.path.exists(_fallback_dir):
        os.makedirs(_fallback_dir)
    export_dir = _fallback_dir + "/"
