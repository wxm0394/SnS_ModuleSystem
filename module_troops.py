# -*- coding: utf-8 -*-
from troops.troops_presets import *
from troops.troops_01_sns_regulars import troops as _troops_01
from troops.troops_02_heroes_lords import troops as _troops_02
from troops.troops_03_npcs_centers import troops as _troops_03
from troops.troops_upgrades import apply_troop_upgrades

troops = _troops_01 + _troops_02 + _troops_03
apply_troop_upgrades(troops)
