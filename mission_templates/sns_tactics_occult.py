# -*- coding: utf-8 -*-
"""
Solid & Shade — Six Signature Occult & Steampunk Tactical Systems (`sns_tactics_occult.py`)
===========================================================================================
Drop-in tactical trigger bundle for `wxm0394/SnS_ModuleSystem` (`mission_templates/`).
Compatible with native Mount & Blade Warband 1.171 / 1.174 opcodes (and optional WSE2).

Usage in `mission_templates/mt_02_battles_sieges.py`:
    from mission_templates.sns_tactics_occult import SNS_OCCULT_TACTICAL_TRIGGERS
    # Append `+ SNS_OCCULT_TACTICAL_TRIGGERS` to `lead_charge` or siege template trigger lists.
"""

from header_common import *
from header_operations import *
from header_mission_templates import *
from header_triggers import *
from header_items import *
from module_constants import *
from ID_items import *
from ID_troops import *
from ID_particle_systems import *
from ID_sounds import *

# ------------------------------------------------------------------------------
# 0. Warband 1.153–1.171 Native Opcode Fallbacks (if not yet in header_operations.py)
# ------------------------------------------------------------------------------
play_sound_at_position              = 599
store_trigger_param_3               = 2070
agent_force_rethink                 = 1732
agent_set_no_death_knock_down_only  = 1733
agent_set_wielded_item              = 1747
agent_fade_out                      = 1749
agent_start_running_away            = 1751
agent_stop_running_away             = 1752
add_point_light_to_entity           = 1961
spawn_scene_prop                    = 1974
agent_set_max_hit_points            = 2090
agent_set_damage_modifier           = 2091
agent_set_accuracy_modifier         = 2092
agent_set_speed_modifier            = 2093
agent_set_reload_speed_modifier     = 2094
agent_set_use_speed_modifier        = 2095
agent_set_visibility                = 2096
agent_set_ranged_damage_modifier    = 2099

# Ensure LHS operations are registered in header_operations.lhs_operations even without full 1.171 header upgrade
for _op in (store_trigger_param_3,):
    if _op not in lhs_operations:
        lhs_operations.append(_op)


# ------------------------------------------------------------------------------
# Dedicated Agent & Array Slots (Non-colliding range 60..79)
# ------------------------------------------------------------------------------
slot_agent_sns_sanity               = 60  # 0..100 (100 = calm, <40 = trembling aim, <15 = panic route)
slot_agent_sns_harpoon_pin_timer    = 61  # Seconds remaining of harpoon / electro-net immobilization
slot_agent_sns_overdrive_state      = 62  # 0 = ready, >0 = overdrive active, <0 = steam venting cooldown
slot_agent_sns_regen_locked         = 63  # 1 = regeneration locked by silver / fire / acid wound
slot_agent_sns_is_illuminated       = 64  # 1 = exposed by flare / holy brazier light radius
slot_agent_sns_smoke_blinded        = 65  # 1 = inside dense black-powder smoke cloud
slot_agent_sns_volley_rank          = 66  # 0 = front rank, 1 = rear rank (odd/even staggered fire)

# Berserk third faction team index for unbound abominations
SNS_TEAM_BERSERK_UNBOUND            = 4

# Corpse ring-buffer slots on trp_temp_array_a (stores up to 16 recent human death positions)
# Slot 100: write cursor (0..15)
# Slots 110..125: X cm | Slots 130..145: Y cm | Slots 150..165: Z cm | Slots 170..185: consumed flag
SLOT_FLARE_X                        = 90
SLOT_FLARE_Y                        = 91
SLOT_FLARE_Z                        = 92
SLOT_FLARE_TIMER                    = 93
SLOT_SMOKE_X                        = 95
SLOT_SMOKE_Y                        = 96
SLOT_SMOKE_Z                        = 97
SLOT_SMOKE_TIMER                    = 98
SLOT_CORPSE_RING_CURSOR             = 100
SLOT_CORPSE_X_BASE                  = 110
SLOT_CORPSE_Y_BASE                  = 130
SLOT_CORPSE_Z_BASE                  = 150
SLOT_CORPSE_USED_BASE               = 170


# ==============================================================================
# SYSTEM 1: "Dark Night Fog, Black-Powder Smoke & Flare Illumination"
# ==============================================================================
# Note on Warband Engine Architecture:
# - `ti_on_missile_hit` (-52.0) is an ITEM trigger (`module_items.py`), not a mission trigger.
# - `add_point_light_to_entity` (1961) must run inside `ti_on_init_scene_prop` in `module_scene_props.py`.
# Use the two helper builders below in `module_items.py` and `module_scene_props.py`, while the
# three mission triggers below handle dynamic fog, shadow stealth, and flare exposure.

def build_flare_or_smoke_item_trigger(is_flare: int = 1, flare_prop_id: str = "spr_brazier_with_fire"):
    """
    Attach to flare pistol ammo or steam smoke bombs in `module_items.py`.
    `pos1` automatically holds the exact missile impact coordinates.
    """
    if is_flare:
        return (ti_on_missile_hit, [
            (particle_system_burst, "psys_torch_fire", pos1, 35),
            (set_spawn_position, pos1),
            (spawn_scene_prop, flare_prop_id, 0),
            # Store active flare coordinates in trp_temp_array_a slots 90..92
            (position_get_x, ":fx", pos1),
            (position_get_y, ":fy", pos1),
            (position_get_z, ":fz", pos1),
            (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_X, ":fx"),
            (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_Y, ":fy"),
            (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_Z, ":fz"),
            (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_TIMER, 25),  # 25 seconds burn duration
            (display_message, "@A sanctified flare ignites, piercing the gloom!"),
        ])
    return (ti_on_missile_hit, [
        (particle_system_burst, "psys_pistol_smoke", pos1, 120),
        (position_get_x, ":sx", pos1),
        (position_get_y, ":sy", pos1),
        (position_get_z, ":sz", pos1),
        (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_X, ":sx"),
        (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_Y, ":sy"),
        (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_Z, ":sz"),
        (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_TIMER, 18),  # 18 seconds smoke duration
    ])


def build_flare_scene_prop_trigger(red: int = 480, green: int = 360, blue: int = 140):
    """Attach to flare/brazier scene prop in `module_scene_props.py`."""
    return (ti_on_init_scene_prop, [
        (set_position_delta, 0, 0, 85),
        (set_current_color, red, green, blue),
        (add_point_light_to_entity, 25, 40),
        (particle_system_add_new, "psys_torch_fire"),
    ])


sns_tactics_1_init_fog_and_teams = (ti_before_mission_start, 0, 0, [], [
    # Reset active flare/smoke timers and corpse ring buffer
    (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_TIMER, 0),
    (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_TIMER, 0),
    (troop_set_slot, "trp_temp_array_a", SLOT_CORPSE_RING_CURSOR, 0),
    (try_for_range, ":idx", 0, 16),
        (store_add, ":used_slot", SLOT_CORPSE_USED_BASE, ":idx"),
        (troop_set_slot, "trp_temp_array_a", ":used_slot", 1),
    (try_end),
    # Configure Team 4 as the unbound berserk undead team (hostile to Teams 0, 1, 2, 3)
    (team_set_relation, SNS_TEAM_BERSERK_UNBOUND, 0, -1),
    (team_set_relation, SNS_TEAM_BERSERK_UNBOUND, 1, -1),
    (team_set_relation, SNS_TEAM_BERSERK_UNBOUND, 2, -1),
    (team_set_relation, SNS_TEAM_BERSERK_UNBOUND, 3, -1),
    # Tighten night / occult battle fog
    (try_begin),
        (is_currently_night),
        (set_fog_distance, 140, 0xFF1A241E),
    (try_end),
])

sns_tactics_1_fog_smoke_flare_tick = (1.0, 0, 0, [], [
    (troop_get_slot, ":flare_timer", "trp_temp_array_a", 93),
    (troop_get_slot, ":smoke_timer", "trp_temp_array_a", 98),
    (try_begin),
        (gt, ":flare_timer", 0),
        (val_sub, ":flare_timer", 1),
        (troop_set_slot, "trp_temp_array_a", SLOT_FLARE_TIMER, ":flare_timer"),
        (troop_get_slot, ":fx", "trp_temp_array_a", 90),
        (troop_get_slot, ":fy", "trp_temp_array_a", 91),
        (troop_get_slot, ":fz", "trp_temp_array_a", 92),
        (init_position, pos10),
        (position_set_x, pos10, ":fx"),
        (position_set_y, pos10, ":fy"),
        (position_set_z, pos10, ":fz"),
    (try_end),
    (try_begin),
        (gt, ":smoke_timer", 0),
        (val_sub, ":smoke_timer", 1),
        (troop_set_slot, "trp_temp_array_a", SLOT_SMOKE_TIMER, ":smoke_timer"),
        (troop_get_slot, ":sx", "trp_temp_array_a", 95),
        (troop_get_slot, ":sy", "trp_temp_array_a", 96),
        (troop_get_slot, ":sz", "trp_temp_array_a", 97),
        (init_position, pos11),
        (position_set_x, pos11, ":sx"),
        (position_set_y, pos11, ":sy"),
        (position_set_z, pos11, ":sz"),
        (particle_system_burst, "psys_pistol_smoke", pos11, 35),
    (try_end),

    (try_for_agents, ":cur_agent"),
        (agent_is_alive, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (agent_get_troop_id, ":troop_id", ":cur_agent"),
        (agent_get_position, pos1, ":cur_agent"),

        # 1A. Shadow / Ghost / Vampire Night Stealth vs Flare Reveal
        (try_begin),
            (this_or_next|eq, ":troop_id", trp_brollachan),
            (this_or_next|eq, ":troop_id", trp_homunculus),
            (this_or_next|eq, ":troop_id", trp_shadowwarrior),
            (this_or_next|eq, ":troop_id", trp_grue),
            (eq, ":troop_id", trp_vampire),
            (assign, ":revealed", 0),
            (try_begin),
                (gt, ":flare_timer", 0),
                (get_distance_between_positions, ":dist_flare", pos1, pos10),
                (lt, ":dist_flare", 1800),  # Within 18m of flare
                (assign, ":revealed", 1),
            (try_end),
            (try_begin),
                (eq, ":revealed", 1),
                (agent_set_visibility, ":cur_agent", 1),
                (agent_set_speed_modifier, ":cur_agent", 90),
                (agent_set_slot, ":cur_agent", slot_agent_sns_is_illuminated, 1),
            (else_try),
                (is_currently_night),
                (agent_set_visibility, ":cur_agent", 0),
                (agent_set_speed_modifier, ":cur_agent", 125),
                (agent_set_slot, ":cur_agent", slot_agent_sns_is_illuminated, 0),
            (try_end),
        (try_end),

        # 1B. Black-Powder Smoke Blindness on Ranged Gunners
        (try_begin),
            (gt, ":smoke_timer", 0),
            (get_distance_between_positions, ":dist_smoke", pos1, pos11),
            (lt, ":dist_smoke", 1200),  # Inside 12m smoke cloud
            (agent_set_accuracy_modifier, ":cur_agent", 20),
            (agent_set_ranged_damage_modifier, ":cur_agent", 50),
            (agent_set_slot, ":cur_agent", slot_agent_sns_smoke_blinded, 1),
        (else_try),
            (agent_slot_eq, ":cur_agent", slot_agent_sns_smoke_blinded, 1),
            (agent_set_accuracy_modifier, ":cur_agent", 100),
            (agent_set_ranged_damage_modifier, ":cur_agent", 100),
            (agent_set_slot, ":cur_agent", slot_agent_sns_smoke_blinded, 0),
        (try_end),
    (try_end),
])


# ==============================================================================
# SYSTEM 2: "Necromancer Anchor Decapitation & Battlefield Corpse Raising"
# ==============================================================================
sns_tactics_2_record_corpse_on_death = (ti_on_agent_killed_or_wounded, 0, 0, [], [
    (store_trigger_param_1, ":dead_agent"),
    (agent_is_human, ":dead_agent"),
    (agent_get_troop_id, ":dead_troop", ":dead_agent"),
    # Record only living human casualties as raiseable corpses
    (neg|is_between, ":dead_troop", trp_undead1, trp_vampire),
    (agent_get_position, pos1, ":dead_agent"),
    (position_get_x, ":cx", pos1),
    (position_get_y, ":cy", pos1),
    (position_get_z, ":cz", pos1),
    (troop_get_slot, ":cursor", "trp_temp_array_a", SLOT_CORPSE_RING_CURSOR),
    (store_add, ":sx", SLOT_CORPSE_X_BASE, ":cursor"),
    (store_add, ":sy", SLOT_CORPSE_Y_BASE, ":cursor"),
    (store_add, ":sz", SLOT_CORPSE_Z_BASE, ":cursor"),
    (store_add, ":su", SLOT_CORPSE_USED_BASE, ":cursor"),
    (troop_set_slot, "trp_temp_array_a", ":sx", ":cx"),
    (troop_set_slot, "trp_temp_array_a", ":sy", ":cy"),
    (troop_set_slot, "trp_temp_array_a", ":sz", ":cz"),
    (troop_set_slot, "trp_temp_array_a", ":su", 0),
    (val_add, ":cursor", 1),
    (val_mod, ":cursor", 16),
    (troop_set_slot, "trp_temp_array_a", SLOT_CORPSE_RING_CURSOR, ":cursor"),
])

sns_tactics_2_necro_raise_and_anchor_check = (3.0, 0, 0, [], [
    (assign, ":necro_anchor_alive", 0),
    (assign, ":necro_team", -1),
    (assign, ":necro_troop_type", trp_undead1),

    (try_for_agents, ":cur_agent"),
        (agent_is_alive, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (agent_get_troop_id, ":troop_id", ":cur_agent"),
        (try_begin),
            (this_or_next|eq, ":troop_id", trp_necromancerleader),
            (this_or_next|eq, ":troop_id", trp_fleshburnerleader),
            (this_or_next|eq, ":troop_id", trp_plaguedoctorleader),
            (this_or_next|eq, ":troop_id", trp_bloodpreserverleader),
            (this_or_next|eq, ":troop_id", trp_hellraiserleader),
            (this_or_next|eq, ":troop_id", trp_shadowlordleader),
            (this_or_next|eq, ":troop_id", trp_demilich),
            (eq, ":troop_id", trp_hades),
            (assign, ":necro_anchor_alive", 1),
            (agent_get_team, ":necro_team", ":cur_agent"),
            # Map commander school to raised corpse variant:
            # Fleshburner / Western -> Burned Zombie; Plaguedoctor / Whaler -> Putrid Zombie;
            # Bloodpreserver / White Guard -> Preserved Zombie; Necromancer / Inquisition -> Base Zombie
            (try_begin),
                (eq, ":troop_id", trp_fleshburnerleader),
                (assign, ":necro_troop_type", trp_burned1),
            (else_try),
                (eq, ":troop_id", trp_plaguedoctorleader),
                (assign, ":necro_troop_type", trp_putrid1),
            (else_try),
                (eq, ":troop_id", trp_bloodpreserverleader),
                (assign, ":necro_troop_type", trp_preserved1),
            (else_try),
                (assign, ":necro_troop_type", trp_undead1),
            (try_end),
        (try_end),
    (try_end),

    # 2A. If a Necromancer Anchor is alive, raise 1 fallen corpse from the ring buffer every 3s
    (try_begin),
        (eq, ":necro_anchor_alive", 1),
        (assign, ":raised_one", 0),
        (try_for_range, ":idx", 0, 16),
            (eq, ":raised_one", 0),
            (store_add, ":su", SLOT_CORPSE_USED_BASE, ":idx"),
            (troop_slot_eq, "trp_temp_array_a", ":su", 0),
            (troop_set_slot, "trp_temp_array_a", ":su", 1),
            (store_add, ":sx", SLOT_CORPSE_X_BASE, ":idx"),
            (store_add, ":sy", SLOT_CORPSE_Y_BASE, ":idx"),
            (store_add, ":sz", SLOT_CORPSE_Z_BASE, ":idx"),
            (troop_get_slot, ":cx", "trp_temp_array_a", ":sx"),
            (troop_get_slot, ":cy", "trp_temp_array_a", ":sy"),
            (troop_get_slot, ":cz", "trp_temp_array_a", ":sz"),
            (init_position, pos2),
            (position_set_x, pos2, ":cx"),
            (position_set_y, pos2, ":cy"),
            (position_set_z, pos2, ":cz"),
            (particle_system_burst, "psys_torch_smoke", pos2, 40),
            (set_spawn_position, pos2),
            (spawn_agent, ":necro_troop_type"),
            (agent_set_team, reg0, ":necro_team"),
            (play_sound_at_position, "snd_gong", pos2),
            (display_message, "@A fallen corpse spasms and rises under dark necromancy!"),
            (assign, ":raised_one", 1),
        (try_end),
    (else_try),
        # 2B. Anchor Decapitated: Low-tier zombies crumble; High-tier Abominations go Berserk (Team 4)
        (try_for_agents, ":cur_agent"),
            (agent_is_alive, ":cur_agent"),
            (agent_is_human, ":cur_agent"),
            (agent_get_troop_id, ":troop_id", ":cur_agent"),
            (try_begin),
                # Low-tier puppets crumble without a controlling anchor
                (this_or_next|eq, ":troop_id", trp_patchwork),
                (this_or_next|eq, ":troop_id", trp_undead1),
                (this_or_next|eq, ":troop_id", trp_burned1),
                (this_or_next|eq, ":troop_id", trp_putrid1),
                (eq, ":troop_id", trp_preserved1),
                (agent_deliver_damage_to_agent, ":cur_agent", ":cur_agent", 15),
            (else_try),
                # High-tier Abominations & Demons break control and attack all living & dead (Team 4)
                (this_or_next|eq, ":troop_id", trp_abomination),
                (this_or_next|eq, ":troop_id", trp_abominationburned),
                (this_or_next|eq, ":troop_id", trp_abominationputrid),
                (this_or_next|eq, ":troop_id", trp_abominationpreserved),
                (eq, ":troop_id", trp_demon),
                (agent_get_team, ":cur_team", ":cur_agent"),
                (neq, ":cur_team", SNS_TEAM_BERSERK_UNBOUND),
                (agent_set_team, ":cur_agent", SNS_TEAM_BERSERK_UNBOUND),
                (agent_force_rethink, ":cur_agent"),
                (display_message, "@With the Necromancer slain, an Abomination breaks its chains and rampages indiscriminately!"),
            (try_end),
        (try_end),
    (try_end),
])


# ==============================================================================
# SYSTEM 3: "Sanity Contamination vs Inquisition Holy Sanctuary Aura"
# ==============================================================================
sns_tactics_3_init_sanity = (ti_on_agent_spawn, 0, 0, [], [
    (store_trigger_param_1, ":agent_no"),
    (agent_is_human, ":agent_no"),
    (agent_set_slot, ":agent_no", slot_agent_sns_sanity, 100),
    (store_mod, ":rank_parity", ":agent_no", 2),
    (agent_set_slot, ":agent_no", slot_agent_sns_volley_rank, ":rank_parity"),
])

sns_tactics_3_sanity_and_holy_aura_tick = (2.0, 0, 0, [], [
    (try_for_agents, ":cur_agent"),
        (agent_is_alive, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (agent_get_troop_id, ":troop_id", ":cur_agent"),
        # Only living human soldiers experience Sanity / Dread decay
        (neg|is_between, ":troop_id", trp_hades, trp_necro_prison_guard),
        (agent_get_position, pos1, ":cur_agent"),
        (agent_get_team, ":my_team", ":cur_agent"),
        (agent_get_slot, ":sanity", ":cur_agent", slot_agent_sns_sanity),

        (assign, ":dread_delta", 0),
        (try_for_agents, ":other_agent"),
            (agent_is_alive, ":other_agent"),
            (agent_is_human, ":other_agent"),
            (agent_get_troop_id, ":other_troop", ":other_agent"),
            (agent_get_position, pos2, ":other_agent"),
            (get_distance_between_positions, ":dist", pos1, pos2),
            (try_begin),
                # Nearby Abominations, Horrors, Demons, or Demiliches drain Sanity rapidly
                (lt, ":dist", 1000),  # Within 10m
                (this_or_next|eq, ":other_troop", trp_abomination),
                (this_or_next|eq, ":other_troop", trp_abominationburned),
                (this_or_next|eq, ":other_troop", trp_abominationputrid),
                (this_or_next|eq, ":other_troop", trp_abominationpreserved),
                (this_or_next|eq, ":other_troop", trp_demon),
                (this_or_next|eq, ":other_troop", trp_destroyer),
                (eq, ":other_troop", trp_demilich),
                (val_sub, ":dread_delta", 18),
            (else_try),
                # Friendly Slayer / Priest / Hero within 12m provides Sanctuary Aura (+12 Sanity)
                (lt, ":dist", 1200),
                (agent_get_team, ":other_team", ":other_agent"),
                (eq, ":other_team", ":my_team"),
                (this_or_next|eq, ":other_troop", trp_slayer),
                (eq, ":other_troop", trp_player),
                (val_add, ":dread_delta", 12),
            (try_end),
        (try_end),

        (val_add, ":sanity", ":dread_delta"),
        (val_max, ":sanity", 0),
        (val_min, ":sanity", 100),
        (agent_set_slot, ":cur_agent", slot_agent_sns_sanity, ":sanity"),

        # Stage 1 Dread (<40 Sanity): trembling hands & broken aim
        # Stage 2 Mind Collapse (<15 Sanity): uncontrollable terror rout
        (try_begin),
            (lt, ":sanity", 15),
            (agent_start_running_away, ":cur_agent"),
        (else_try),
            (lt, ":sanity", 40),
            (agent_set_accuracy_modifier, ":cur_agent", 25),
            (agent_set_reload_speed_modifier, ":cur_agent", 60),
        (else_try),
            (ge, ":sanity", 50),
            (agent_stop_running_away, ":cur_agent"),
        (try_end),
    (try_end),
])


# ==============================================================================
# SYSTEM 4 & 5: "Whaler Harpoon Pinning, Electro-Overdrive & Occult Weakness AI"
# ==============================================================================
sns_tactics_4_5_on_agent_hit = (ti_on_agent_hit, 0, 0, [], [
    (store_trigger_param_1, ":victim_agent"),
    (store_trigger_param_2, ":attacker_agent"),
    (store_trigger_param_3, ":raw_damage"),
    (assign, ":weapon_item", reg0),
    (agent_is_human, ":victim_agent"),
    (agent_get_troop_id, ":victim_troop", ":victim_agent"),

    # 4A. Whaler Harpoon / Throwing Spear / Crossbow Pinning on Giant Abominations & Golems
    (try_begin),
        (this_or_next|eq, ":victim_troop", trp_abomination),
        (this_or_next|eq, ":victim_troop", trp_abominationburned),
        (this_or_next|eq, ":victim_troop", trp_abominationputrid),
        (this_or_next|eq, ":victim_troop", trp_abominationpreserved),
        (this_or_next|eq, ":victim_troop", trp_golem),
        (this_or_next|eq, ":victim_troop", trp_irongolem),
        (this_or_next|eq, ":victim_troop", trp_bloodengine),
        (eq, ":victim_troop", trp_vampire),
        (gt, ":weapon_item", 0),
        (this_or_next|eq, ":weapon_item", itm_jarid),
        (this_or_next|eq, ":weapon_item", itm_javelin),
        (this_or_next|eq, ":weapon_item", itm_throwing_daggers),
        (this_or_next|eq, ":weapon_item", itm_sniper_crossbow),
        (eq, ":weapon_item", itm_dartgun),
        (agent_set_speed_modifier, ":victim_agent", 15),
        (agent_set_slot, ":victim_agent", slot_agent_sns_harpoon_pin_timer, 6),
        (agent_get_position, pos1, ":victim_agent"),
        (particle_system_burst, "psys_game_blood_2", pos1, 25),
        (display_message, "@Heavy harpoon impact! The behemoth is pinned down!"),
    (try_end),

    # 5A. Occult Material Weakness & Ethereal Damage Mitigation
    # Shadow / Ethereal creatures shrug off normal iron (75% reduction) unless struck by Silver or Ghostwood
    (try_begin),
        (this_or_next|eq, ":victim_troop", trp_brollachan),
        (this_or_next|eq, ":victim_troop", trp_homunculus),
        (this_or_next|eq, ":victim_troop", trp_shadowwarrior),
        (this_or_next|eq, ":victim_troop", trp_royalguard),
        (eq, ":victim_troop", trp_robinghost),
        (assign, ":is_occult_weapon", 0),
        (try_begin),
            (this_or_next|eq, ":weapon_item", itm_silverrifle),
            (this_or_next|eq, ":weapon_item", itm_silverbowie),
            (this_or_next|eq, ":weapon_item", itm_silverhammer),
            (this_or_next|eq, ":weapon_item", itm_quicksilver_rapier),
            (this_or_next|eq, ":weapon_item", itm_quicksilver_dagger_dual),
            (this_or_next|eq, ":weapon_item", itm_bloodletter),
            (this_or_next|eq, ":weapon_item", itm_ghostwood_sword),
            (this_or_next|eq, ":weapon_item", itm_heavy_ghostwood_sword),
            (this_or_next|eq, ":weapon_item", itm_ghostwood_mace),
            (this_or_next|eq, ":weapon_item", itm_ghostwood_lance),
            (this_or_next|eq, ":weapon_item", itm_ghostwood_bow),
            (this_or_next|eq, ":weapon_item", itm_ghostwood_crossbow),
            (eq, ":weapon_item", itm_spirit_sword),
            (assign, ":is_occult_weapon", 1),
        (try_end),
        (try_begin),
            (eq, ":is_occult_weapon", 1),
            # Bonus +50% sanctified / ghostwood damage
            (store_div, ":bonus_dmg", ":raw_damage", 2),
            (gt, ":bonus_dmg", 0),
            (agent_deliver_damage_to_agent, ":attacker_agent", ":victim_agent", ":bonus_dmg"),
        (else_try),
            # Refund 75% of normal iron damage to simulate spectral phasing
            (store_agent_hit_points, ":cur_hp", ":victim_agent", 1),
            (store_mul, ":refund", ":raw_damage", 3),
            (val_div, ":refund", 4),
            (val_add, ":cur_hp", ":refund"),
            (agent_set_hit_points, ":victim_agent", ":cur_hp", 1),
        (try_end),
    (try_end),

    # 5B. Silver / Fire locks Vampire, Werewolf & Abomination regeneration
    (try_begin),
        (this_or_next|eq, ":victim_troop", trp_vampire),
        (this_or_next|eq, ":victim_troop", trp_werewolf),
        (eq, ":victim_troop", trp_abomination),
        (this_or_next|eq, ":weapon_item", itm_silverrifle),
        (this_or_next|eq, ":weapon_item", itm_silverbowie),
        (this_or_next|eq, ":weapon_item", itm_silverhammer),
        (this_or_next|eq, ":weapon_item", itm_quicksilver_rapier),
        (eq, ":weapon_item", itm_bloodletter),
        (agent_set_slot, ":victim_agent", slot_agent_sns_regen_locked, 1),
    (try_end),
])

sns_tactics_4_5_recovery_and_autoswap_tick = (1.0, 0, 0, [], [
    (try_for_agents, ":cur_agent"),
        (agent_is_alive, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (agent_get_troop_id, ":troop_id", ":cur_agent"),

        # 4B. Harpoon pin countdown recovery
        (agent_get_slot, ":pin_timer", ":cur_agent", slot_agent_sns_harpoon_pin_timer),
        (try_begin),
            (gt, ":pin_timer", 0),
            (val_sub, ":pin_timer", 1),
            (agent_set_slot, ":cur_agent", slot_agent_sns_harpoon_pin_timer, ":pin_timer"),
            (try_begin),
                (eq, ":pin_timer", 0),
                (agent_set_speed_modifier, ":cur_agent", 100),
            (try_end),
        (try_end),

        # 4C. Steam / Electro-Engine Overdrive -> Venting Cycle
        (try_begin),
            (this_or_next|eq, ":troop_id", trp_bloodengine),
            (this_or_next|eq, ":troop_id", trp_sludgeengine),
            (eq, ":troop_id", trp_irongolem),
            (agent_get_slot, ":od_state", ":cur_agent", slot_agent_sns_overdrive_state),
            (try_begin),
                (eq, ":od_state", 0),
                # Trigger 5s overdrive surge
                (agent_set_speed_modifier, ":cur_agent", 160),
                (agent_set_damage_modifier, ":cur_agent", 140),
                (agent_set_slot, ":cur_agent", slot_agent_sns_overdrive_state, 5),
            (else_try),
                (gt, ":od_state", 1),
                (val_sub, ":od_state", 1),
                (agent_set_slot, ":cur_agent", slot_agent_sns_overdrive_state, ":od_state"),
            (else_try),
                (eq, ":od_state", 1),
                # Enter 4s steam-venting overheat vulnerability window
                (agent_set_speed_modifier, ":cur_agent", 45),
                (agent_set_damage_modifier, ":cur_agent", 80),
                (agent_get_position, pos1, ":cur_agent"),
                (particle_system_burst, "psys_pistol_smoke", pos1, 60),
                (agent_set_slot, ":cur_agent", slot_agent_sns_overdrive_state, -4),
            (else_try),
                (lt, ":od_state", 0),
                (val_add, ":od_state", 1),
                (agent_set_slot, ":cur_agent", slot_agent_sns_overdrive_state, ":od_state"),
            (try_end),
        (try_end),

        # 5C. Vampire / Abomination Regeneration (unless locked by Silver)
        (try_begin),
            (this_or_next|eq, ":troop_id", trp_vampire),
            (this_or_next|eq, ":troop_id", trp_werewolf),
            (eq, ":troop_id", trp_abomination),
            (agent_slot_eq, ":cur_agent", slot_agent_sns_regen_locked, 0),
            (store_agent_hit_points, ":hp", ":cur_agent", 0),
            (lt, ":hp", 100),
            (val_add, ":hp", 3),
            (val_min, ":hp", 100),
            (agent_set_hit_points, ":cur_agent", ":hp", 0),
        (try_end),

        # 5D. Witch-Hunter / Slayer Smart Silver Offhand Auto-Swap against nearby Occult foes
        (try_begin),
            (eq, ":troop_id", trp_slayer),
            (agent_has_item_equipped, ":cur_agent", itm_silverbowie),
            (agent_get_position, pos1, ":cur_agent"),
            (try_for_agents, ":foe"),
                (agent_is_alive, ":foe"),
                (agent_get_troop_id, ":foe_troop", ":foe"),
                (this_or_next|eq, ":foe_troop", trp_werewolf),
                (this_or_next|eq, ":foe_troop", trp_vampire),
                (eq, ":foe_troop", trp_shadowwarrior),
                (agent_get_position, pos2, ":foe"),
                (get_distance_between_positions, ":d", pos1, pos2),
                (lt, ":d", 600),
                (agent_set_wielded_item, ":cur_agent", itm_silverbowie),
            (try_end),
        (try_end),
    (try_end),
])


# ==============================================================================
# SYSTEM 6: "Hold-Fire Staggered Volley Line vs Fearless Horde Pressure"
# ==============================================================================
sns_tactics_6_staggered_volley_tick = (2.0, 0, 0, [
    (store_mission_timer_a, ":mission_sec"),
], [
    (store_mission_timer_a, ":mission_sec"),
    (store_div, ":phase_window", ":mission_sec", 2),
    (store_mod, ":active_volley_rank", ":phase_window", 2),

    (try_for_agents, ":cur_agent"),
        (agent_is_alive, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (agent_get_troop_id, ":troop_id", ":cur_agent"),
        (agent_get_position, pos1, ":cur_agent"),
        (agent_get_team, ":my_team", ":cur_agent"),

        # Find closest enemy distance
        (assign, ":min_enemy_dist", 99999),
        (try_for_agents, ":enemy"),
            (agent_is_alive, ":enemy"),
            (agent_is_human, ":enemy"),
            (agent_get_team, ":e_team", ":enemy"),
            (teams_are_enemies, ":my_team", ":e_team"),
            (agent_get_position, pos2, ":enemy"),
            (get_distance_between_positions, ":d", pos1, pos2),
            (lt, ":d", ":min_enemy_dist"),
            (assign, ":min_enemy_dist", ":d"),
        (try_end),

        # Staggered odd/even rank volley control & close-quarters bayonet/axe switch
        (try_begin),
            (lt, ":min_enemy_dist", 700),  # Enemy breached within 7m redline -> force melee
            (agent_ai_set_always_attack_in_melee, ":cur_agent", 1),
        (else_try),
            (lt, ":min_enemy_dist", 4500),  # Inside 45m effective volley kill-zone
            (agent_ai_set_always_attack_in_melee, ":cur_agent", 0),
            (agent_get_slot, ":my_rank", ":cur_agent", slot_agent_sns_volley_rank),
            (try_begin),
                (eq, ":my_rank", ":active_volley_rank"),
                (agent_set_reload_speed_modifier, ":cur_agent", 135),
                (agent_set_accuracy_modifier, ":cur_agent", 120),
            (else_try),
                (agent_set_reload_speed_modifier, ":cur_agent", 40),
            (try_end),
        (try_end),
    (try_end),
])


SNS_OCCULT_TACTICAL_TRIGGERS = [
    sns_tactics_1_init_fog_and_teams,
    sns_tactics_1_fog_smoke_flare_tick,
    sns_tactics_2_record_corpse_on_death,
    sns_tactics_2_necro_raise_and_anchor_check,
    sns_tactics_3_init_sanity,
    sns_tactics_3_sanity_and_holy_aura_tick,
    sns_tactics_4_5_on_agent_hit,
    sns_tactics_4_5_recovery_and_autoswap_tick,
    sns_tactics_6_staggered_volley_tick,
]
