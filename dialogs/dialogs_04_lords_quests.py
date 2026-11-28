# -*- coding: utf-8 -*-
from header_common import *
from header_dialogs import *
from header_operations import *
from header_parties import *
from header_item_modifiers import *
from header_skills import *
from header_triggers import *
from ID_troops import *
from ID_party_templates import *
from module_constants import *
from ID_items import *
from ID_mission_templates import *
from ID_music import *
from ID_parties import *
from ID_quests import *
from ID_sounds import *
from header_troops import *
from ID_skills import *
from ID_factions import *
from ID_scenes import *

dialogs = [

  # dlga_companion_recruit_payment:companion_recruit_signup_confirm
  [anyone|auto_proceed, "companion_recruit_payment", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_payment_request, 0),
  ], ".", "companion_recruit_signup_confirm", [
  ]],

  # dlga_companion_recruit_payment:companion_recruit_payment_response
  [anyone, "companion_recruit_payment", [
    (store_sub, ":npc_offset", "$g_talk_troop", 323),
    (store_add, ":dialog_line", "str_npc1_payment", ":npc_offset"),
    (str_store_string, s5, ":dialog_line"),
    (troop_get_slot, reg3, "$g_talk_troop", slot_troop_payment_request),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_payment_response", [
  ]],

  # dlga_companion_recruit_payment_response:companion_recruit_signup_confirm
  [anyone|plyr, "companion_recruit_payment_response", [
    (hero_can_join, p_main_party),
    (troop_get_slot, ":amount_requested", "$g_talk_troop", slot_troop_payment_request),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", ":amount_requested"),
    (assign, reg3, ":amount_requested"),
    (store_sub, ":npc_offset", "$g_talk_troop", 323),
    (store_add, ":dialog_line", "str_npc1_payment_response", ":npc_offset"),
    (str_store_string, s6, ":dialog_line"),
  ], "{s6}", "companion_recruit_signup_confirm", [
    (troop_get_slot, ":amount_requested", "$g_talk_troop", slot_troop_payment_request),
    (gt, ":amount_requested", 0),
    (troop_remove_gold, trp_player, ":amount_requested"),
    (troop_set_slot, "$g_talk_troop", slot_troop_payment_request, 0),
  ]],

  # dlga_companion_recruit_payment_response:close_window
  [anyone|plyr, "companion_recruit_payment_response", [
    (troop_get_slot, ":signup_response_2", "$g_talk_troop", slot_troop_signup_response_2),
    (str_store_string, s7, ":signup_response_2"),
  ], "Sorry. I can't afford that at the moment.", "close_window", [
  ]],

  # dlga_start:companion_recruit_meet_again
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_met_previously, 1),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 0),
  ], "We meet again.", "companion_recruit_meet_again", [
    (troop_set_slot, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ]],

  # dlga_companion_recruit_meet_again:companion_recruit_backstory_delayed
  [anyone|plyr, "companion_recruit_meet_again", [
  ], "So... What have you been doing since our last encounter?", "companion_recruit_backstory_delayed", [
  ]],

  # dlga_companion_recruit_meet_again:close_window
  [anyone|plyr, "companion_recruit_meet_again", [
  ], "Good day to you.", "close_window", [
  ]],

  # dlga_start:companion_recruit_secondchance
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_met_previously, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 0),
  ], "...", "companion_recruit_secondchance", [
    (troop_set_slot, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ]],

  # dlga_start:companion_recruit_secondchance.1
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_met_previously, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 0),
  ], "(Croak?)", "companion_recruit_secondchance", [
    (troop_set_slot, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ]],

  # dlga_start:companion_recruit_secondchance.2
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_met_previously, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 0),
  ], "Yes?", "companion_recruit_secondchance", [
    (troop_set_slot, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ]],

  # dlga_companion_recruit_secondchance:companion_recruit_backstory_b
  [anyone|plyr, "companion_recruit_secondchance", [
  ], "My apologies if I was rude, earlier. What was your story again?", "companion_recruit_backstory_b", [
  ]],

  # dlga_companion_recruit_secondchance:close_window
  [anyone|plyr, "companion_recruit_secondchance", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_companion_recruit_backstory_delayed:companion_recruit_backstory_delayed_response
  [anyone, "companion_recruit_backstory_delayed", [
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "{s5}", "companion_recruit_backstory_delayed_response", [
  ]],

  # dlga_companion_recruit_backstory_delayed_response:companion_recruit_signup_b
  [anyone|plyr, "companion_recruit_backstory_delayed_response", [
  ], "I might be able to use you in my company.", "companion_recruit_signup_b", [
  ]],

  # dlga_companion_recruit_backstory_delayed_response:close_window
  [anyone|plyr, "companion_recruit_backstory_delayed_response", [
  ], "I'll let you know if I hear of anything.", "close_window", [
  ]],

  # dlga_companion_recruit_signup_confirm:close_window
  [anyone, "companion_recruit_signup_confirm", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
  ]],

  # dlga_companion_recruit_signup_confirm:close_window.1
  [anyone, "companion_recruit_signup_confirm", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "(Croak!)", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
  ]],

  # dlga_companion_recruit_signup_confirm:close_window.2
  [anyone, "companion_recruit_signup_confirm", [
  ], "Good! Give me a few moments to prepare and I'll be ready to move.", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
  ]],

  # dlga_start:companion_rehire
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ], "...", "companion_rehire", [
  ]],

  # dlga_start:companion_rehire.1
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ], "Life.", "companion_rehire", [
  ]],

  # dlga_start:companion_rehire.2
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ], "My offer to rejoin you still stands, if you'll have me.", "companion_rehire", [
  ]],

  # dlga_start:companion_rehire
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, pp_history_scattered),
    (assign, ":battle_fate", "str_battle_fate_1"),
    (store_random_in_range, ":fate_roll", 0, 5),
    (val_add, ":battle_fate", ":fate_roll"),
    (str_store_string, s6, ":battle_fate"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "...", "companion_rehire", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_rehire.3
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 1),
    (assign, ":tmp_val", "str_battle_fate_1"),
    (store_random_in_range, ":rand_val", 0, 5),
    (val_add, ":tmp_val", ":rand_val"),
    (str_store_string, s6, ":tmp_val"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "Nevermore! Life!", "companion_rehire", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_rehire.4
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 1),
    (assign, ":tmp_val", "str_battle_fate_1"),
    (store_random_in_range, ":rand_val", 0, 5),
    (val_add, ":tmp_val", ":rand_val"),
    (str_store_string, s6, ":tmp_val"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "It is good to see you alive, {s5}! {s6}, and I did not know whether you had been captured, or slain, or got away. I've been roaming around since then, looking for you. Shall I get my gear together and rejoin your company?", "companion_rehire", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_rehire.5
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_turned_down_twice, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, pp_history_quit),
    (troop_get_slot, ":speech", "$g_talk_troop", slot_troop_rehire_speech),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_rehire", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_was_dismissed
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, pp_history_dismissed),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s21, ":honorific"),
    (troop_get_slot, ":speech", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":speech"),
  ], "...", "companion_was_dismissed", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_was_dismissed.1
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 2),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s21, ":honorific"),
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "Nevermore! Nevermore...", "companion_was_dismissed", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_start:companion_was_dismissed.2
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_playerparty_history, 2),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s21, ":honorific"),
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "It is good to see you, {s21}! To tell you the truth, I had hoped to run into you.", "companion_was_dismissed", [
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 4),
  ]],

  # dlga_companion_was_dismissed:companion_rehire
  [anyone, "companion_was_dismissed", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "...", "companion_rehire", [
  ]],

  # dlga_companion_was_dismissed:companion_rehire.1
  [anyone, "companion_was_dismissed", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "Nevermore?", "companion_rehire", [
  ]],

  # dlga_companion_was_dismissed:companion_rehire.2
  [anyone, "companion_was_dismissed", [
    (troop_get_slot, ":backstory_delayed", "$g_talk_troop", slot_troop_backstory_delayed),
    (str_store_string, s5, ":backstory_delayed"),
  ], "{s5}. Would you want me to rejoin your company?", "companion_rehire", [
  ]],

  # dlga_companion_rehire:companion_recruit_signup_confirm
  [anyone|plyr, "companion_rehire", [
    (hero_can_join, p_main_party),
  ], "Welcome back, my friend!", "companion_recruit_signup_confirm", [
  ]],

  # dlga_companion_rehire:companion_rehire_refused
  [anyone|plyr, "companion_rehire", [
  ], "Sorry, I can't take on anyone else right now now.", "companion_rehire_refused", [
  ]],

  # dlga_companion_rehire_refused:close_window
  [anyone, "companion_rehire_refused", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "close_window", [
  ]],

  # dlga_companion_rehire_refused:close_window.1
  [anyone, "companion_rehire_refused", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Nevermore...", "close_window", [
  ]],

  # dlga_companion_rehire_refused:close_window.2
  [anyone, "companion_rehire_refused", [
  ], "Well... Look me up if you change your mind, eh?", "close_window", [
  ]],

  # dlga_event_triggered:award_fief_to_vassal
  [anyone, "event_triggered", [
    (eq, "$talk_context", 20),
    (ge, "$g_center_taken_by_player_faction", 0),
    (try_begin),
      (call_script, "script_cf_player_kingdom_has_vassals"),
      (str_store_string, s2, "@Do you wish to award it to one of your vassals?"),
    (else_try),
      (str_store_string, s2, "@Who do you wish to give it to?"),
    (try_end),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
    (str_store_string, s5, "@{Sire/My lady}, we have taken {s1}. {s2}"),
  ], "{!}{s5}", "award_fief_to_vassal", [
  ]],

  # dlga_award_fief_to_vassal:award_fief_to_vassal_2
  [anyone|plyr|repeat_for_troops, "award_fief_to_vassal", [
    (store_repeat_object, ":repeat_object"),
    (troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, ":repeat_object", 0),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (str_store_troop_name, s11, ":repeat_object"),
    (call_script, "script_print_troop_owned_centers_in_numbers_to_s0", ":repeat_object"),
    (try_begin),
      (eq, reg0, 0),
      (str_store_string, s1, "@(no fiefs)"),
    (else_try),
      (str_store_string, s1, "@(fiefs: {s0})"),
    (try_end),
  ], "{!}{s11} {s1}.", "award_fief_to_vassal_2", [
    (store_repeat_object, "$temp"),
  ]],

  # dlga_award_fief_to_vassal:award_fief_to_vassal_2.1
  [anyone|plyr, "award_fief_to_vassal", [
    (call_script, "script_print_troop_owned_centers_in_numbers_to_s0", 0),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
    (try_begin),
      (call_script, "script_cf_player_kingdom_has_vassals"),
      (str_store_string, s2, "@(fiefs: {s0})"),
    (else_try),
      (str_clear, s2),
    (try_end),
  ], "I want to have {s1} for myself. {s2}", "award_fief_to_vassal_2", [
    (assign, "$temp", 0),
  ]],

  # dlga_award_fief_to_vassal_2:close_window
  [anyone, "award_fief_to_vassal_2", [
  ], "As you wish, {sire/my lady}. {reg6?I:{reg7?You:{s11}}} will be the new {reg3?lady:lord} of {s1}.", "close_window", [
    (assign, ":temp", "$temp"),
    (call_script, "script_give_center_to_lord", "$g_center_taken_by_player_faction", ":temp", 0),
    (try_begin),
      (party_slot_eq, "$g_center_taken_by_player_faction", slot_party_type, spt_town),
      (try_for_range, ":i_loop", villages_begin, villages_end),
        (party_slot_eq, ":i_loop", slot_village_bound_center, "$g_center_taken_by_player_faction"),
        (store_faction_of_party, ":faction_no", ":i_loop"),
        (eq, ":faction_no", fac_player_supporters_faction),
        (party_get_slot, ":lord", ":i_loop", slot_town_lord),
        (neg|ge, ":lord", 0),
        (call_script, "script_give_center_to_lord", ":i_loop", ":temp", 0),
      (try_end),
    (try_end),
    (assign, reg6, 0),
    (assign, reg7, 0),
    (try_begin),
      (eq, ":temp", "$g_talk_troop"),
      (assign, reg6, 1),
    (else_try),
      (eq, ":temp", 0),
      (assign, reg7, 1),
    (else_try),
      (str_store_troop_name, s11, ":temp"),
    (try_end),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
    (troop_get_type, reg3, ":temp"),
    (val_mod, reg3, 2),
    (assign, "$auto_enter_town", "$g_center_taken_by_player_faction"),
    (assign, "$g_center_taken_by_player_faction", -1),
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_event_triggered:minister_grant_fief_select
  [anyone, "event_triggered", [
    (eq, "$talk_context", 21),
  ], "Which of your fiefs did you wish to grant?", "minister_grant_fief_select", [
  ]],

  # dlga_minister_grant_fief_select:minister_grant_fief_select_recipient
  [anyone|plyr|repeat_for_parties, "minister_grant_fief_select", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", centers_begin, centers_end),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (party_get_slot, ":lord", ":repeat_object", slot_town_lord),
    (try_begin),
      (ge, ":lord", 323),
      (store_troop_faction, ":faction_no_2", ":lord"),
      (neg|eq, ":faction_no_2", fac_player_supporters_faction),
      (assign, ":lord", -1),
    (try_end),
    (neg|gt, ":lord", 0),
    (str_store_party_name, s1, ":repeat_object"),
    (str_clear, s12),
    (try_begin),
      (party_slot_eq, ":repeat_object", slot_town_lord, -1),
      (str_store_string, s12, "@ (unassigned)"),
    (try_end),
  ], "{s1}{s12}", "minister_grant_fief_select_recipient", [
    (store_repeat_object, "$fief_selected"),
  ]],

  # dlga_minister_grant_fief_select:close_window
  [anyone|plyr, "minister_grant_fief_select", [
  ], "Never mind.", "close_window", [
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_minister_grant_fief_select_recipient:minister_grant_fief_select_recipient_choice
  [anyone, "minister_grant_fief_select_recipient", [
  ], "And who will you choose to receive the fief?", "minister_grant_fief_select_recipient_choice", [
  ]],

  # dlga_minister_grant_fief_select_recipient_choice:minister_grant_fief_complete
  [anyone|plyr|repeat_for_troops, "minister_grant_fief_select_recipient_choice", [
    (store_repeat_object, ":repeat_object"),
    (troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (is_between, ":repeat_object", 323, 491),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (str_store_troop_name, s1, ":repeat_object"),
  ], "{s1}", "minister_grant_fief_complete", [
    (store_repeat_object, "$lord_selected"),
  ]],

  # dlga_minister_grant_fief_select_recipient_choice:minister_grant_fief_complete.1
  [anyone|plyr, "minister_grant_fief_select_recipient_choice", [
    (neg|party_slot_eq, "$fief_selected", slot_town_lord, 0),
  ], "I shall hold it myself.", "minister_grant_fief_complete", [
    (assign, "$lord_selected", 0),
  ]],

  # dlga_minister_grant_fief_select_recipient_choice:close_window
  [anyone|plyr, "minister_grant_fief_select_recipient_choice", [
  ], "Never mind.", "close_window", [
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_minister_grant_fief_complete:close_window
  [anyone, "minister_grant_fief_complete", [
  ], "Very well - {s2} shall receive {s1}.", "close_window", [
    (call_script, "script_give_center_to_lord", "$fief_selected", "$lord_selected", 0),
    (str_store_party_name, s1, "$fief_selected"),
    (try_begin),
      (eq, "$lord_selected", 0),
      (str_store_string, s2, "@you"),
    (else_try),
      (str_store_troop_name, s2, "$lord_selected"),
    (try_end),
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_event_triggered:close_window.1
  [anyone, "event_triggered", [
    (eq, "$talk_context", 22),
    (gt, "$g_player_faction_last_marshal_appointment", 0),
    (store_current_hours, ":cur_hours"),
    (val_sub, ":cur_hours", "$g_player_faction_last_marshal_appointment"),
    (neg|ge, ":cur_hours", 48),
  ], "You have just made such an appointment, {sire/my lady}. If you countermand your decree so soon, there will be great confusion. We will need to wait a few days.", "close_window", [
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_event_triggered:minister_change_marshal_choose
  [anyone, "event_triggered", [
    (eq, "$talk_context", 22),
    (faction_get_slot, ":marshall", "fac_player_supporters_faction", slot_faction_marshall),
    (try_begin),
      (eq, ":marshall", 0),
      (str_store_string, s4, "@You are the marshal now."),
    (else_try),
      (gt, ":marshall", 0),
      (str_store_troop_name, s5, ":marshall"),
      (str_store_string, s4, "@{s5} is the marshal now."),
    (else_try),
      (str_store_string, s4, "@We have no marshal now."),
    (try_end),
  ], "{s4} Who should be the new marshal?", "minister_change_marshal_choose", [
  ]],

  # dlga_minister_change_marshal_choose:minister_change_marshal_done
  [anyone|plyr, "minister_change_marshal_choose", [
    (neg|faction_slot_eq, "fac_player_supporters_faction", slot_faction_marshall, 0),
  ], "I shall be marshal.", "minister_change_marshal_done", [
    (call_script, "script_appoint_faction_marshall", fac_player_supporters_faction, 0),
    (store_current_hours, ":cur_hours"),
    (assign, "$g_player_faction_last_marshal_appointment", ":cur_hours"),
  ]],

  # dlga_minister_change_marshal_choose:minister_change_marshal_done.1
  [anyone|plyr, "minister_change_marshal_choose", [
    (neg|faction_slot_eq, "fac_player_supporters_faction", slot_faction_marshall, -1),
  ], "For a short while, we should have no marshal.", "minister_change_marshal_done", [
    (call_script, "script_appoint_faction_marshall", fac_player_supporters_faction, -1),
  ]],

  # dlga_minister_change_marshal_choose:minister_change_marshal_done.2
  [anyone|plyr|repeat_for_troops, "minister_change_marshal_choose", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", 323, 491),
    (troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (neg|faction_slot_eq, "fac_player_supporters_faction", slot_faction_marshall, ":repeat_object"),
    (str_store_troop_name, s4, ":repeat_object"),
  ], "{s4}", "minister_change_marshal_done", [
    (store_repeat_object, ":repeat_object"),
    (call_script, "script_appoint_faction_marshall", fac_player_supporters_faction, ":repeat_object"),
    (store_current_hours, ":cur_hours"),
    (assign, "$g_player_faction_last_marshal_appointment", ":cur_hours"),
  ]],

  # dlga_minister_change_marshal_choose:close_window
  [anyone|plyr, "minister_change_marshal_choose", [
  ], "Never mind.", "close_window", [
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_minister_change_marshal_done:close_window
  [anyone, "minister_change_marshal_done", [
  ], "It shall be done, {sire/my lady}. Word will be sent to all your vassals.", "close_window", [
    (assign, "$talk_context", tc_town_talk),
  ]],

  # dlga_event_triggered:center_captured_lord_advice
  [anyone, "event_triggered", [
    (faction_slot_eq, "fac_player_supporters_faction", slot_faction_leader, "$g_talk_troop"),
    (ge, "$g_center_taken_by_player_faction", 0),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
  ], "{s1} is not being managed by anyone. Whom shall I put in charge?", "center_captured_lord_advice", [
  ]],

  # dlga_center_captured_lord_advice:center_captured_lord_advice_2
  [anyone|plyr|repeat_for_troops, "center_captured_lord_advice", [
    (store_repeat_object, ":repeat_object"),
    (troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, "$g_talk_troop", ":repeat_object"),
    (neg|eq, 0, ":repeat_object"),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (str_store_troop_name, s11, ":repeat_object"),
    (call_script, "script_print_troop_owned_centers_in_numbers_to_s0", ":repeat_object"),
    (try_begin),
      (eq, reg0, 0),
      (str_store_string, s1, "@(no fiefs)"),
    (else_try),
      (str_store_string, s1, "@(fiefs: {s0})"),
    (try_end),
  ], "{s11}. {s1}", "center_captured_lord_advice_2", [
    (store_repeat_object, "$temp"),
  ]],

  # dlga_center_captured_lord_advice:center_captured_lord_advice_2.1
  [anyone|plyr, "center_captured_lord_advice", [
    (call_script, "script_print_troop_owned_centers_in_numbers_to_s0", 0),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
  ], "Please {s65}, I want to have {s1} for myself. (fiefs: {s0})", "center_captured_lord_advice_2", [
    (assign, "$temp", 0),
  ]],

  # dlga_center_captured_lord_advice:center_captured_lord_advice_2.2
  [anyone|plyr, "center_captured_lord_advice", [
    (call_script, "script_print_troop_owned_centers_in_numbers_to_s0", "$g_talk_troop"),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
  ], "{s66}, you should have {s1} for yourself. (fiefs: {s0})", "center_captured_lord_advice_2", [
    (assign, "$temp", "$g_talk_troop"),
  ]],

  # dlga_center_captured_lord_advice_2:close_window
  [anyone, "center_captured_lord_advice_2", [
  ], "Hmmm. All right, {playername}. I value your counsel highly. {reg6?I:{reg7?You:{s11}}} will be the new {reg3?lady:lord} of {s1}.", "close_window", [
    (assign, ":new_owner", "$temp"),
    (call_script, "script_calculate_troop_score_for_center", ":new_owner", "$g_center_taken_by_player_faction"),
    (assign, ":new_owner_score", reg0),
    (assign, ":total_negative_effect"),
    (try_for_range, ":cur_troop", trp_npc1, trp_knight_1_1_wife),
      (store_troop_faction, ":cur_faction", ":cur_troop"),
      (eq, ":cur_faction", fac_player_supporters_faction),
      (neg|eq, ":cur_troop", ":new_owner"),
      (call_script, "script_calculate_troop_score_for_center", ":cur_troop", "$g_center_taken_by_player_faction"),
      (assign, ":cur_troop_score", reg0),
      (gt, ":cur_troop_score", ":new_owner_score"),
      (store_sub, ":difference", ":cur_troop_score", ":new_owner_score"),
      (store_random_in_range, ":random_dif", 0, ":difference"),
      (val_div, ":random_dif", 1000),
      (gt, ":random_dif", 0),
      (val_add, ":total_negative_effect", ":random_dif"),
      (val_mul, ":random_dif", -1),
      (call_script, "script_change_player_relation_with_troop", ":cur_troop", ":random_dif"),
    (try_end),
    (val_mul, ":total_negative_effect", 2),
    (val_div, ":total_negative_effect", 3),
    (val_add, ":total_negative_effect", 5),
    (try_begin),
      (neg|eq, ":new_owner", 0),
      (val_min, ":total_negative_effect", 30),
      (call_script, "script_change_player_relation_with_troop", ":new_owner", ":total_negative_effect"),
    (try_end),
    (call_script, "script_give_center_to_lord", "$g_center_taken_by_player_faction", ":new_owner", 0),
    (try_begin),
      (neg|eq, ":new_owner", 0),
      (call_script, "script_cf_reinforce_party", "$g_center_taken_by_player_faction"),
      (call_script, "script_cf_reinforce_party", "$g_center_taken_by_player_faction"),
    (try_end),
    (assign, reg6, 0),
    (assign, reg7, 0),
    (try_begin),
      (eq, "$temp", "$g_talk_troop"),
      (assign, reg6, 1),
    (else_try),
      (eq, "$temp", 0),
      (assign, reg7, 1),
    (else_try),
      (str_store_troop_name, s11, "$temp"),
    (try_end),
    (str_store_party_name, s1, "$g_center_taken_by_player_faction"),
    (troop_get_type, reg3, "$temp"),
    (val_mod, reg3, 2),
    (assign, "$g_center_taken_by_player_faction", -1),
  ]],

  # dlga_event_triggered:companion_quitting
  [anyone, "event_triggered", [
    (store_conversation_troop, "$map_talk_troop"),
    (eq, "$map_talk_troop", "$npc_is_quitting"),
    (troop_get_slot, ":honorific", "$map_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "{s5} -- there is something I need to tell you.", "companion_quitting", [
    (assign, "$npc_is_quitting", 0),
    (assign, "$player_can_persuade_npc", 1),
    (assign, "$player_can_refuse_npc_quitting", 1),
  ]],

  # dlga_companion_quitting:companion_quitting_2
  [anyone, "companion_quitting", [
    (store_conversation_troop, "$map_talk_troop"),
    (troop_get_slot, ":retirement_speech", "$map_talk_troop", slot_troop_retirement_speech),
    (str_store_string, s5, ":retirement_speech"),
  ], "{s5}", "companion_quitting_2", [
  ]],

  # dlga_companion_quitting_2:companion_quitting_response
  [anyone, "companion_quitting_2", [
    (call_script, "script_npc_morale", "$map_talk_troop"),
  ], "To tell you the truth, {s21}", "companion_quitting_response", [
  ]],

  # dlga_companion_quitting_response:companion_quitting_yes
  [anyone|plyr, "companion_quitting_response", [
  ], "Very well. You be off, then.", "companion_quitting_yes", [
  ]],

  # dlga_companion_quitting_response:companion_quitting_persuasion
  [anyone|plyr, "companion_quitting_response", [
    (eq, "$player_can_persuade_npc", 1),
  ], "Perhaps I can persuade you to change your mind.", "companion_quitting_persuasion", [
    (assign, "$player_can_persuade_npc", 0),
  ]],

  # dlga_companion_quitting_persuasion:close_window
  [anyone, "companion_quitting_persuasion", [
    (store_random_in_range, ":rand_val", -2, 13),
    (store_skill_level, ":skill_level", skl_persuasion, trp_player),
    (neg|gt, ":rand_val", ":skill_level"),
  ], "Hm. When you put it like that, I suppose I can stay a while longer, see if things improve.", "close_window", [
    (troop_get_slot, ":morality_penalties", "$map_talk_troop", slot_troop_morality_penalties),
    (val_div, ":morality_penalties", 2),
    (troop_set_slot, "$map_talk_troop", slot_troop_morality_penalties, ":morality_penalties"),
    (troop_get_slot, ":personalityclash_penalties", "$map_talk_troop", slot_troop_personalityclash_penalties),
    (val_div, ":personalityclash_penalties", 2),
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_penalties, ":personalityclash_penalties"),
  ]],

  # dlga_companion_quitting_persuasion:companion_quitting_response
  [anyone, "companion_quitting_persuasion", [
  ], "I'm sorry, but I don't see your point. I am leaving whether you like it or not.", "companion_quitting_response", [
  ]],

  # dlga_companion_quitting_response:companion_quitting_no
  [anyone|plyr, "companion_quitting_response", [
    (eq, 1, 0),
    (eq, "$player_can_refuse_npc_quitting", 1),
  ], "We hang deserters in this company.", "companion_quitting_no", [
  ]],

  # dlga_companion_quitting_no:companion_quitting_no_confirm
  [anyone, "companion_quitting_no", [
  ], "Oh... Right... Do you mean that?", "companion_quitting_no_confirm", [
  ]],

  # dlga_companion_quitting_no_confirm:companion_quitting_no_confirmed
  [anyone|plyr, "companion_quitting_no_confirm", [
  ], "Absolutely. You either leave this company by my command, or are carried out on your shield.", "companion_quitting_no_confirmed", [
  ]],

  # dlga_companion_quitting_no_confirm:companion_quitting_yes
  [anyone|plyr, "companion_quitting_no_confirm", [
  ], "No, actually I don't mean that. You are free to leave.", "companion_quitting_yes", [
  ]],

  # dlga_companion_quitting_yes:close_window
  [anyone, "companion_quitting_yes", [
  ], "Then this is goodbye. Perhaps I'll see you around, {playername}.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_playerparty_history, 3),
    (call_script, "script_retire_companion", "$map_talk_troop", 100),
  ]],

  # dlga_companion_quitting_no_confirmed:close_window
  [anyone, "companion_quitting_no_confirmed", [
  ], "Hm. I suppose I'm staying, then.", "close_window", [
  ]],

  # dlga_event_triggered:companion_objection_response
  [anyone, "event_triggered", [
    (store_conversation_troop, "$map_talk_troop"),
    (eq, "$map_talk_troop", "$npc_with_grievance"),
    (eq, "$npc_map_talk_context", slot_troop_morality_state),
    (try_begin),
      (eq, "$npc_grievance_slot", slot_troop_morality_state),
      (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_morality_speech),
    (else_try),
      (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_2ary_morality_speech),
    (try_end),
    (str_store_string, s21, "$npc_grievance_string"),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_objection_response", [
    (assign, "$npc_with_grievance", 0),
  ]],

  # dlga_companion_objection_response:close_window
  [anyone|plyr, "companion_objection_response", [
    (eq, "$npc_praise_not_complaint", 1),
  ], "Thanks, I appreciate your support.", "close_window", [
    (troop_set_slot, "$map_talk_troop", "$npc_grievance_slot", 1),
  ]],

  # dlga_companion_objection_response:close_window.1
  [anyone|plyr, "companion_objection_response", [
    (eq, "$npc_praise_not_complaint", 0),
  ], "Hopefully it won't happen again.", "close_window", [
    (troop_set_slot, "$map_talk_troop", "$npc_grievance_slot", 1),
  ]],

  # dlga_companion_objection_response:close_window.2
  [anyone|plyr, "companion_objection_response", [
    (eq, "$npc_praise_not_complaint", 0),
  ], "Your objection is noted. Now fall back in line.", "close_window", [
    (troop_set_slot, "$map_talk_troop", "$npc_grievance_slot", tms_dismissed),
    (troop_get_slot, ":grievance", "$map_talk_troop", slot_troop_morality_penalties),
    (val_add, ":grievance", 10),
    (troop_set_slot, "$map_talk_troop", slot_troop_morality_penalties, ":grievance"),
  ]],

  # dlga_event_triggered:companion_personalityclash2_b
  [anyone, "event_triggered", [
    (store_conversation_troop, "$map_talk_troop"),
    (eq, "$map_talk_troop", "$npc_with_personality_clash_2"),
    (eq, "$npc_map_talk_context", slot_troop_personalityclash2_state),
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalityclash2_speech),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_personalityclash2_b", [
    (assign, "$npc_with_personality_clash_2", 0),
    (troop_get_slot, ":grievance", "$map_talk_troop", slot_troop_personalityclash_penalties),
    (val_add, ":grievance", 5),
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_penalties, ":grievance"),
  ]],

  # dlga_companion_personalityclash2_b:companion_personalityclash2_response
  [anyone, "companion_personalityclash2_b", [
  ], "{s5}", "companion_personalityclash2_response", [
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalityclash2_speech_b),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ]],

  # dlga_companion_personalityclash2_response:close_window
  [anyone|plyr, "companion_personalityclash2_response", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_get_slot, ":personalityclash2_object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":personalityclash2_object"),
    (troop_get_type, reg11, ":personalityclash2_object"),
    (val_mod, reg11, 2),
  ], "Be that word our sign of parting, bird or fiend!", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 1),
  ]],

  # dlga_companion_personalityclash2_response:close_window.1
  [anyone|plyr, "companion_personalityclash2_response", [
    (neg|troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_get_slot, ":personalityclash2_object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":personalityclash2_object"),
    (troop_get_type, reg11, ":personalityclash2_object"),
    (val_mod, reg11, 2),
  ], "{s11} is a valuable member of this company. I don't want you picking any more fights with {reg11?her:him}.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 1),
  ]],

  # dlga_companion_personalityclash2_response:close_window.2
  [anyone|plyr, "companion_personalityclash2_response", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_get_slot, ":personalityclash2_object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":personalityclash2_object"),
    (troop_get_type, reg11, ":personalityclash2_object"),
    (val_mod, reg11, 2),
  ], "Get thee back into the tempest, and the night's plutonian shore! Leave no black plume as a token of that lie thy soul hath spoken!", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 2),
  ]],

  # dlga_companion_personalityclash2_response:close_window.3
  [anyone|plyr, "companion_personalityclash2_response", [
    (neg|troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_get_slot, ":personalityclash2_object", "$map_talk_troop", slot_troop_personalityclash2_object),
    (str_store_troop_name, s11, ":personalityclash2_object"),
    (troop_get_type, reg11, ":personalityclash2_object"),
    (val_mod, reg11, 2),
  ], "Tell {s11} you have my support in this, and {reg11?she:he} should hold {reg11?her:his} tongue.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 2),
  ]],

  # dlga_companion_personalityclash2_response:close_window.4
  [anyone|plyr, "companion_personalityclash2_response", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Leave my loneliness unbroken!", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 3),
  ]],

  # dlga_companion_personalityclash2_response:close_window.5
  [anyone|plyr, "companion_personalityclash2_response", [
    (neg|troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "I don't have time for your petty dispute. Do not bother me with this again.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash2_state, 3),
  ]],

  # dlga_event_triggered:companion_personalityclash_b
  [anyone, "event_triggered", [
    (store_conversation_troop, "$map_talk_troop"),
    (eq, "$map_talk_troop", "$npc_with_personality_clash"),
    (eq, "$npc_map_talk_context", slot_troop_personalityclash_state),
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalityclash_speech),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalityclash_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_personalityclash_b", [
    (assign, "$npc_with_personality_clash", 0),
    (troop_get_slot, ":grievance", "$map_talk_troop", slot_troop_personalityclash_penalties),
    (val_add, ":grievance", 5),
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_penalties, ":grievance"),
  ]],

  # dlga_companion_personalityclash_b:companion_personalityclash_response
  [anyone, "companion_personalityclash_b", [
  ], "{s5}", "companion_personalityclash_response", [
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalityclash_speech_b),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalityclash_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ]],

  # dlga_companion_personalityclash_response:close_window
  [anyone|plyr, "companion_personalityclash_response", [
    (troop_get_slot, ":personalityclash_object", "$map_talk_troop", slot_troop_personalityclash_object),
    (str_store_troop_name, s11, ":personalityclash_object"),
    (troop_get_type, reg11, ":personalityclash_object"),
    (val_mod, reg11, 2),
  ], "{s11} is a capable member of this company. I don't want you picking any more fights with {reg11?her:him}.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_state, 1),
  ]],

  # dlga_companion_personalityclash_response:close_window.1
  [anyone|plyr, "companion_personalityclash_response", [
    (troop_get_slot, ":personalityclash_object", "$map_talk_troop", slot_troop_personalityclash_object),
    (str_store_troop_name, s11, ":personalityclash_object"),
    (troop_get_type, reg11, ":personalityclash_object"),
    (val_mod, reg11, 2),
  ], "Tell {s11} you have my support in this, and {reg11?she:he} should hold {reg11?her:his} tongue.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_state, 2),
  ]],

  # dlga_companion_personalityclash_response:close_window.2
  [anyone|plyr, "companion_personalityclash_response", [
  ], "I don't have time for your petty dispute. Do not bother me with this again.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalityclash_state, 3),
  ]],

  # dlga_event_triggered:companion_personalitymatch_b
  [anyone, "event_triggered", [
    (eq, "$npc_map_talk_context", slot_troop_personalitymatch_state),
    (store_conversation_troop, "$map_talk_troop"),
    (eq, "$map_talk_troop", "$npc_with_personality_match"),
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalitymatch_speech),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalitymatch_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_personalitymatch_b", [
    (assign, "$npc_with_personality_match", 0),
  ]],

  # dlga_companion_personalitymatch_b:companion_personalitymatch_response
  [anyone, "companion_personalitymatch_b", [
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_personalitymatch_speech_b),
    (troop_get_slot, ":object", "$map_talk_troop", slot_troop_personalitymatch_object),
    (str_store_troop_name, s11, ":object"),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_personalitymatch_response", [
  ]],

  # dlga_companion_personalitymatch_response:close_window
  [anyone|plyr, "companion_personalitymatch_response", [
  ], "Very good.", "close_window", [
    (troop_set_slot, "$map_talk_troop", slot_troop_personalitymatch_state, 1),
  ]],

  # dlga_event_triggered:companion_home_description
  [anyone, "event_triggered", [
    (eq, "$npc_map_talk_context", slot_troop_home),
    (store_conversation_troop, "$map_talk_troop"),
    (troop_get_slot, ":speech", "$map_talk_troop", slot_troop_home_intro),
    (str_store_string, s5, ":speech"),
  ], "{s5}", "companion_home_description", [
    (troop_set_slot, "$map_talk_troop", slot_troop_home_speech_delivered, 1),
  ]],

  # dlga_companion_home_description:companion_home_description_2
  [anyone|plyr, "companion_home_description", [
  ], "Tell me more.", "companion_home_description_2", [
  ]],

  # dlga_companion_home_description:close_window
  [anyone|plyr, "companion_home_description", [
  ], "We don't have time to chat just now.", "close_window", [
  ]],

  # dlga_companion_home_description:close_window.1
  [anyone|plyr, "companion_home_description", [
  ], "I prefer my companions not to bother me with such trivialities.", "close_window", [
    (assign, "$disable_local_histories", 1),
  ]],

  # dlga_companion_home_description_2:companion_home_description_3
  [anyone, "companion_home_description_2", [
    (troop_get_slot, ":home_description", "$map_talk_troop", slot_troop_home_description),
    (str_store_string, s5, ":home_description"),
  ], "{s5}", "companion_home_description_3", [
  ]],

  # dlga_companion_home_description_3:close_window
  [anyone, "companion_home_description_3", [
    (troop_get_slot, ":home_description_2", "$map_talk_troop", slot_troop_home_description_2),
    (str_store_string, s5, ":home_description_2"),
  ], "{s5}", "close_window", [
  ]],

  # dlga_event_triggered:rebel_thanks_answer
  [anyone, "event_triggered", [
    (eq, "$talk_context", tc_rebel_thanks),
    (troop_get_slot, ":old_faction", "$g_talk_troop", slot_troop_original_faction),
    (str_store_faction_name, s3, ":old_faction"),
    (str_store_string, s6, "@{playername}, when we started our long walk, few people had the courage to support me. And fewer still would be willing to put their lives at risk for my cause. But you didn't hesitate for a moment in throwing yourself at my enemies. We have gone through a lot together, and there were times I came close to losing all hope. But with God's help, we prevailed. It is now time for me to leave your company and take what's rightfully mine. From now on, I will carry out the great responsibility of ruling {s3}. There still lie many challanges ahead and I count on your help in overcoming those. And of course, you will always remain as my foremost vassal."),
  ], "{s6}", "rebel_thanks_answer", [
    (call_script, "script_end_quest", qst_rebel_against_kingdom),
  ]],

  # dlga_rebel_thanks_answer:rebel_thanks_answer_2
  [anyone|plyr, "rebel_thanks_answer", [
  ], "It was an honour to fight for your cause, {reg65?madame:my lord}.", "rebel_thanks_answer_2", [
  ]],

  # dlga_rebel_thanks_answer:rebel_thanks_answer_2.1
  [anyone|plyr, "rebel_thanks_answer", [
  ], "You will always have my loyal support, {reg65?my lady:sir}.", "rebel_thanks_answer_2", [
  ]],

  # dlga_rebel_thanks_answer_2:close_window
  [anyone, "rebel_thanks_answer_2", [
  ], "I will miss living this life of adventure with you, but my duties await me. So... farewell for now, {playername}. I hope I'll see you again soon.", "close_window", [
  ]],

  # dlga_event_triggered:close_window.2
  [anyone, "event_triggered", [
  ], "Sorry -- just talking to myself [ERROR]", "close_window", [
  ]],

  # dlga_start:player_siege_castle_commander_1
  [anyone, "start", [
    (eq, "$talk_context", tc_castle_commander),
  ], "What do you want?", "player_siege_castle_commander_1", [
  ]],

  # dlga_player_siege_castle_commander_1:player_siege_ask_surrender
  [anyone|plyr, "player_siege_castle_commander_1", [
  ], "Surrender! Your situation is hopeless!", "player_siege_ask_surrender", [
  ]],

  # dlga_player_siege_castle_commander_1:close_window
  [anyone|plyr, "player_siege_castle_commander_1", [
  ], "Nothing. I'll leave you now.", "close_window", [
  ]],

  # dlga_player_siege_ask_surrender:player_siege_ask_surrender_treatment
  [anyone, "player_siege_ask_surrender", [
    (neg|ge, "$g_enemy_strength", 100),
    (store_mul, ":prod_val", "$g_enemy_strength", 5),
    (ge, "$g_ally_strength", ":prod_val"),
  ], "Perhaps... Do you give your word of honour that we'll be treated well?", "player_siege_ask_surrender_treatment", [
  ]],

  # dlga_player_siege_ask_surrender:player_siege_ask_leave_unmolested
  [anyone, "player_siege_ask_surrender", [
    (neg|ge, "$g_enemy_strength", 200),
    (store_mul, ":prod_val", "$g_enemy_strength", 3),
    (ge, "$g_ally_strength", ":prod_val"),
  ], "We are ready to leave this castle to you and march away if you give me your word of honour that you'll let us leave unmolested.", "player_siege_ask_leave_unmolested", [
  ]],

  # dlga_player_siege_ask_surrender:close_window
  [anyone, "player_siege_ask_surrender", [
  ], "Surrender? Hah! We can hold these walls until we all die of old age.", "close_window", [
  ]],

  # dlga_player_siege_ask_surrender_treatment:player_siege_ask_surrender_treatment_reject
  [anyone|plyr, "player_siege_ask_surrender_treatment", [
  ], "I give you nothing. Surrender now or prepare to die!", "player_siege_ask_surrender_treatment_reject", [
  ]],

  # dlga_player_siege_ask_surrender_treatment_reject:close_window
  [anyone, "player_siege_ask_surrender_treatment_reject", [
  ], "Bastard. We will fight you to the last man!", "close_window", [
  ]],

  # dlga_player_siege_ask_surrender_treatment:player_siege_ask_surrender_treatment_accept
  [anyone|plyr, "player_siege_ask_surrender_treatment", [
  ], "You will be ransomed and your soldiers will live. I give you my word.", "player_siege_ask_surrender_treatment_accept", [
  ]],

  # dlga_player_siege_ask_surrender_treatment_accept:close_window
  [anyone, "player_siege_ask_surrender_treatment_accept", [
  ], "Very well then. Under those terms, I offer you my surrender.", "close_window", [
    (assign, "$g_enemy_surrenders", 1),
  ]],

  # dlga_player_siege_ask_leave_unmolested:player_siege_ask_leave_unmolested_accept
  [anyone|plyr, "player_siege_ask_leave_unmolested", [
  ], "You have my word. You will not come under attack if you leave the castle.", "player_siege_ask_leave_unmolested_accept", [
  ]],

  # dlga_player_siege_ask_leave_unmolested_accept:close_window
  [anyone, "player_siege_ask_leave_unmolested_accept", [
  ], "Very well. Then we leave this castle to you. You have won this day. But we'll meet again.", "close_window", [
    (assign, "$g_castle_left_to_player", 1),
  ]],

  # dlga_player_siege_ask_leave_unmolested:player_siege_ask_leave_unmolested_reject
  [anyone|plyr, "player_siege_ask_leave_unmolested", [
  ], "Unacceptable. I want prisoners.", "player_siege_ask_leave_unmolested_reject", [
  ]],

  # dlga_player_siege_ask_leave_unmolested_reject:close_window
  [anyone, "player_siege_ask_leave_unmolested_reject", [
  ], "Then we will defend this castle to the death, and this parley is done. Farewell.", "close_window", [
  ]],

  # dlga_start:freed_lord_answer
  [anyone, "start", [
    (eq, "$talk_context", tc_hero_freed),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
  ], "I am in your debt for freeing me, friend.", "freed_lord_answer", [
    (call_script, "script_remove_troop_from_prison", "$g_talk_troop"),
  ]],

  # dlga_freed_lord_answer:freed_lord_answer_1
  [anyone|plyr, "freed_lord_answer", [
    (neg|ge, "$g_talk_troop_faction_relation", 0),
  ], "You're not going anywhere, 'friend'. You're my prisoner now.", "freed_lord_answer_1", [
    (troop_set_slot, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (party_force_add_prisoners, p_main_party, "$g_talk_troop", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -30),
    (call_script, "script_change_player_relation_with_faction_ex", "$g_talk_troop_faction", -2),
    (call_script, "script_event_hero_taken_prisoner_by_player", "$g_talk_troop"),
  ]],

  # dlga_freed_lord_answer_1:close_window
  [anyone, "freed_lord_answer_1", [
  ], "I'll have your head on a pike for this, you bastard! Someday!", "close_window", [
  ]],

  # dlga_freed_lord_answer:freed_lord_answer_2
  [anyone|plyr, "freed_lord_answer", [
  ], "You are free to go wherever you want, sir.", "freed_lord_answer_2", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 7),
    (call_script, "script_change_player_honor", 2),
    (call_script, "script_change_player_relation_with_faction_ex", "$g_talk_troop_faction", 2),
  ]],

  # dlga_freed_lord_answer_2:close_window
  [anyone, "freed_lord_answer_2", [
  ], "Thank you, good {sire/lady}. I never forget someone who's done me a good turn.", "close_window", [
  ]],

  # dlga_start:defeat_lord_answer
  [anyone, "start", [
    (eq, "$talk_context", tc_hero_defeated),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
  ], "{s43}", "defeat_lord_answer", [
    (troop_set_slot, "$g_talk_troop", slot_troop_leaded_party, -1),
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_surrender_offer_default"),
  ]],

  # dlga_defeat_lord_answer:defeat_lord_answer_1
  [anyone|plyr, "defeat_lord_answer", [
  ], "You are my prisoner now.", "defeat_lord_answer_1", [
    (troop_set_slot, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (party_force_add_prisoners, p_main_party, "$g_talk_troop", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -10),
    (call_script, "script_change_player_relation_with_faction_ex", "$g_talk_troop_faction", -3),
    (call_script, "script_event_hero_taken_prisoner_by_player", "$g_talk_troop"),
    (call_script, "script_add_log_entry", logent_lord_captured_by_player, 0, -1, "$g_talk_troop", "$g_talk_troop_faction"),
  ]],

  # dlga_defeat_lord_answer_1:close_window
  [anyone, "defeat_lord_answer_1", [
  ], "I am at your mercy.", "close_window", [
  ]],

  # dlga_defeat_lord_answer:defeat_lord_answer_2
  [anyone|plyr, "defeat_lord_answer", [
  ], "You have fought well. You are free to go.", "defeat_lord_answer_2", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 5),
    (call_script, "script_change_player_honor", 3),
    (call_script, "script_add_log_entry", 13, 0, -1, "$g_talk_troop", "$g_talk_troop_faction"),
  ]],

  # dlga_defeat_lord_answer_2:close_window
  [anyone, "defeat_lord_answer_2", [
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_prisoner_released_default"),
  ]],

  # dlga_start:party_encounter_lord_hostile_attacker
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|ge, "$g_encountered_party_relation", 0),
    (encountered_party_is_attacker),
    (eq, "$g_talk_troop_met", 1),
  ], "{playername}!", "party_encounter_lord_hostile_attacker", [
  ]],

  # dlga_start:party_encounter_lord_hostile_attacker.1
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|ge, "$g_encountered_party_relation", 0),
    (encountered_party_is_attacker),
  ], "Halt!", "party_encounter_lord_hostile_attacker", [
  ]],

  # dlga_party_encounter_lord_hostile_attacker:party_encounter_lord_hostile_attacker
  [anyone, "party_encounter_lord_hostile_attacker", [
    (gt, "$g_comment_found", 0),
  ], "{s42}", "party_encounter_lord_hostile_attacker", [
    (try_begin),
      (neg|eq, "$log_comment_relation_change", 0),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", "$log_comment_relation_change"),
    (try_end),
    (assign, "$g_comment_found", 0),
  ]],

  # dlga_party_encounter_lord_hostile_attacker:party_encounter_lord_hostile_attacker_2
  [anyone, "party_encounter_lord_hostile_attacker", [
  ], "{s43}", "party_encounter_lord_hostile_attacker_2", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_surrender_demand_default"),
  ]],

  # dlga_party_encounter_lord_hostile_attacker_2:party_encounter_offer_dont_fight
  [anyone|plyr, "party_encounter_lord_hostile_attacker_2", [
  ], "Is there no way to avoid this battle? I don't want to fight with you.", "party_encounter_offer_dont_fight", [
  ]],

  # dlga_party_encounter_lord_hostile_attacker_2:close_window
  [anyone|plyr, "party_encounter_lord_hostile_attacker_2", [
  ], "Don't attack! We surrender.", "close_window", [
    (assign, "$g_player_surrenders", 1),
  ]],

  # dlga_party_encounter_lord_hostile_attacker_2:close_window.1
  [anyone|plyr, "party_encounter_lord_hostile_attacker_2", [
  ], "We will fight you to the end!", "close_window", [
  ]],

  # dlga_party_encounter_offer_dont_fight:close_window
  [anyone, "party_encounter_offer_dont_fight", [
    (gt, "$g_talk_troop_relation", 30),
  ], "I owe you a favor, don't I. Well... all right then. I will let you go just this once.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -7),
    (store_current_hours, ":protected_until"),
    (val_add, ":protected_until", 72),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, ":protected_until"),
    (party_ignore_player, "$g_encountered_party", 72),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_party_encounter_offer_dont_fight:close_window.1
  [anyone, "party_encounter_offer_dont_fight", [
  ], "Ha-ha. But I want to fight with you.", "close_window", [
  ]],

  # dlga_start:pretender_start
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_state, sfs_inactive),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "[Our first task is to seize a fortress. Then other lords will join us.]", "pretender_start", [
  ]],

  # dlga_start:supported_pretender_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (eq, "$g_talk_troop", "$supported_pretender"),
  ], "I await your counsel, {playername}.", "supported_pretender_talk", [
  ]],

  # dlga_start:pretender_intro_1.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (assign, "$pretender_told_story", 0),
    (eq, "$g_talk_troop_met", 0),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "Do I know you?.", "pretender_intro_1", [
  ]],

  # dlga_pretender_intro_1:pretender_intro_2
  [anyone|plyr, "pretender_intro_1", [
  ], "My name is {playername}. At your sevice.", "pretender_intro_2", [
  ]],

  # dlga_pretender_intro_1:pretender_intro_2.1
  [anyone|plyr, "pretender_intro_1", [
  ], "I am {playername}. Perhaps you have heard of my exploits.", "pretender_intro_2", [
  ]],

  # dlga_pretender_intro_2:pretender_intro_3
  [anyone, "pretender_intro_2", [
    (troop_get_slot, ":rebellion_string", "$g_talk_troop", slot_troop_original_faction),
    (val_sub, ":rebellion_string", 15),
    (val_add, ":rebellion_string", "str_swadian_rebellion_pretender_intro"),
    (str_store_string, s48, ":rebellion_string"),
  ], "{s48}", "pretender_intro_3", [
  ]],

  # dlga_pretender_intro_3:pretender_rebellion_cause_1
  [anyone|plyr, "pretender_intro_3", [
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (str_store_faction_name, s12, ":original_faction"),
    (faction_get_slot, ":original_ruler", ":original_faction", slot_faction_leader),
    (str_store_troop_name, s11, ":original_ruler"),
  ], "I thought {s12} was ruled by {s11}?", "pretender_rebellion_cause_1", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
  ]],

  # dlga_start:pretender_start.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "Greetings, {playername}", "pretender_start", [
    (assign, "$pretender_told_story", 0),
  ]],

  # dlga_pretender_start:pretender_rebellion_cause_prelim
  [anyone|plyr, "pretender_start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
    (eq, "$pretender_told_story", 0),
  ], "What was your story again, {reg65?my lady:sir}?", "pretender_rebellion_cause_prelim", [
  ]],

  # dlga_pretender_rebellion_cause_prelim:pretender_rebellion_cause_1
  [anyone, "pretender_rebellion_cause_prelim", [
  ], "I shall tell you.", "pretender_rebellion_cause_1", [
  ]],

  # dlga_pretender_rebellion_cause_1:pretender_rebellion_cause_2
  [anyone, "pretender_rebellion_cause_1", [
  ], "{s48}", "pretender_rebellion_cause_2", [
    (assign, "$pretender_told_story", 1),
    (troop_get_slot, ":rebellion_string", "$g_talk_troop", slot_troop_original_faction),
    (val_sub, ":rebellion_string", 15),
    (val_add, ":rebellion_string", "str_swadian_rebellion_pretender_story_1"),
    (str_store_string, s48, ":rebellion_string"),
  ]],

  # dlga_pretender_rebellion_cause_2:pretender_rebellion_cause_3
  [anyone, "pretender_rebellion_cause_2", [
  ], "{s48}", "pretender_rebellion_cause_3", [
    (troop_get_slot, ":rebellion_string", "$g_talk_troop", slot_troop_original_faction),
    (val_sub, ":rebellion_string", 15),
    (val_add, ":rebellion_string", "str_swadian_rebellion_pretender_story_2"),
    (str_store_string, s48, ":rebellion_string"),
  ]],

  # dlga_pretender_rebellion_cause_3:pretender_start
  [anyone, "pretender_rebellion_cause_3", [
  ], "{s48}", "pretender_start", [
    (troop_get_slot, ":rebellion_string", "$g_talk_troop", slot_troop_original_faction),
    (val_sub, ":rebellion_string", 15),
    (val_add, ":rebellion_string", "str_swadian_rebellion_pretender_story_3"),
    (str_store_string, s48, ":rebellion_string"),
  ]],

  # dlga_pretender_start:pretender_discuss_rebellion_1
  [anyone|plyr, "pretender_start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
  ], "I want to take up your cause and help you reclaim your throne!", "pretender_discuss_rebellion_1", [
  ]],

  # dlga_pretender_start:pretender_end
  [anyone|plyr, "pretender_start", [
  ], "I must leave now.", "pretender_end", [
  ]],

  # dlga_pretender_discuss_rebellion_1:pretender_discuss_rebellion_2
  [anyone, "pretender_discuss_rebellion_1", [
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (faction_get_slot, ":leader", ":original_faction", slot_faction_leader),
    (str_store_troop_name, s11, ":leader"),
  ], "Are you sure you will be up to the task, {playername}? Reclaiming my throne will be no simple matter. The lords of our realm have all sworn oaths of homage to {s11}. Such oaths to a usurper are of course invalid, and we can expect some of the lords to side with us, but it will be a very tough and challenging struggle ahead.", "pretender_discuss_rebellion_2", [
  ]],

  # dlga_pretender_discuss_rebellion_2:pretender_discuss_rebellion_3
  [anyone|plyr, "pretender_discuss_rebellion_2", [
  ], "I am ready for this struggle.", "pretender_discuss_rebellion_3", [
  ]],

  # dlga_pretender_discuss_rebellion_2:pretender_end
  [anyone|plyr, "pretender_discuss_rebellion_2", [
  ], "You are right. Perhaps, I should think about this some more.", "pretender_end", [
  ]],

  # dlga_pretender_discuss_rebellion_3:close_window
  [anyone, "pretender_discuss_rebellion_3", [
    (neg|troop_slot_ge, trp_player, slot_troop_renown, 200),
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (faction_get_slot, ":original_ruler", ":original_faction", slot_faction_leader),
    (str_store_troop_name, s11, ":original_ruler"),
  ], "I have no doubt that your support for my cause is heartfelt, {playername}, and I am grateful to you for it. But I don't think we have much of a chance of success. If you can gain renown in the battlefield and make a name for yourself as a great commander, then our friends would not hesitate to join our cause, and our enemies would be wary to take up arms against us. When that time comes, I will come with you gladly. But until that time, it will be wiser not to openly challange the usurper, {s11}.", "close_window", [
  ]],

  # dlga_pretender_discuss_rebellion_3:close_window.1
  [anyone, "pretender_discuss_rebellion_3", [
    (gt, "$supported_pretender", 0),
    (str_store_troop_name, s17, "$supported_pretender"),
  ], "Haven't you already taken up the cause of {s17}? You must have a very strong sense of justice, indeed. But no, thanks. I will not be part of your game.", "close_window", [
  ]],

  # dlga_pretender_discuss_rebellion_3:close_window.2
  [anyone, "pretender_discuss_rebellion_3", [
    (gt, "$players_kingdom", 0),
    (neg|eq, "$players_kingdom", fac_player_supporters_faction),
    (neg|eq, "$players_kingdom", fac_player_faction),
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (neg|eq, "$players_kingdom", ":original_faction"),
    (gt, "$player_has_homage", 0),
    (str_store_faction_name, s16, "$players_kingdom"),
    (faction_get_slot, ":leader", "$players_kingdom", slot_faction_leader),
    (str_store_troop_name, s15, ":leader"),
    (str_store_faction_name, s17, ":original_faction"),
  ], "{playername}, you are already oath-bound to serve {s15}. As such, I cannot allow you to take up my cause, and let my enemies claim that I am but a mere puppet of {s16}. No, if I am to have the throne of {s17}, I must do it due to the righteousness of my cause and the support of my subjects alone. If you want to help me, you must first free yourself of your oath to {s15}.", "close_window", [
  ]],

  # dlga_pretender_discuss_rebellion_3:pretender_rebellion_ready
  [anyone, "pretender_discuss_rebellion_3", [
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (str_store_faction_name, s12, ":original_faction"),
    (faction_get_slot, ":original_ruler", ":original_faction", slot_faction_leader),
    (str_store_troop_name, s11, ":original_ruler"),
  ], "You are a capable warrior, {playername}, and I am sure with your renown as a commander, and my righteous cause, the nobles and the good people of {s12} will flock to our support. The time is ripe for us to act! I will come with you, and together, we will topple the usurper {s11} and take the throne from his bloodied hands. But first, you must give me your oath of homage and accept me as your liege {reg65?lady:lord}.", "pretender_rebellion_ready", [
  ]],

  # dlga_pretender_discuss_rebellion:pretender_town_quest
  [anyone, "pretender_discuss_rebellion", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (assign, "$town_to_rebel", 0),
    (assign, "$town_to_approach", 0),
    (troop_get_slot, ":rebellion_target_faction", "$g_talk_troop", slot_troop_original_faction),
    (try_for_range, ":town", towns_begin, towns_end),
      (store_faction_of_party, ":town_faction", ":town"),
      (eq, ":town_faction", ":rebellion_target_faction"),
      (party_get_slot, ":siege_state", ":town", slot_village_state),
      (neg|eq, ":siege_state", svs_under_siege),
      (try_begin),
        (party_slot_ge, ":town", slot_town_rebellion_readiness, 30),
        (assign, "$town_to_rebel", ":town"),
      (else_try),
        (assign, "$town_to_approach", ":town"),
        (assign, ":support_base_is_available", 1),
        (try_begin),
        (try_end),
      (try_end),
    (try_end),
    (eq, "$town_to_rebel", 0),
    (gt, "$town_to_approach", 0),
    (gt, ":support_base_is_available", 0),
  ], "[Before we rebel, I want you to raise support for my cause. I have always had strong backing from the town of {s4}, but you may have good ties in other places. Are you up for that?]", "pretender_town_quest", [
    (troop_get_slot, ":support_base", "$g_talk_troop", slot_troop_support_base),
    (str_store_party_name, s4, ":support_base"),
  ]],

  # dlga_pretender_discuss_rebellion:pretender_town_quest.1
  [anyone, "pretender_discuss_rebellion", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (eq, "$town_to_rebel", 0),
    (gt, "$town_to_approach", 0),
  ], "[Before we rebel, I want you to raise support for my cause. If you have good ties with any towns, you should try there. Are you up for that?]", "pretender_town_quest", [
  ]],

  # dlga_pretender_discuss_rebellion:pretender_start
  [anyone, "pretender_discuss_rebellion", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (eq, "$town_to_approach", 0),
  ], "[Circumstances aren't really right for a rebellion right now. Let us lay low for a while]", "pretender_start", [
  ]],

  # dlga_pretender_discuss_rebellion:pretender_start.1
  [anyone, "pretender_discuss_rebellion", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (gt, "$town_to_rebel", 0),
    (gt, "$players_kingdom", 0),
  ], "[You have laid the groundwork for a rebellion, but you are affiliated with another liege]", "pretender_start", [
  ]],

  # dlga_pretender_discuss_rebellion:pretender_rebellion_ready
  [anyone, "pretender_discuss_rebellion", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
    (gt, "$town_to_rebel", 0),
  ], "You have done good work. {s4} and possibly other towns are ready to rebel. Whenever you are ready, let us ride forth to war.", "pretender_rebellion_ready", [
    (str_store_party_name, s4, "$town_to_rebel"),
  ]],

  # dlga_pretender_rebellion_ready:lord_give_oath_2
  [anyone|plyr, "pretender_rebellion_ready", [
    (troop_get_type, reg3, "$g_talk_troop"),
    (val_mod, reg3, 2),
  ], "I am ready to pledge myself to your cause, {reg3?my lady:sir}.", "lord_give_oath_2", [
  ]],

  # dlga_pretender_rebellion_ready:pretender_end
  [anyone|plyr, "pretender_rebellion_ready", [
  ], "Let us bide our time a little longer.", "pretender_end", [
  ]],

  # dlga_lord_give_conclude_2:close_window
  [anyone, "lord_give_conclude_2", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
  ], "Forward, then! Our first task is to take hold of a fortress and persuade other lords to join us. You lead the way!", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 25),
    (faction_set_slot, "$g_talk_troop_faction", slot_faction_state, sfs_active),
    (party_force_add_members, p_main_party, "$supported_pretender", 1),
    (troop_set_slot, "$supported_pretender", slot_troop_cur_center, 0),
    (troop_set_auto_equip, "$supported_pretender", 0),
    (str_store_troop_name_link, s6, "$supported_pretender"),
    (display_message, "@{s6} has joined your party."),
    (assign, "$player_made_legitimacy_claim", 0),
    (assign, "$player_made_benefit_claim", 0),
    (assign, "$player_made_strength_claim", 0),
    (assign, "$player_made_benefit_claim", 0),
    (store_relation, ":reln", "$supported_pretender_old_faction", "fac_player_supporters_faction"),
    (val_min, ":reln", -50),
    (call_script, "script_set_player_relation_with_faction", "$supported_pretender_old_faction", ":reln"),
    (str_store_faction_name, s1, "$supported_pretender_old_faction"),
    (faction_set_name, "fac_player_supporters_faction", "@{s1} Rebels"),
    (faction_set_color, "fac_player_supporters_faction", 0xFF0000),
    (call_script, "script_update_all_notes"),
  ]],

  # dlga_pretender_town_quest:pretender_discuss_rebellion
  [anyone|plyr, "pretender_town_quest", [
  ], "[Abracadabra - the town is ready]", "pretender_discuss_rebellion", [
    (troop_get_slot, ":support_base", "$g_talk_troop", slot_troop_support_base),
    (party_set_slot, ":support_base", slot_town_rebellion_readiness, 40),
  ]],

  # dlga_pretender_town_quest:pretender_end
  [anyone|plyr, "pretender_town_quest", [
  ], "[Not interested, thanks]", "pretender_end", [
  ]],

  # dlga_pretender_end:close_window
  [anyone, "pretender_end", [
  ], "Farewell for now, then.", "close_window", [
  ]],

  # dlga_start:lord_event_choose_friend
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, "$g_talk_troop_met", 0),
    (gt, "$g_time_since_last_talk", 24),
    (gt, "$g_talk_troop_relation", -10),
    (store_random_in_range, ":rand_val", 0, 100),
    (neg|ge, ":rand_val", 30),
    (eq, "$talk_context", tc_town_talk),
    (call_script, "script_cf_troop_get_random_enemy_troop_with_occupation", "$g_talk_troop", 2),
    (assign, ":reg0_val", reg0),
    (troop_get_slot, ":player_relation", ":reg0_val", slot_troop_player_relation),
    (ge, ":player_relation", 20),
    (str_store_troop_name, s6, ":reg0_val"),
    (assign, "$temp", ":reg0_val"),
  ], "I heard that you have befriended that {s43} called {s6}. Believe me, you can't trust that man. You should end your dealings with him.", "lord_event_choose_friend", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_insult_default"),
  ]],

  # dlga_lord_event_choose_friend:lord_event_choose_friend_renounce
  [anyone|plyr, "lord_event_choose_friend", [
  ], "I assure you, {s65}, I am no friend of {s6}.", "lord_event_choose_friend_renounce", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 5),
    (call_script, "script_change_player_relation_with_troop", "$temp", -10),
  ]],

  # dlga_lord_event_choose_friend_renounce:lord_pretalk
  [anyone, "lord_event_choose_friend_renounce", [
  ], "Glad news, {playername}. I would fear for your safety otherwise. If you do encounter {s6}, be on your guard and don't believe a word.", "lord_pretalk", [
  ]],

  # dlga_lord_event_choose_friend:lord_event_choose_friend_defend
  [anyone|plyr, "lord_event_choose_friend", [
  ], "{s6} is an honourable man, you've no right to speak of him thus.", "lord_event_choose_friend_defend", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -10),
    (call_script, "script_change_player_relation_with_troop", "$temp", 5),
  ]],

  # dlga_lord_event_choose_friend_defend:lord_pretalk
  [anyone, "lord_event_choose_friend_defend", [
  ], "As you like, {playername}. A fool you might be, but a loyal fool at the least. {s6}'s loyalty may not be so steadfast, however...", "lord_pretalk", [
  ]],

  # dlga_lord_event_choose_friend:lord_event_choose_friend_neutral
  [anyone|plyr, "lord_event_choose_friend", [
  ], "I don't want to be involved in your quarrel with {s6}.", "lord_event_choose_friend_neutral", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -2),
    (call_script, "script_change_player_relation_with_troop", "$temp", -3),
  ]],

  # dlga_lord_event_choose_friend_neutral:lord_pretalk
  [anyone, "lord_event_choose_friend_neutral", [
  ], "Hmph. As you wish, {playername}. Just remember that a {man/woman} needs friends in this world, and you'll never make any if you never stand with anyone.", "lord_pretalk", [
  ]],

  # dlga_start:lord_invite_1
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (check_quest_active, "qst_join_faction"),
    (eq, "$g_invite_faction_lord", "$g_talk_troop"),
    (try_begin),
      (gt, "$g_invite_offered_center", 0),
      (store_faction_of_party, ":offered_center_faction", "$g_invite_offered_center"),
      (neg|eq, ":offered_center_faction", "$g_talk_troop_faction"),
      (call_script, "script_get_poorest_village_of_faction", "$g_talk_troop_faction"),
      (assign, "$g_invite_offered_center", reg0),
    (try_end),
  ], "{playername}, I've been expecting you. Word has reached my ears of your exploits. Why, I keep hearing such tales of prowess and bravery that my mind was quickly made up. I knew that I had found someone worthy of becoming my vassal.", "lord_invite_1", [
  ]],

  # dlga_lord_invite_1:lord_invite_2
  [anyone|plyr, "lord_invite_1", [
  ], "Thank you, {s65}, you honour me with your offer.", "lord_invite_2", [
  ]],

  # dlga_lord_invite_1:lord_invite_2.1
  [anyone|plyr, "lord_invite_1", [
  ], "It is good to have my true value recognised.", "lord_invite_2", [
  ]],

  # dlga_lord_invite_2:lord_invite_3
  [anyone, "lord_invite_2", [
  ], "Aye. Let us dispense with the formalities, {playername}; are you ready to swear homage to me?", "lord_invite_3", [
  ]],

  # dlga_lord_invite_3:lord_give_oath_2
  [anyone|plyr, "lord_invite_3", [
  ], "Yes, {s65}.", "lord_give_oath_2", [
  ]],

  # dlga_lord_invite_3:lord_enter_service_reject
  [anyone|plyr, "lord_invite_3", [
  ], "No, {s65}. I cannot serve you right now.", "lord_enter_service_reject", [
  ]],

  # dlga_start:lord_start
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, "$g_talk_troop_met", 0),
    (gt, "$g_time_since_last_talk", 24),
    (gt, "$g_talk_troop_relation", 50),
    (gt, "$g_talk_troop_faction_relation", 10),
    (neg|gt, "$talk_context", 4),
  ], "If it isn't my brave champion, {playername}...", "lord_start", [
  ]],

  # dlga_start:lord_start.1
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, "$g_talk_troop_met", 0),
    (gt, "$g_time_since_last_talk", 24),
    (gt, "$g_talk_troop_relation", 10),
    (neg|gt, "$talk_context", 4),
  ], "Good to see you again {playername}...", "lord_start", [
  ]],

  # dlga_start:lord_start.2
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|eq, "$g_talk_troop_met", 0),
    (gt, "$g_time_since_last_talk", 24),
    (neg|gt, "$talk_context", 4),
  ], "We meet again, {playername}...", "lord_start", [
  ]],

  # dlga_start:lord_meet_neutral
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (eq, "$g_talk_troop_met", 0),
    (ge, "$g_talk_troop_faction_relation", 0),
    (neg|gt, "$talk_context", 4),
  ], "Do I know you?", "lord_meet_neutral", [
  ]],

  # dlga_lord_meet_neutral:lord_intro
  [anyone|plyr, "lord_meet_neutral", [
  ], "I am {playername}.", "lord_intro", [
  ]],

  # dlga_lord_meet_neutral:lord_intro.1
  [anyone|plyr, "lord_meet_neutral", [
  ], "My name is {playername}. At your service sir.", "lord_intro", [
  ]],

  # dlga_lord_intro:lord_start
  [anyone, "lord_intro", [
  ], "{s11}", "lord_start", [
    (faction_get_slot, ":faction_leader", "$g_talk_troop_faction", slot_faction_leader),
    (str_store_faction_name, s6, "$g_talk_troop_faction"),
    (assign, reg4, 0),
    (str_store_troop_name, s4, "$g_talk_troop"),
    (try_begin),
      (eq, ":faction_leader", "$g_talk_troop"),
      (str_store_string, s9, "@I am {s4}, the ruler of {s6}", 0),
    (else_try),
      (str_store_string, s9, "@I am {s4}, a vassal of {s6}", 0),
    (try_end),
    (assign, ":num_centers", 0),
    (str_clear, s8),
    (try_for_range_backwards, ":cur_center", p_town_1, p_salt_mine),
      (party_slot_eq, ":cur_center", slot_town_lord, "$g_talk_troop"),
      (try_begin),
        (eq, ":num_centers", 0),
        (str_store_party_name, s8, ":cur_center"),
      (else_try),
        (eq, ":num_centers", 1),
        (str_store_party_name, s7, ":cur_center"),
        (str_store_string, s8, "@{s7} and {s8}"),
      (else_try),
        (str_store_party_name, s7, ":cur_center"),
        (str_store_string, s8, "@{s7}, {s8}"),
      (try_end),
      (val_add, ":num_centers", 1),
    (try_end),
    (assign, reg5, ":num_centers"),
    (str_store_string, s11, "@{s9}{reg5? and the lord of {s8}.:.", 0),
  ]],

  # dlga_start:lord_meet_enemy
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (eq, "$g_talk_troop_met", 0),
    (neg|ge, "$g_talk_troop_faction_relation", 0),
    (neg|gt, "$talk_context", 4),
  ], "{s43}", "lord_meet_enemy", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_enemy_meet_default"),
  ]],

  # dlga_lord_meet_enemy:lord_intro
  [anyone|plyr, "lord_meet_enemy", [
  ], "I am {playername}, {s65}.", "lord_intro", [
  ]],

  # dlga_lord_meet_enemy:lord_intro.1
  [anyone|plyr, "lord_meet_enemy", [
  ], "They know me as {playername}. Mark it down, you shall be hearing of me a lot.", "lord_intro", [
  ]],

  # dlga_start:lord_start.3
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (neg|gt, "$talk_context", 4),
  ], "Well, {playername}...", "lord_start", [
  ]],

  # dlga_lord_start:lord_start
  [anyone, "lord_start", [
    (gt, "$g_comment_found", 0),
  ], "{s42}", "lord_start", [
    (try_begin),
      (neg|eq, "$log_comment_relation_change", 0),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", "$log_comment_relation_change"),
    (try_end),
    (assign, "$g_comment_found", 0),
  ]],

  # dlga_lord_start:lord_generic_mission_completed
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 17),
    (quest_slot_eq, qst_lend_surgeon, slot_quest_giver_troop, "$g_talk_troop"),
  ], "Your surgeon managed to convince my friend and made the operation.  The matter is in God's hands now, and all we can do is pray for his recovery. Anyway, I thank you for lending your surgeon to me {sir/madam}. You have a noble spirit. I will not forget it.", "lord_generic_mission_completed", [
    (call_script, "script_finish_quest", qst_lend_surgeon, 100),
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_start:lord_generic_mission_completed.1
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 13),
    (check_quest_succeeded, qst_incriminate_loyal_commander),
    (quest_get_slot, ":quest_target_troop", qst_incriminate_loyal_commander, slot_quest_target_troop),
    (str_store_troop_name, s3, ":quest_target_troop"),
    (quest_get_slot, reg5, qst_incriminate_loyal_commander, slot_quest_gold_reward),
  ], "Hah! Our little plot against {s3} worked perfectly, {playername}. The fool has lost one of his most valuable retainers, and we are one step closer to bringing him to his knees. Here, this purse contains {reg5} denars, and I wish you to have it. You deserve every copper. And, need I remind you, there could be much more to come if you've a mind to earn it...", "lord_generic_mission_completed", [
    (call_script, "script_end_quest", qst_incriminate_loyal_commander),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 5),
    (call_script, "script_change_player_honor", -10),
  ]],

  # dlga_lord_start:close_window
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 13),
    (check_quest_failed, qst_incriminate_loyal_commander),
  ], "You werent't able to complete a simple task. I had set up everything. The only thing you needed to do was sacrifice a messenger, and we would be celebrating now. But no, you were too damned honorable, weren't you?", "close_window", [
    (call_script, "script_end_quest", qst_incriminate_loyal_commander),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -5),
    (call_script, "script_change_player_honor", 3),
  ]],

  # dlga_lord_start:quest_meet_spy_in_enemy_town_completed
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 15),
    (check_quest_succeeded, qst_meet_spy_in_enemy_town),
  ], "Have you brought me any news about that task I gave you? You know the one I mean...", "quest_meet_spy_in_enemy_town_completed", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_completed:quest_meet_spy_in_enemy_town_completed_2
  [anyone|plyr, "quest_meet_spy_in_enemy_town_completed", [
  ], "I have the reports you wanted right here.", "quest_meet_spy_in_enemy_town_completed_2", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_completed_2:lord_pretalk
  [anyone, "quest_meet_spy_in_enemy_town_completed_2", [
  ], "Ahh, well done. It's good to have competent {men/people} on my side. Here is the payment I promised you.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (add_xp_as_reward, 500),
    (quest_get_slot, ":gold", qst_meet_spy_in_enemy_town, slot_quest_gold_reward),
    (call_script, "script_troop_add_gold", 0, ":gold"),
    (call_script, "script_end_quest", qst_meet_spy_in_enemy_town),
  ]],

  # dlga_lord_start:lord_pretalk
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 14),
    (check_quest_succeeded, qst_raid_caravan_to_start_war),
    (quest_get_slot, ":quest_target_faction", qst_raid_caravan_to_start_war, slot_quest_target_faction),
    (str_store_faction_name, s13, ":quest_target_faction"),
  ], "Brilliant work, {playername}! Your caravan raids really got their attention, I must say. I've just received word that {s13} has declared war! Now the time has come for us to reap the benefits of our hard work, {playername}. And by that I of course mean taking and plundering {s13} land! This war is going to make us rich {men/souls}, mark my words!", "lord_pretalk", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 20),
      (try_for_range, ":i_loop", kingdom_heroes_begin, kingdom_heroes_end),
        (store_troop_faction, ":faction_no", ":i_loop"),
        (eq, ":faction_no", "$players_kingdom"),
        (neg|eq, ":i_loop", "$g_talk_troop"),
        (store_random_in_range, ":rand_val", -10, 8),
        (call_script, "script_change_player_relation_with_troop", ":i_loop", ":rand_val"),
      (try_end),
      (call_script, "script_troop_add_gold", 0, 1000),
      (add_xp_as_reward, 4000),
      (call_script, "script_change_player_honor", -10),
      (call_script, "script_end_quest", qst_raid_caravan_to_start_war),
    (else_try),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 10),
      (try_for_range, ":i_loop", kingdom_heroes_begin, kingdom_heroes_end),
        (store_troop_faction, ":faction_no", ":i_loop"),
        (eq, ":faction_no", "$players_kingdom"),
        (neg|eq, ":i_loop", "$g_talk_troop"),
        (store_random_in_range, ":rand_val", -5, 4),
        (call_script, "script_change_player_relation_with_troop", ":i_loop", ":rand_val"),
      (try_end),
      (call_script, "script_troop_add_gold", 0, 500),
      (add_xp_as_reward, 2000),
      (call_script, "script_change_player_honor", -5),
      (call_script, "script_end_quest", qst_raid_caravan_to_start_war),
    (try_end),
  ]],

  # dlga_lord_start:lord_pretalk.1
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 14),
    (check_quest_failed, qst_raid_caravan_to_start_war),
  ], "You incompetent buffoon! What in Hell made you think that getting yourself captured while trying to start a war was a good idea? These plans took months to prepare, and now everything's been ruined! I will not forget this, {playername}. Oh, be assured that I will not.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -10),
    (call_script, "script_end_quest", qst_raid_caravan_to_start_war),
  ]],

  # dlga_lord_start:lord_collect_debt_completed
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 12),
    (quest_slot_eq, qst_collect_debt, slot_quest_current_state, 1),
    (quest_get_slot, ":target_troop", qst_collect_debt, slot_quest_target_troop),
    (str_store_troop_name, s7, ":target_troop"),
    (quest_get_slot, ":total_collected", qst_collect_debt, slot_quest_target_amount),
    (store_div, reg3, ":total_collected", 5),
    (store_sub, reg4, ":total_collected", reg3),
  ], "I'm told that you've collected the money owed me from {s7}. Good, it's past time I had it back. I believe I promised to give you one-fifth of it all, eh? Well, that makes {reg3} denars, so if you give me my share -- that's {reg4} denars -- you can keep the rest.", "lord_collect_debt_completed", [
  ]],

  # dlga_lord_collect_debt_completed:lord_collect_debt_pay
  [anyone|plyr, "lord_collect_debt_completed", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", reg4),
  ], "Of course, {s65}. {reg4} denars, all here.", "lord_collect_debt_pay", [
  ]],

  # dlga_lord_collect_debt_pay:lord_pretalk
  [anyone, "lord_collect_debt_pay", [
  ], "I must admit I'm impressed, {playername}. I had lost hope of ever getting this money back. Please accept my sincere thanks.", "lord_pretalk", [
    (troop_remove_gold, trp_player, reg4),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (add_xp_as_reward, 100),
    (call_script, "script_end_quest", qst_collect_debt),
  ]],

  # dlga_lord_collect_debt_completed:lord_collect_debt_no_pay
  [anyone|plyr, "lord_collect_debt_completed", [
  ], "I am afraid I don't have the money with me sir.", "lord_collect_debt_no_pay", [
  ]],

  # dlga_lord_collect_debt_no_pay:close_window
  [anyone, "lord_collect_debt_no_pay", [
  ], "Is this a joke? I know full well that {s7} gave you the money, and I want every denar owed to me, {sir/madam}. As far as I'm concerned, I hold you personally in my debt until I see that silver.", "close_window", [
    (call_script, "script_change_debt_to_troop", "$g_talk_troop", reg4),
    (call_script, "script_end_quest", qst_collect_debt),
    (call_script, "script_objectionable_action", 4, "str_squander_money"),
  ]],

  # dlga_lord_start:close_window.1
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 7),
    (check_quest_succeeded, qst_kill_local_merchant),
    (quest_slot_eq, qst_kill_local_merchant, slot_quest_current_state, 1),
  ], "I heard you got rid of that poxy merchant that was causing me so much grief. I can see you're not afraid to get your hands dirty, eh? I like that in a {man/woman}. Here's your reward. Remember, {playername}, stick with me and we'll go a long, long way together.", "close_window", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (call_script, "script_troop_add_gold", 0, 1200),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 8),
      (add_xp_as_reward, 600),
      (call_script, "script_end_quest", qst_kill_local_merchant),
      (call_script, "script_objectionable_action", 3, "str_murder_merchant"),
      (assign, "$g_leave_encounter", 1),
    (else_try),
      (call_script, "script_troop_add_gold", 0, 600),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
      (add_xp_as_reward, 300),
      (call_script, "script_end_quest", qst_kill_local_merchant),
      (call_script, "script_objectionable_action", 3, "str_murder_merchant"),
      (assign, "$g_leave_encounter", 1),
    (try_end),
  ]],

  # dlga_lord_start:close_window.2
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 7),
    (check_quest_failed, qst_kill_local_merchant),
  ], "Oh, it's you. Enlighten me, how exactly does one lose a simple fight to some poxy, lowborn merchant? Truly, if I ever need my guardsmen to take a lesson in how to lay down and die, I'll be sure to come to you. Just leave me be, {playername}, I have things to do.", "close_window", [
    (call_script, "script_end_quest", qst_kill_local_merchant),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_start:lord_kill_local_merchant_let_go
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 7),
    (check_quest_succeeded, qst_kill_local_merchant),
    (quest_slot_eq, qst_kill_local_merchant, slot_quest_current_state, 2),
  ], "You! Do you have sawdust between your ears? Did you think that when I said to kill the merchant, I meant you to have a nice chat with him and then let him go?! What possessed you?", "lord_kill_local_merchant_let_go", [
  ]],

  # dlga_lord_kill_local_merchant_let_go:lord_kill_local_merchant_let_go_2
  [anyone|plyr, "lord_kill_local_merchant_let_go", [
  ], "Sir, I made sure he will not act against you.", "lord_kill_local_merchant_let_go_2", [
  ]],

  # dlga_lord_kill_local_merchant_let_go_2:lord_pretalk
  [anyone, "lord_kill_local_merchant_let_go_2", [
  ], "Piffle. You were supposed to remove him, not give him a sermon and send him on his way. He had better do as you say, or you'll both regret it. Here, this is half the money I promised you. Don't say a word, {playername}, you're lucky to get even that. I have little use for {men/people} who cannot follow orders.", "lord_pretalk", [
    (call_script, "script_troop_add_gold", 0, 300),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (add_xp_as_reward, 500),
    (call_script, "script_end_quest", qst_kill_local_merchant),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_start:lord_follow_spy_completed
  [anyone, "lord_start", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 9),
    (eq, "$qst_follow_spy_no_active_parties", 1),
    (party_count_prisoners_of_type, ":num_spies", p_main_party, trp_spy),
    (party_count_prisoners_of_type, ":num_spy_partners", p_main_party, trp_spy_partner),
    (gt, ":num_spies", 0),
    (gt, ":num_spy_partners", 0),
  ], "Beautiful work, {playername}! You captured both the spy and his handler, just as I'd hoped, and the pair are now safely ensconced in my dungeon, waiting to be questioned. My torturer shall be busy tonight! Anyway, I'm very pleased with your success, {playername}, and I give you this purse as a token of my appreciation.", "lord_follow_spy_completed", [
    (party_remove_prisoners, 0, 838, 1),
    (party_remove_prisoners, 0, 839, 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
    (call_script, "script_troop_add_gold", 0, 2000),
    (add_xp_as_reward, 4000),
    (call_script, "script_end_quest", qst_follow_spy),
  ]],

  # dlga_lord_start:lord_follow_spy_half_completed
  [anyone, "lord_start", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 9),
    (eq, "$qst_follow_spy_no_active_parties", 1),
    (party_count_prisoners_of_type, ":num_spies", p_main_party, trp_spy),
    (party_count_prisoners_of_type, ":num_spy_partners", p_main_party, trp_spy_partner),
    (gt, ":num_spies", 0),
    (eq, ":num_spy_partners", 0),
  ], "Blast and damn you! I wanted TWO prisoners, {playername} -- what you've brought me is one step short of useless! I already know everything the spy knows, it was the handler I was after. Here, half a job gets you half a reward. Take it and begone.", "lord_follow_spy_half_completed", [
    (party_remove_prisoners, 0, 838, 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (call_script, "script_troop_add_gold", 0, 1000),
    (add_xp_as_reward, 400),
    (call_script, "script_end_quest", qst_follow_spy),
  ]],

  # dlga_lord_start:lord_follow_spy_half_completed.1
  [anyone, "lord_start", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 9),
    (eq, "$qst_follow_spy_no_active_parties", 1),
    (party_count_prisoners_of_type, ":num_spies", p_main_party, trp_spy),
    (party_count_prisoners_of_type, ":num_spy_partners", p_main_party, trp_spy_partner),
    (eq, ":num_spies", 0),
    (gt, ":num_spy_partners", 0),
  ], "I asked you for two prisoners, {playername}, not one. Two. Still, I suppose you did capture the spy's handler, the more important one of the pair. The spy will not dare return here and will prove quite useless to whatever master he served. 'Tis better than nothing. However, you'll understand if I pay you half the promised reward for what is but half a success.", "lord_follow_spy_half_completed", [
    (party_remove_prisoners, 0, 839, 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (call_script, "script_troop_add_gold", 0, 1000),
    (add_xp_as_reward, 400),
    (call_script, "script_end_quest", qst_follow_spy),
  ]],

  # dlga_lord_start:lord_follow_spy_failed
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 9),
    (eq, "$qst_follow_spy_no_active_parties", 1),
    (party_count_prisoners_of_type, ":num_spies", p_main_party, trp_spy),
    (party_count_prisoners_of_type, ":num_spy_partners", p_main_party, trp_spy_partner),
    (eq, ":num_spies", 0),
    (eq, ":num_spy_partners", 0),
  ], "Truly, {playername}, you are nothing short of totally incompetent. Failing to capture both the spy AND his handler plumbs astonishing new depths of failure. Forget any reward I offered you. You've done nothing to earn it.", "lord_follow_spy_failed", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -2),
    (call_script, "script_end_quest", qst_follow_spy),
  ]],

  # dlga_lord_follow_spy_half_completed:lord_pretalk
  [anyone|plyr, "lord_follow_spy_half_completed", [
  ], "I did my best, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_follow_spy_completed:lord_pretalk
  [anyone|plyr, "lord_follow_spy_completed", [
  ], "Thank you, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_follow_spy_failed:lord_pretalk
  [anyone|plyr, "lord_follow_spy_failed", [
  ], "Hrm. As you like, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_generic_mission_completed.2
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 8),
    (check_quest_succeeded, qst_bring_back_runaway_serfs),
  ], "Damn me, but you've done it, {playername}. All the serfs are back and they're busy preparing for the harvest. You certainly earned your reward. Here, take it, with my compliments.", "lord_generic_mission_completed", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
    (call_script, "script_troop_add_gold", 0, 300),
    (add_xp_as_reward, 300),
    (call_script, "script_end_quest", qst_bring_back_runaway_serfs),
    (call_script, "script_objectionable_action", tmt_humanitarian, "str_round_up_serfs"),
  ]],

  # dlga_lord_start:lord_bring_back_runaway_serfs_failed
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 8),
    (check_quest_failed, qst_bring_back_runaway_serfs),
  ], "{playername}. I have been waiting patiently for my serfs, yet none have returned. Have you an explanation? Were you outwitted by simple fieldhands, or are you merely incompetent? Or perhaps you are plotting with my enemies, intending to ruin me...", "lord_bring_back_runaway_serfs_failed", [
  ]],

  # dlga_lord_bring_back_runaway_serfs_failed:lord_bring_back_runaway_serfs_failed_1a
  [anyone|plyr, "lord_bring_back_runaway_serfs_failed", [
  ], "Forgive me, {s65}, those serfs were slippery as eels.", "lord_bring_back_runaway_serfs_failed_1a", [
  ]],

  # dlga_lord_bring_back_runaway_serfs_failed:lord_bring_back_runaway_serfs_failed_1b
  [anyone|plyr, "lord_bring_back_runaway_serfs_failed", [
  ], "Perhaps if you had treated them better...", "lord_bring_back_runaway_serfs_failed_1b", [
  ]],

  # dlga_lord_bring_back_runaway_serfs_failed_1a:lord_pretalk
  [anyone, "lord_bring_back_runaway_serfs_failed_1a", [
  ], "Hmph, that is hardly an excuse for failure, {playername}. Now if you will excuse me, I need to recruit new men to work these fields before we all starve.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (call_script, "script_end_quest", qst_bring_back_runaway_serfs),
  ]],

  # dlga_lord_bring_back_runaway_serfs_failed_1b:close_window
  [anyone, "lord_bring_back_runaway_serfs_failed_1b", [
  ], "Hah, now you reveal your true colours, traitor! Your words match your actions all too well. I should never have trusted you.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -10),
    (quest_get_slot, ":home_village", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (call_script, "script_change_player_relation_with_center", ":home_village", 6),
    (call_script, "script_end_quest", qst_bring_back_runaway_serfs),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_start:lord_runaway_serf_half_completed
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 8),
    (check_quest_concluded, qst_bring_back_runaway_serfs),
    (assign, reg17, "$qst_bring_back_runaway_serfs_num_parties_returned"),
  ], "You disappoint me, {playername}. There were 3 groups of serfs that I charged you to return. 3. Not {reg17}. I suppose the ones who did come back shall have to work twice as hard to make up for those that got away. As for your reward, {playername}, I'll only pay you for the serfs you returned, not the ones you let fly. Here. Take it, and let this business be done.", "lord_runaway_serf_half_completed", [
    (store_mul, ":reward", "$qst_bring_back_runaway_serfs_num_parties_returned", 100),
    (val_div, ":reward", 2),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", "$qst_bring_back_runaway_serfs_num_parties_returned"),
    (call_script, "script_troop_add_gold", 0, ":reward"),
    (add_xp_as_reward, ":reward"),
    (call_script, "script_objectionable_action", tmt_humanitarian, "str_round_up_serfs"),
    (call_script, "script_end_quest", qst_bring_back_runaway_serfs),
  ]],

  # dlga_lord_runaway_serf_half_completed:lord_pretalk
  [anyone|plyr, "lord_runaway_serf_half_completed", [
  ], "Thank you, {s65}. You are indeed generous.", "lord_pretalk", [
  ]],

  # dlga_lord_runaway_serf_half_completed:lord_pretalk.1
  [anyone|plyr, "lord_runaway_serf_half_completed", [
  ], "Bah, this proved to be a waste of my time.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_deal_with_bandits_completed
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 4),
    (check_quest_succeeded, qst_deal_with_bandits_at_lords_village),
  ], "{playername}, I was told that you have crushed the bandits at my village of {s5}. Please know that I am most grateful to you for that. Please, let me pay the expenses of your campaign. Here, I hope these {reg14} denars will be adequate.", "lord_deal_with_bandits_completed", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 6),
      (store_character_level, ":char_level", trp_player),
      (store_mul, ":prod_val", ":char_level", 40),
      (val_add, ":prod_val", 600),
      (call_script, "script_troop_add_gold", 0, ":prod_val"),
      (add_xp_as_reward, 700),
      (call_script, "script_end_quest", qst_deal_with_bandits_at_lords_village),
      (assign, reg14, ":prod_val"),
      (quest_get_slot, ":target_center", qst_deal_with_bandits_at_lords_village, slot_quest_target_center),
      (str_store_party_name, s5, ":target_center"),
    (else_try),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
      (store_character_level, ":char_level", trp_player),
      (store_mul, ":prod_val", ":char_level", 20),
      (val_add, ":prod_val", 300),
      (call_script, "script_troop_add_gold", 0, ":prod_val"),
      (add_xp_as_reward, 350),
      (call_script, "script_end_quest", qst_deal_with_bandits_at_lords_village),
      (assign, reg14, ":prod_val"),
      (quest_get_slot, ":target_center", qst_deal_with_bandits_at_lords_village, slot_quest_target_center),
      (str_store_party_name, s5, ":target_center"),
    (try_end),
  ]],

  # dlga_lord_deal_with_bandits_completed:lord_pretalk
  [anyone|plyr, "lord_deal_with_bandits_completed", [
  ], "Not a problem, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_deal_with_bandits_completed:lord_pretalk.1
  [anyone|plyr, "lord_deal_with_bandits_completed", [
  ], "Glad to be of service.", "lord_pretalk", [
  ]],

  # dlga_lord_deal_with_bandits_completed:lord_pretalk.2
  [anyone|plyr, "lord_deal_with_bandits_completed", [
  ], "It was mere child's play.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_pretalk.2
  [anyone, "lord_start", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 4),
    (check_quest_concluded, qst_deal_with_bandits_at_lords_village),
  ], "Damn it, {playername}. I heard that you were unable to drive off the bandits from my village of {s5}, and thanks to you, my village now lies in ruins. Everyone said that you were a capable warrior, but appearently, they were wrong.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -5),
    (call_script, "script_end_quest", qst_deal_with_bandits_at_lords_village),
    (quest_get_slot, ":village", qst_deal_with_bandits_at_lords_village, slot_quest_target_center),
    (str_store_party_name, s5, ":village"),
  ]],

  # dlga_lord_start:lord_deliver_cattle_to_army_thank
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 20),
    (check_quest_succeeded, qst_deliver_cattle_to_army),
    (quest_get_slot, reg13, qst_deliver_cattle_to_army, slot_quest_target_amount),
  ], "Ah, {playername}. My quartermaster has informed me of your delivery, {reg13} heads of cattle, as I requested. I'm impressed.", "lord_deliver_cattle_to_army_thank", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (quest_get_slot, ":quest_target_amount", qst_deliver_cattle_to_army, slot_quest_target_amount),
    (store_mul, ":reward", ":quest_target_amount", 100),
    (call_script, "script_troop_add_gold", 0, ":reward"),
    (val_div, ":reward", 5),
    (add_xp_as_reward, ":reward"),
    (call_script, "script_end_quest", qst_deliver_cattle_to_army),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (setup_quest_text, qst_follow_army),
    (str_store_string, s2, "@Your mission is complete, {s9} wants you to resume following his army until further notice."),
    (call_script, "script_start_quest", qst_follow_army, "$g_talk_troop"),
    (assign, "$g_player_follow_army_warnings", 0),
  ]],

  # dlga_lord_deliver_cattle_to_army_thank:lord_pretalk
  [anyone|plyr, "lord_deliver_cattle_to_army_thank", [
  ], "Not a problem, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_deliver_cattle_to_army_thank:lord_pretalk.1
  [anyone|plyr, "lord_deliver_cattle_to_army_thank", [
  ], "Glad to be of service.", "lord_pretalk", [
  ]],

  # dlga_lord_deliver_cattle_to_army_thank:lord_pretalk.2
  [anyone|plyr, "lord_deliver_cattle_to_army_thank", [
  ], "Mere child's play.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_scout_waypoints_thank
  [anyone, "lord_start", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 22),
    (check_quest_succeeded, qst_scout_waypoints),
    (str_store_party_name, s13, "$qst_scout_waypoints_wp_1"),
    (str_store_party_name, s14, "$qst_scout_waypoints_wp_2"),
    (str_store_party_name, s15, "$qst_scout_waypoints_wp_3"),
  ], "You make a good scout, {playername}. My runner just brought me your reports of the mission to {s13}, {s14} and {s15}. Well done.", "lord_scout_waypoints_thank", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (add_xp_as_reward, 100),
    (call_script, "script_end_quest", qst_scout_waypoints),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (setup_quest_text, qst_follow_army),
    (str_store_string, s2, "@Your mission is complete, {s9} wants you to resume following his army until further notice."),
    (call_script, "script_start_quest", qst_follow_army, "$g_talk_troop"),
    (assign, "$g_player_follow_army_warnings", 0),
  ]],

  # dlga_lord_scout_waypoints_thank:lord_pretalk
  [anyone|plyr, "lord_scout_waypoints_thank", [
  ], "A simple task, {s65}.", "lord_pretalk", [
  ]],

  # dlga_lord_scout_waypoints_thank:lord_pretalk.1
  [anyone|plyr, "lord_scout_waypoints_thank", [
  ], "Nothing I couldn't handle.", "lord_pretalk", [
  ]],

  # dlga_lord_scout_waypoints_thank:lord_pretalk.2
  [anyone|plyr, "lord_scout_waypoints_thank", [
  ], "My pleasure, sir.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_mission_told_deliver_cattle_to_army
  [anyone, "lord_start", [
    (check_quest_active, "qst_follow_army"),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_marshall, "$g_talk_troop"),
    (eq, "$g_random_army_quest", 20),
    (quest_get_slot, ":quest_target_amount", "$g_random_army_quest", slot_quest_target_amount),
    (assign, reg3, ":quest_target_amount"),
  ], "The army's supplies are dwindling too quickly, {playername}. I need you to bring me {reg3} heads of cattle so I can keep the troops fed. I care very little about where you get them, just bring them to me as soon as you can.", "lord_mission_told_deliver_cattle_to_army", [
  ]],

  # dlga_lord_mission_told_deliver_cattle_to_army:lord_mission_told_deliver_cattle_to_army_accepted
  [anyone|plyr, "lord_mission_told_deliver_cattle_to_army", [
  ], "Very well, I can find you some cattle.", "lord_mission_told_deliver_cattle_to_army_accepted", [
  ]],

  # dlga_lord_mission_told_deliver_cattle_to_army:lord_mission_told_deliver_cattle_to_army_rejected
  [anyone|plyr, "lord_mission_told_deliver_cattle_to_army", [
  ], "Sorry, sir, I have other plans.", "lord_mission_told_deliver_cattle_to_army_rejected", [
  ]],

  # dlga_lord_mission_told_deliver_cattle_to_army_accepted:close_window
  [anyone, "lord_mission_told_deliver_cattle_to_army_accepted", [
  ], "Excellent! You know what to do, {playername}, now get to it. I need that cattle sooner rather than later.", "close_window", [
    (call_script, "script_end_quest", qst_follow_army),
    (quest_get_slot, ":quest_target_amount", "$g_random_army_quest", slot_quest_target_amount),
    (str_store_troop_name_link, s13, "$g_talk_troop"),
    (assign, reg3, ":quest_target_amount"),
    (setup_quest_text, "$g_random_army_quest"),
    (str_store_string, s2, "@{s13} asked you to gather {reg3} heads of cattle and deliver them back to him."),
    (call_script, "script_start_quest", "$g_random_army_quest", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_told_deliver_cattle_to_army_rejected:close_window
  [anyone, "lord_mission_told_deliver_cattle_to_army_rejected", [
  ], "That . . . is unfortunate, {playername}. I shall have to find someone else who's up to the task. Please go now, I've work to do.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_start:lord_report_to_army_asked
  [anyone, "lord_start", [
    (check_quest_active, "qst_report_to_army"),
    (quest_slot_eq, qst_report_to_army, slot_quest_target_troop, "$g_talk_troop"),
  ], "Ah, you have arrived at last, {playername}. We've been expecting you. I hope you have brought with you troops of sufficient number and experience.", "lord_report_to_army_asked", [
  ]],

  # dlga_lord_report_to_army_asked:lord_report_to_army_completed
  [anyone|plyr, "lord_report_to_army_asked", [
    (quest_get_slot, ":target_amount", qst_report_to_army, slot_quest_target_amount),
    (call_script, "script_party_count_fit_for_battle", 0),
    (gt, reg0, ":target_amount"),
  ], "I have a company of good, hardened soldiers with me. We are ready to join you.", "lord_report_to_army_completed", [
  ]],

  # dlga_lord_report_to_army_asked:lord_report_to_army_continue
  [anyone|plyr, "lord_report_to_army_asked", [
  ], "I don't have the sufficient number of troops yet. I will need some more time.", "lord_report_to_army_continue", [
  ]],

  # dlga_lord_report_to_army_completed:close_window
  [anyone, "lord_report_to_army_completed", [
  ], "Excellent. I will send the word when I have a task for you. For the moment, just follow us and stay close. We'll be moving soon.", "close_window", [
    (call_script, "script_end_quest", qst_report_to_army),
    (quest_set_slot, qst_report_to_army, slot_quest_giver_troop, "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (setup_quest_text, qst_follow_army),
    (str_store_string, s2, "@{s9} wants you to follow his army until further notice."),
    (call_script, "script_start_quest", qst_follow_army, "$g_talk_troop"),
    (assign, "$g_player_follow_army_warnings", 0),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_report_to_army_continue:close_window
  [anyone, "lord_report_to_army_continue", [
  ], "Then you'd better hurry. We'll be moving out soon against the enemy and I need every able hand we can muster.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_start:lord_mission_told_scout_waypoints
  [anyone, "lord_start", [
    (check_quest_active, "qst_follow_army"),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_marshall, "$g_talk_troop"),
    (eq, "$g_random_army_quest", 22),
    (str_store_party_name, s13, "$qst_scout_waypoints_wp_1"),
    (str_store_party_name, s14, "$qst_scout_waypoints_wp_2"),
    (str_store_party_name, s15, "$qst_scout_waypoints_wp_3"),
  ], "{playername}, I need a volunteer to scout the area. We're sorely lacking on information, and I simply must have a better picture of the situation before we can proceed. I want you to go to {s13}, {s14} and {s15} and report back whatever you find.", "lord_mission_told_scout_waypoints", [
  ]],

  # dlga_lord_mission_told_scout_waypoints:lord_mission_told_scout_waypoints_accepted
  [anyone|plyr, "lord_mission_told_scout_waypoints", [
  ], "You've found your volunteer, sir.", "lord_mission_told_scout_waypoints_accepted", [
  ]],

  # dlga_lord_mission_told_scout_waypoints:lord_mission_told_scout_waypoints_rejected
  [anyone|plyr, "lord_mission_told_scout_waypoints", [
  ], "I fear I must decline.", "lord_mission_told_scout_waypoints_rejected", [
  ]],

  # dlga_lord_mission_told_scout_waypoints_accepted:close_window
  [anyone, "lord_mission_told_scout_waypoints_accepted", [
  ], "Good {man/lass}! Simply pass near {s13}, {s14} and {s15} and check out what's there. Make a note of anything you find and return to me as soon as possible.", "close_window", [
    (call_script, "script_end_quest", qst_follow_army),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s13, "$qst_scout_waypoints_wp_1"),
    (str_store_party_name_link, s14, "$qst_scout_waypoints_wp_2"),
    (str_store_party_name_link, s15, "$qst_scout_waypoints_wp_3"),
    (setup_quest_text, "$g_random_army_quest"),
    (str_store_string, s2, "@{s9} asked you to scout {s13}, {s14} and {s15}, then report back."),
    (call_script, "script_start_quest", "$g_random_army_quest", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_told_scout_waypoints_rejected:lord_pretalk
  [anyone, "lord_mission_told_scout_waypoints_rejected", [
  ], "Hm. I'm disappointed, {playername}. Very disappointed. We'll talk later, I need to go and find somebody to scout for us.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_generic_mission_thank:lord_generic_mission_completed
  [anyone, "lord_generic_mission_thank", [
  ], "You have been most helpful, {playername}. My thanks.", "lord_generic_mission_completed", [
  ]],

  # dlga_lord_generic_mission_completed:lord_pretalk
  [anyone|plyr, "lord_generic_mission_completed", [
  ], "It was an honour to serve.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_pay_debt_2
  [anyone, "lord_start", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (troop_get_slot, ":cur_debt", "$g_talk_troop", slot_troop_player_debt),
    (gt, ":cur_debt", 0),
    (assign, reg1, ":cur_debt"),
  ], "I think you owe me {reg1} denars, {playername}. Do you intend to pay your debt anytime soon?", "lord_pay_debt_2", [
  ]],

  # dlga_lord_pay_debt_2:lord_pay_debt_3_1
  [anyone|plyr, "lord_pay_debt_2", [
    (troop_get_slot, ":player_debt", "$g_talk_troop", slot_troop_player_debt),
    (store_troop_gold, ":gold", trp_player),
    (neg|gt, ":player_debt", ":gold"),
  ], "That is why I came, {s65}. Here it is, every denar I owe you.", "lord_pay_debt_3_1", [
    (troop_get_slot, ":player_debt", "$g_talk_troop", slot_troop_player_debt),
    (troop_remove_gold, trp_player, ":player_debt"),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_debt, 0),
  ]],

  # dlga_lord_pay_debt_2:lord_pay_debt_3_2
  [anyone|plyr, "lord_pay_debt_2", [
  ], "Alas, I don't have sufficient funds, {s65}. But I'll pay you soon enough.", "lord_pay_debt_3_2", [
  ]],

  # dlga_lord_pay_debt_3_1:lord_pretalk
  [anyone, "lord_pay_debt_3_1", [
  ], "Ah, excellent. You are a {man/woman} of honour, {playername}. I am satisfied, yopur debt to me has been paid in full.", "lord_pretalk", [
  ]],

  # dlga_lord_pay_debt_3_2:lord_pretalk
  [anyone, "lord_pay_debt_3_2", [
  ], "Well, don't keep me waiting much longer.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_buy_prisoner
  [anyone, "lord_start", [
    (party_slot_eq, "$g_encountered_party", slot_town_lord, "$g_talk_troop"),
    (ge, "$g_talk_troop_faction_relation", 0),
    (neg|eq, "$g_ransom_offer_rejected", 1),
    (neg|ge, "$g_encountered_party_2", 0),
    (hero_can_join_as_prisoner, "$g_encountered_party"),
    (store_random_in_range, ":rand_val", 0, 100),
    (neg|ge, ":rand_val", 10),
    (party_get_num_prisoner_stacks, ":num_prisoner_stacks", p_main_party),
    (assign, "$prisoner_lord_to_buy", -1),
    (try_for_range, ":i_loop", 0, ":num_prisoner_stacks"),
      (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, ":i_loop"),
      (troop_slot_eq, ":prisoner_troop", slot_troop_occupation, slto_kingdom_hero),
      (store_troop_faction, ":faction_no", ":prisoner_troop"),
      (store_relation, ":relation", ":faction_no", "$g_talk_troop_faction"),
      (neg|ge, ":relation", 0),
      (assign, "$prisoner_lord_to_buy", ":prisoner_troop"),
    (try_end),
    (gt, "$prisoner_lord_to_buy", 0),
    (assign, ":tmp_val", 1),
    (try_begin),
      (check_quest_active, "qst_capture_enemy_hero"),
      (store_troop_faction, ":faction_no_2", "$prisoner_lord_to_buy"),
      (quest_slot_eq, qst_capture_enemy_hero, slot_quest_target_faction, ":faction_no_2"),
      (assign, ":tmp_val", 0),
    (try_end),
    (eq, ":tmp_val", 1),
    (str_store_troop_name, s3, "$prisoner_lord_to_buy"),
    (assign, reg5, "$prisoner_lord_to_buy"),
    (call_script, "script_calculate_ransom_amount_for_troop", "$prisoner_lord_to_buy"),
    (assign, reg6, reg0),
    (val_div, reg6, 2),
    (assign, "$temp", reg6),
  ], "I heard that you have captured our enemy {s3} and he is with you at the moment. I can pay you {reg6} denars for him if you want to get rid of him. You can wait for his family to pay his ransom of course, but there is no telling how long that will take, eh?", "lord_buy_prisoner", [
  ]],

  # dlga_lord_buy_prisoner:lord_buy_prisoner_accept
  [anyone|plyr, "lord_buy_prisoner", [
  ], "I accept your offer. I'll leave {s3} to you for {reg6} denars.", "lord_buy_prisoner_accept", [
  ]],

  # dlga_lord_buy_prisoner:lord_buy_prisoner_deny
  [anyone|plyr, "lord_buy_prisoner", [
  ], "I fear I can't accept your offer.", "lord_buy_prisoner_deny", [
    (assign, "$g_ransom_offer_rejected", 1),
  ]],

  # dlga_lord_buy_prisoner_accept:lord_pretalk
  [anyone, "lord_buy_prisoner_accept", [
  ], "Excellent! Here's your {reg6} denars. I'll send some men to take him to our prison with due haste.", "lord_pretalk", [
    (remove_troops_from_prisoners, "$prisoner_lord_to_buy", 1),
    (call_script, "script_troop_add_gold", 0, "$temp"),
    (party_add_prisoners, "$g_encountered_party", "$prisoner_lord_to_buy", 1),
    (troop_set_slot, "$prisoner_lord_to_buy", slot_troop_prisoner_of_party, "$g_encountered_party"),
  ]],

  # dlga_lord_buy_prisoner_deny:lord_pretalk
  [anyone, "lord_buy_prisoner_deny", [
  ], "Mmm. As you wish, {playername}, but you'll not get a better offer. Take it from me.", "lord_pretalk", [
  ]],

  # dlga_lord_start:lord_talk
  [anyone, "lord_start", [
  ], "What is it?", "lord_talk", [
  ]],

  # dlga_lord_pretalk:lord_talk
  [anyone, "lord_pretalk", [
  ], "Anything else?", "lord_talk", [
  ]],

  # dlga_hero_pretalk:lord_talk
  [anyone, "hero_pretalk", [
  ], "Anything else?", "lord_talk", [
  ]],

  # dlga_lord_talk:lord_lend_companion_end
  [anyone|plyr, "lord_talk", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (check_quest_active, "qst_lend_companion"),
    (quest_slot_eq, qst_lend_companion, slot_quest_giver_troop, "$g_talk_troop"),
    (store_current_day, ":cur_day"),
    (quest_get_slot, ":quest_target_amount", qst_lend_companion, slot_quest_target_amount),
    (ge, ":cur_day", ":quest_target_amount"),
    (quest_get_slot, ":quest_target_troop", qst_lend_companion, slot_quest_target_troop),
    (str_store_troop_name, s14, ":quest_target_troop"),
    (troop_get_type, reg3, ":quest_target_troop"),
    (val_mod, reg3, 2),
  ], "I should like {s14} returned to me, {s65}, if you no longer require {reg3?her:his} services.", "lord_lend_companion_end", [
  ]],

  # dlga_lord_lend_companion_end:lord_pretalk
  [anyone, "lord_lend_companion_end", [
    (neg|hero_can_join, p_main_party),
  ], "You've too many men in your company already, {playername}. You could not lead any more at the moment.", "lord_pretalk", [
  ]],

  # dlga_lord_lend_companion_end:lord_pretalk.1
  [anyone, "lord_lend_companion_end", [
  ], "Certainly, {playername}. {reg3?She:He} is a bright {reg3?girl:fellow}, you're a lucky {man/woman} to have such worthy companions.", "lord_pretalk", [
    (quest_get_slot, ":quest_target_troop", qst_lend_companion, slot_quest_target_troop),
    (party_add_members, "p_main_party", ":quest_target_troop", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (add_xp_as_reward, 100),
    (call_script, "script_end_quest", qst_lend_companion),
    (str_store_troop_name, s14, ":quest_target_troop"),
    (troop_get_type, reg3, ":quest_target_troop"),
    (val_mod, reg3, 2),
  ]],

  # dlga_lord_talk:lord_ask_to_collect_debt
  [anyone|plyr, "lord_talk", [
    (check_quest_active, "qst_collect_debt"),
    (quest_slot_eq, qst_collect_debt, slot_quest_current_state, 0),
    (quest_get_slot, ":quest_target_troop", qst_collect_debt, slot_quest_target_troop),
    (eq, "$g_talk_troop", ":quest_target_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_collect_debt, slot_quest_giver_troop),
    (str_store_troop_name, s1, ":quest_giver_troop"),
  ], "I've come to collect the debt you owe to {s1}.", "lord_ask_to_collect_debt", [
    (assign, "$g_convince_quest", 12),
  ]],

  # dlga_lord_ask_to_collect_debt:lord_ask_to_collect_debt_2
  [anyone, "lord_ask_to_collect_debt", [
  ], "Oh. Well, {s1} did lend me some silver a ways back, but I've done him many favours in the past and I consider that money as my due payment.", "lord_ask_to_collect_debt_2", [
  ]],

  # dlga_lord_ask_to_collect_debt_2:convince_begin
  [anyone|plyr, "lord_ask_to_collect_debt_2", [
  ], "{s1} considers it a debt. He asked me to speak to you on his behalf.", "convince_begin", [
  ]],

  # dlga_lord_ask_to_collect_debt_2:lord_pretalk
  [anyone|plyr, "lord_ask_to_collect_debt_2", [
  ], "Then I will not press the matter any further.", "lord_pretalk", [
  ]],

  # dlga_convince_accept:close_window
  [anyone, "convince_accept", [
    (check_quest_active, "qst_collect_debt"),
    (quest_slot_eq, qst_collect_debt, slot_quest_target_troop, "$g_talk_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_collect_debt, slot_quest_giver_troop),
    (str_store_troop_name, s8, ":quest_giver_troop"),
    (quest_get_slot, reg10, qst_collect_debt, slot_quest_target_amount),
  ], "My debt to {s8} has long been overdue and was a source of great discomfort to me. Thank you for accepting to take the money to him. Please give him these {reg10} denars and thank him on my behalf.", "close_window", [
    (call_script, "script_troop_add_gold", 0, reg10),
    (quest_set_slot, qst_collect_debt, slot_quest_current_state, 1),
    (call_script, "script_succeed_quest", qst_collect_debt),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_talk:lord_ask_to_make_peace
  [anyone|plyr, "lord_talk", [
    (check_quest_active, "qst_persuade_lords_to_make_peace"),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (this_or_next|eq, ":quest_target_troop", "$g_talk_troop"),
    (eq, ":quest_object_troop", "$g_talk_troop"),
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_faction", qst_persuade_lords_to_make_peace, slot_quest_object_faction),
    (str_store_faction_name, s12, ":quest_target_faction"),
    (str_store_faction_name, s13, ":quest_object_faction"),
  ], "Please, {s64}, it's time to end this war between {s12} and {s13}.", "lord_ask_to_make_peace", [
    (assign, "$g_convince_quest", 31),
  ]],

  # dlga_lord_ask_to_make_peace:lord_ask_to_make_peace_2
  [anyone, "lord_ask_to_make_peace", [
  ], "Eh? I'm not sure I heard you right, {playername}. War is not easily forgotten by either side of the conflict, and I have a very long memory. Why should I take any interest in brokering peace with those dogs?", "lord_ask_to_make_peace_2", [
  ]],

  # dlga_lord_ask_to_make_peace_2:convince_begin
  [anyone|plyr, "lord_ask_to_make_peace_2", [
  ], "Perhaps I can talk you into it...", "convince_begin", [
  ]],

  # dlga_lord_ask_to_make_peace_2:lord_pretalk
  [anyone|plyr, "lord_ask_to_make_peace_2", [
  ], "Never mind, peace can wait for now.", "lord_pretalk", [
  ]],

  # dlga_convince_accept:close_window.1
  [anyone, "convince_accept", [
    (check_quest_active, "qst_persuade_lords_to_make_peace"),
    (this_or_next|quest_slot_eq, qst_persuade_lords_to_make_peace, slot_quest_target_troop, "$g_talk_troop"),
    (quest_slot_eq, qst_persuade_lords_to_make_peace, slot_quest_object_troop, "$g_talk_troop"),
    (quest_get_slot, ":quest_object_faction", qst_persuade_lords_to_make_peace, slot_quest_object_faction),
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (str_store_faction_name, s12, ":quest_object_faction"),
    (str_store_faction_name, s13, ":quest_target_faction"),
    (try_begin),
      (eq, ":quest_object_faction", "$g_talk_troop_faction"),
      (str_store_faction_name, s14, ":quest_target_faction"),
    (else_try),
      (str_store_faction_name, s14, ":quest_object_faction"),
    (try_end),
  ], "You... have convinced me, {playername}. Very well then, you've my blessing to bring a peace offer to {s14}. I cannot guarantee they will accept it, but on the off-chance they do, I will stand by it.", "close_window", [
    (store_mul, ":new_value", "$g_talk_troop", -1),
    (try_begin),
      (quest_slot_eq, qst_persuade_lords_to_make_peace, slot_quest_target_troop, "$g_talk_troop"),
      (quest_set_slot, qst_persuade_lords_to_make_peace, slot_quest_target_troop, ":new_value"),
    (else_try),
      (quest_set_slot, qst_persuade_lords_to_make_peace, slot_quest_object_troop, ":new_value"),
    (try_end),
    (quest_set_slot, qst_persuade_lords_to_make_peace, slot_quest_convince_value, 1500),
    (assign, "$g_leave_encounter", 1),
    (neg|quest_slot_ge, qst_persuade_lords_to_make_peace, slot_quest_target_troop, 0),
    (neg|quest_slot_ge, qst_persuade_lords_to_make_peace, slot_quest_object_troop, 0),
    (call_script, "script_succeed_quest", qst_persuade_lords_to_make_peace),
  ]],

  # dlga_lord_talk:lord_challenge_duel_for_lady
  [anyone|plyr, "lord_talk", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (check_quest_active, "qst_duel_for_lady"),
    (neg|check_quest_concluded, qst_duel_for_lady),
    (quest_slot_eq, qst_duel_for_lady, slot_quest_target_troop, "$g_talk_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_duel_for_lady, slot_quest_giver_troop),
    (str_store_troop_name, s1, ":quest_giver_troop"),
  ], "I want you to take back your accusations against {s1}.", "lord_challenge_duel_for_lady", [
  ]],

  # dlga_lord_challenge_duel_for_lady:lord_challenge_duel_for_lady_2
  [anyone, "lord_challenge_duel_for_lady", [
  ], "What accusations? Everyone knows that she beds her stable boys and anyone else she can lay hands on while her husband is away. I merely repeat the words of many.", "lord_challenge_duel_for_lady_2", [
  ]],

  # dlga_lord_challenge_duel_for_lady_2:lord_challenge_duel_for_lady_3
  [anyone|plyr, "lord_challenge_duel_for_lady_2", [
  ], "You will recant these lies, sirrah, or prove them against my sword!", "lord_challenge_duel_for_lady_3", [
  ]],

  # dlga_lord_challenge_duel_for_lady_2:lord_pretalk
  [anyone|plyr, "lord_challenge_duel_for_lady_2", [
  ], "If you say so...", "lord_pretalk", [
  ]],

  # dlga_lord_challenge_duel_for_lady_3:close_window
  [anyone, "lord_challenge_duel_for_lady_3", [
  ], "You are challenging me to a duel? How droll! As you wish, {playername}, it will be good sport to bash your head in.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -20),
    (assign, "$g_leave_encounter", 1),
    (try_begin),
      (is_between, "$g_encountered_party", p_town_1, p_castle_1),
      (party_get_slot, ":arena_scene", "$g_encountered_party", slot_town_arena),
    (else_try),
      (assign, ":closest_dist", 100000),
      (assign, ":closest_town", -1),
      (try_for_range, ":cur_town", p_town_1, p_castle_1),
        (store_distance_to_party_from_party, ":dist", ":cur_town", p_main_party),
        (neg|ge, ":dist", ":closest_dist"),
        (assign, ":closest_dist", ":dist"),
        (assign, ":closest_town", ":cur_town"),
      (try_end),
      (party_get_slot, ":arena_scene", ":closest_town", slot_town_arena),
    (try_end),
    (modify_visitors_at_site, ":arena_scene"),
    (reset_visitors),
    (set_visitor, 0, "trp_player"),
    (set_visitor, 1, "$g_talk_troop"),
    (set_jump_mission, mst_arena_challenge_fight),
    (jump_to_scene, ":arena_scene"),
    (try_begin),
      (neg|eq, "$talk_context", tc_court_talk),
      (jump_to_menu, "mnu_arena_duel_fight"),
    (try_end),
  ]],

  # dlga_lord_talk:lord_message_delivered
  [anyone|plyr, "lord_talk", [
    (check_quest_active, "qst_deliver_message"),
    (quest_get_slot, ":quest_target_troop", qst_deliver_message, slot_quest_target_troop),
    (eq, "$g_talk_troop", ":quest_target_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_message, slot_quest_giver_troop),
    (str_store_troop_name, s9, ":quest_giver_troop"),
  ], "I bring a message from {s9}.", "lord_message_delivered", [
  ]],

  # dlga_lord_message_delivered:lord_pretalk
  [anyone, "lord_message_delivered", [
  ], "Oh? Let me see that... Well well well! It was good of you to bring me this, {playername}. Take my seal as proof that I've received it, and give my regards to {s9} when you see him again.", "lord_pretalk", [
    (call_script, "script_end_quest", 0),
    (quest_get_slot, ":quest_giver", qst_deliver_message, slot_quest_giver_troop),
    (str_store_troop_name, s9, ":quest_giver"),
    (call_script, "script_change_player_relation_with_troop", ":quest_giver", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
  ]],

  # dlga_lord_talk:lord_message_delivered_enemy
  [anyone|plyr, "lord_talk", [
    (check_quest_active, "qst_deliver_message_to_enemy_lord"),
    (quest_get_slot, ":quest_target_troop", qst_deliver_message_to_enemy_lord, slot_quest_target_troop),
    (eq, "$g_talk_troop", ":quest_target_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_message_to_enemy_lord, slot_quest_giver_troop),
    (str_store_troop_name, s9, ":quest_giver_troop"),
  ], "I bring a message from {s9}.", "lord_message_delivered_enemy", [
  ]],

  # dlga_lord_message_delivered_enemy:close_window
  [anyone, "lord_message_delivered_enemy", [
  ], "Oh? Let me see that... Hmmm. It was good of you to bring me this, {playername}. Take my seal as proof that I've received it, with my thanks.", "close_window", [
    (call_script, "script_end_quest", qst_deliver_message_to_enemy_lord),
    (quest_get_slot, ":quest_giver", qst_deliver_message_to_enemy_lord, slot_quest_giver_troop),
    (call_script, "script_change_player_relation_with_troop", ":quest_giver", 3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_talk:lord_deliver_message_prisoner
  [anyone|plyr, "lord_talk", [
    (check_quest_active, "qst_deliver_message_to_prisoner_lord"),
    (quest_slot_eq, qst_deliver_message_to_prisoner_lord, slot_quest_target_troop, "$g_talk_troop"),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_message_to_prisoner_lord, slot_quest_giver_troop),
    (str_store_troop_name, s11, ":quest_giver_troop"),
  ], "I bring a message from {s11}.", "lord_deliver_message_prisoner", [
    (call_script, "script_end_quest", qst_deliver_message_to_prisoner_lord),
  ]],

  # dlga_lord_deliver_message_prisoner:lord_deliver_message_prisoner_2
  [anyone, "lord_deliver_message_prisoner", [
  ], "Can it be true? Oh, thank you kindly, {playername}! You have brought hope and some small ray of light to these bleak walls. Perhaps one day I will be able to repay you.", "lord_deliver_message_prisoner_2", [
  ]],

  # dlga_lord_deliver_message_prisoner_2:lord_deliver_message_prisoner_2a
  [anyone|plyr, "lord_deliver_message_prisoner_2", [
  ], " 'Twas the least I could do, {s65}.", "lord_deliver_message_prisoner_2a", [
  ]],

  # dlga_lord_deliver_message_prisoner_2a:close_window
  [anyone, "lord_deliver_message_prisoner_2a", [
  ], "You've no idea how grateful I am, {playername}. A thousand thanks and more.", "close_window", [
  ]],

  # dlga_lord_deliver_message_prisoner_2:lord_deliver_message_prisoner_2b
  [anyone|plyr, "lord_deliver_message_prisoner_2", [
  ], "Worry not, {s65}. You'll have ample opportunity once you are free again.", "lord_deliver_message_prisoner_2b", [
  ]],

  # dlga_lord_deliver_message_prisoner_2b:close_window
  [anyone, "lord_deliver_message_prisoner_2b", [
  ], "Hah, of course, {playername}. My eternal thanks go with you.", "close_window", [
  ]],

  # dlga_lord_talk:lord_rescue_by_replace_offer
  [anyone|plyr, "lord_talk", [
    (troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (check_quest_active, "qst_rescue_lord_by_replace"),
    (quest_slot_eq, qst_rescue_lord_by_replace, slot_quest_target_troop, "$g_talk_troop"),
    (neg|check_quest_succeeded, qst_rescue_lord_by_replace),
  ], "Fear not, I am here to rescue you.", "lord_rescue_by_replace_offer", [
  ]],

  # dlga_lord_rescue_by_replace_offer:lord_rescue_by_replace_offer_2
  [anyone, "lord_rescue_by_replace_offer", [
  ], "By God, are you serious? What is your plan?", "lord_rescue_by_replace_offer_2", [
  ]],

  # dlga_lord_rescue_by_replace_offer_2:lord_rescue_by_replace_offer_3
  [anyone|plyr, "lord_rescue_by_replace_offer_2", [
  ], "A simple ruse, {s65}. If we exchange garments, I shall take your place here in prison, while you make your escape disguised as myself. I paid the guards a handsome bribe, with which I am sure they have already purchased half the wine stocks of the nearest tavern. With some luck they'll soon get so drunk they'd have trouble recognising their own mothers, let alone telling one of us from the other. At least not until you are safely away.", "lord_rescue_by_replace_offer_3", [
  ]],

  # dlga_lord_rescue_by_replace_offer_3:lord_rescue_by_replace_offer_4
  [anyone, "lord_rescue_by_replace_offer_3", [
  ], "Hmm, it might just work... But what of you, my {friend/lady}? The guards won't take kindly to this trickery. You may end up spending some time in this cell yourself.", "lord_rescue_by_replace_offer_4", [
  ]],

  # dlga_lord_rescue_by_replace_offer_4:lord_rescue_by_replace_offer_5a
  [anyone|plyr, "lord_rescue_by_replace_offer_4", [
  ], "Not to worry, {s65}. The place is already starting to grow on me.", "lord_rescue_by_replace_offer_5a", [
  ]],

  # dlga_lord_rescue_by_replace_offer_4:lord_rescue_by_replace_offer_5b
  [anyone|plyr, "lord_rescue_by_replace_offer_4", [
  ], "I shall be fine as long there is an ample reward waiting at the end.", "lord_rescue_by_replace_offer_5b", [
  ]],

  # dlga_lord_rescue_by_replace_offer_5a:lord_rescue_by_replace_offer_6
  [anyone, "lord_rescue_by_replace_offer_5a", [
  ], "You are a brave soul indeed. I won't forget this.", "lord_rescue_by_replace_offer_6", [
  ]],

  # dlga_lord_rescue_by_replace_offer_5b:lord_rescue_by_replace_offer_6
  [anyone, "lord_rescue_by_replace_offer_5b", [
  ], "Of course, my {friend/lady}, of course! Come to me when you have regained your freedom, and perhaps I shall be able to repay the debt I owe you.", "lord_rescue_by_replace_offer_6", [
  ]],

  # dlga_lord_rescue_by_replace_offer_6:close_window
  [anyone|plyr, "lord_rescue_by_replace_offer_6", [
  ], "Quickly, {s65}, let us change garments. It is past time you were away from here.", "close_window", [
    (call_script, "script_succeed_quest", qst_rescue_lord_by_replace),
    (quest_get_slot, ":quest_target_troop", qst_rescue_lord_by_replace, slot_quest_target_troop),
    (quest_get_slot, ":quest_target_center", qst_rescue_lord_by_replace, slot_quest_target_center),
    (party_remove_prisoners, ":quest_target_center", ":quest_target_troop", 1),
    (troop_set_slot, ":quest_target_troop", slot_troop_prisoner_of_party, -1),
    (assign, "$auto_menu", -1),
    (assign, "$capturer_party", "$g_encountered_party"),
    (jump_to_menu, "mnu_captivity_rescue_lord_taken_prisoner"),
    (finish_mission),
  ]],

  # dlga_lord_talk:lord_ask_pardon_after_oath_renounced
  [anyone|plyr, "lord_talk", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (eq, "$players_oath_renounced_against_kingdom", "$g_talk_troop_faction"),
    (str_store_faction_name, s4, "$g_talk_troop_faction"),
  ], "{s66}, I wish to restore my old oath to {s4}.", "lord_ask_pardon_after_oath_renounced", [
  ]],

  # dlga_lord_ask_pardon_after_oath_renounced:lord_pretalk
  [anyone, "lord_ask_pardon_after_oath_renounced", [
    (faction_get_slot, ":leader", "$g_talk_troop_faction", slot_faction_leader),
    (neg|eq, ":leader", "$g_talk_troop"),
    (str_store_troop_name, s4, ":leader"),
  ], "That is too great a matter for me to decide, {playername}. You should seek out {s4}. Such clemency is his alone to grant or deny.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon_after_oath_renounced:lord_ask_pardon_terms
  [anyone, "lord_ask_pardon_after_oath_renounced", [
    (assign, ":num_centers_captured_by_player"),
    (try_for_range, ":cur_center", p_town_1, p_village_1),
      (store_faction_of_party, ":cur_center_faction", ":cur_center"),
      (eq, ":cur_center_faction", fac_player_supporters_faction),
      (party_slot_eq, ":cur_center", slot_center_faction_when_oath_renounced, "$g_talk_troop_faction"),
      (val_add, ":num_centers_captured_by_player", 1),
    (try_end),
    (store_mul, ":peace_score", ":num_centers_captured_by_player", 500),
    (store_current_hours, ":cur_hours"),
    (val_sub, ":cur_hours", "$players_oath_renounced_begin_time"),
    (val_add, ":peace_score", ":cur_hours"),
    (try_begin),
      (gt, ":peace_score", 800),
      (assign, ":given_center", -1),
      (try_begin),
        (gt, ":peace_score", 1500),
        (try_begin),
          (eq, "$players_oath_renounced_given_center", 0),
          (store_random_in_range, ":given_center", 0, ":num_centers_captured_by_player"),
        (try_end),
      (else_try),
        (assign, "$players_oath_renounced_given_center", 0),
      (try_end),
      (assign, ":num_centers_written", 0),
      (try_for_range, ":cur_center", p_town_1, p_village_1),
        (store_faction_of_party, ":cur_center_faction", ":cur_center"),
        (eq, ":cur_center_faction", fac_player_supporters_faction),
        (party_slot_eq, ":cur_center", slot_center_faction_when_oath_renounced, "$g_talk_troop_faction"),
        (try_begin),
          (eq, ":given_center", 0),
          (assign, "$players_oath_renounced_given_center", ":cur_center"),
        (else_try),
          (neg|eq, "$players_oath_renounced_given_center", ":cur_center"),
          (try_begin),
            (eq, ":num_centers_written", 0),
            (str_store_party_name, s17, ":cur_center"),
          (else_try),
            (eq, ":num_centers_written", 1),
            (str_store_party_name, s16, ":cur_center"),
            (str_store_string, s17, "@{s16} and {s17}"),
          (else_try),
            (str_store_party_name, s16, ":cur_center"),
            (str_store_string, s17, "@{s16}, {s17}"),
          (try_end),
          (val_add, ":num_centers_written", 1),
        (try_end),
        (val_sub, ":given_center", 1),
      (try_end),
      (try_begin),
        (eq, ":num_centers_written", 0),
        (str_store_string, s11, "@Very well, I will accept you back into my ranks, if you're ready to swear your solemn oath once more."),
        (assign, "$players_oath_renounced_terms_state", 1),
      (else_try),
        (str_store_string, s11, "@A pardon will only be possible if you are willing to cede {s17} to me. Do you agree my terms?"),
        (assign, "$players_oath_renounced_terms_state", 2),
      (try_end),
    (else_try),
      (str_store_string, s11, "@No. There is no chance of peace between us, I am not interested."),
      (assign, "$players_oath_renounced_terms_state", 0),
    (try_end),
  ], "{s11}.", "lord_ask_pardon_terms", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_pretalk
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 0),
  ], "As you like, {s65}. I will accept your judgment.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_pretalk.1
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 0),
  ], "A shame, {s65}. A shame.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_pretalk.2
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 0),
  ], "Very well, go and die without me.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_ask_pardon_after_renounce_peace
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 1),
  ], "Aye, I am ready.", "lord_ask_pardon_after_renounce_peace", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_ask_pardon_terms_rejected
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 1),
  ], "On second thought, no. I don't wish to be in your service again.", "lord_ask_pardon_terms_rejected", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_ask_pardon_after_renounce_peace.1
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 2),
  ], "Aye, I agree to those terms.", "lord_ask_pardon_after_renounce_peace", [
  ]],

  # dlga_lord_ask_pardon_terms:lord_ask_pardon_terms_rejected.1
  [anyone|plyr, "lord_ask_pardon_terms", [
    (eq, "$players_oath_renounced_terms_state", 2),
  ], "That is too high a price, {s65}. I must decline.", "lord_ask_pardon_terms_rejected", [
  ]],

  # dlga_lord_ask_pardon_after_renounce_peace:lord_pretalk
  [anyone, "lord_ask_pardon_after_renounce_peace", [
  ], "Excellent. Though you strayed from us, {playername}, it gladdens all our hearts that you have found your way back to the right path. I hereby restore your homage to me. Rise once more as an honoured {man/warrior} in my service.", "lord_pretalk", [
    (try_for_range, ":cur_center", p_town_1, p_village_1),
      (store_faction_of_party, ":cur_center_faction", ":cur_center"),
      (eq, ":cur_center_faction", fac_player_supporters_faction),
      (party_slot_eq, ":cur_center", slot_center_faction_when_oath_renounced, "$g_talk_troop_faction"),
      (neg|eq, ":cur_center", "$players_oath_renounced_given_center"),
      (call_script, "script_give_center_to_faction", ":cur_center", "$g_talk_troop_faction"),
    (try_end),
    (call_script, "script_player_join_faction", "$g_talk_troop_faction"),
    (assign, "$player_has_homage", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
  ]],

  # dlga_lord_ask_pardon_terms_rejected:close_window
  [anyone, "lord_ask_pardon_terms_rejected", [
  ], "Then get out of my sight, traitor! Begone with you, and do not come back!", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -5),
  ]],

  # dlga_lord_talk:lord_ask_pardon
  [anyone|plyr, "lord_talk", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (neg|ge, "$g_talk_troop_faction_relation", 0),
    (this_or_next|eq, "$players_kingdom", 0),
    (eq, "$players_kingdom", fac_player_supporters_faction),
    (neg|eq, "$players_oath_renounced_against_kingdom", "$g_talk_troop_faction"),
    (assign, ":tmp_val", 1),
    (try_begin),
      (gt, "$supported_pretender", 0),
      (eq, "$supported_pretender_old_faction", "$g_talk_troop_faction"),
      (assign, ":tmp_val", 0),
    (try_end),
    (eq, ":tmp_val", 1),
    (str_store_faction_name, s4, "$g_talk_troop_faction"),
  ], "I wish to make peace with {s4}.", "lord_ask_pardon", [
  ]],

  # dlga_lord_ask_pardon:lord_pretalk
  [anyone, "lord_ask_pardon", [
    (neg|ge, "$g_talk_troop_relation", -10),
  ], "Do you indeed, {playername}? Then go and trip on your sword. Give us all peace.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon:lord_pretalk.1
  [anyone, "lord_ask_pardon", [
    (assign, ":has_center", 0),
    (try_for_range, ":cur_center", p_town_1, p_salt_mine),
      (store_faction_of_party, ":cur_center_faction", ":cur_center"),
      (eq, ":cur_center_faction", fac_player_supporters_faction),
      (assign, ":has_center", 1),
    (try_end),
    (eq, ":has_center", 1),
  ], "{playername}, you are a {lord/lady} without a master, holding lands in your name, without having allegience to any kingdom. As long as that continues, no king in Calradia would accept a lasting peace with you.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_pardon:lord_ask_pardon_2
  [anyone, "lord_ask_pardon", [
    (store_sub, ":diff_val", 4, "$g_talk_troop_faction_relation"),
    (val_mul, ":diff_val", ":diff_val"),
    (store_mul, reg16, ":diff_val", 10),
  ], "Hmm. I could use my considerable influence to arrange a pardon for you, {playername}, but there are some who see you as an enemy and will not be satisfied unless you pay tribute. All in all, you'd need to bring no less than {reg16} denars to make any friends in {s4}.", "lord_ask_pardon_2", [
  ]],

  # dlga_lord_ask_pardon_2:lord_ask_pardon_tribue_accept
  [anyone|plyr, "lord_ask_pardon_2", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", reg16),
  ], "I have the money here. {reg16} denars.", "lord_ask_pardon_tribue_accept", [
  ]],

  # dlga_lord_ask_pardon_2:lord_ask_pardon_tribue_deny
  [anyone|plyr, "lord_ask_pardon_2", [
  ], "I fear I cannot pay that much.", "lord_ask_pardon_tribue_deny", [
  ]],

  # dlga_lord_ask_pardon_tribue_accept:close_window
  [anyone, "lord_ask_pardon_tribue_accept", [
  ], "Excellent, {playername}. I'll use the coin to smooth the feathers of those that can oppose your pardon, and I'm sure that word will soon spread that you are no longer an enemy of {s4}.", "close_window", [
    (troop_remove_gold, trp_player, reg16),
    (try_begin),
      (eq, "$players_kingdom", 0),
      (call_script, "script_set_player_relation_with_faction", "$g_talk_troop_faction", 0),
    (else_try),
      (call_script, "script_diplomacy_start_peace_between_kingdoms", "$g_talk_troop_faction", "$players_kingdom"),
    (try_end),
    (assign, "$g_leave_town_outside", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_pardon_tribue_deny:lord_pretalk
  [anyone, "lord_ask_pardon_tribue_deny", [
  ], "Then there's nothing I can do for you, {playername}. No silver, no pardon.", "lord_pretalk", [
  ]],

  # dlga_lord_talk:lord_convince_evil1a
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_1_lord),
    (neg|eq, "$afactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (neg|player_has_item, "itm_manticore"),
    (neg|troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "A great Evil has come upon us! You must put aside these feudal disputes for the sake of all!", "lord_convince_evil1a", [
  ]],

  # dlga_lord_convince_evil1a:close_window
  [anyone, "lord_convince_evil1a", [
  ], "Superstition and nonsense! I have heard strange things of late, but where is the proof? You do little to convince me, {playername}...", "close_window", [
  ]],

  # dlga_lord_talk:lord_convince_evil1
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_1_lord),
    (neg|eq, "$afactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (this_or_next|player_has_item, "itm_manticore"),
    (troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "I have come to ask you to put aside these feudal disputes for the sake of all! You can see the proof of looming Evil before you! Behold the Manticore!", "lord_convince_evil1", [
    (assign, "$afactiongold", 1),
  ]],

  # dlga_lord_talk:lord_convince_evil1a
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_2_lord),
    (neg|eq, "$bfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (neg|player_has_item, "itm_manticore"),
    (neg|troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "A great Evil has come upon us! You must put aside these feudal disputes for the sake of all!", "lord_convince_evil1a", [
  ]],

  # dlga_lord_convince_evil1a:close_window
  [anyone, "lord_convince_evil1a", [
  ], "Superstition and nonsense! I have heard strange things of late, but where is the proof? You do little to convince me, {playername}...", "close_window", [
  ]],

  # dlga_lord_talk:lord_convince_evil1
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_2_lord),
    (neg|eq, "$bfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (this_or_next|player_has_item, "itm_manticore"),
    (troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "I have come to ask you to put aside these feudal disputes for the sake of all! You can see the proof of looming Evil before you! Behold the Manticore!", "lord_convince_evil1", [
    (assign, "$bfactiongold", 1),
  ]],

  # dlga_lord_talk:lord_convince_evil1a
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_3_lord),
    (neg|eq, "$cfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (neg|player_has_item, "itm_manticore"),
    (neg|troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "A great Evil has come upon us! You must put aside these feudal disputes for the sake of all!", "lord_convince_evil1a", [
  ]],

  # dlga_lord_convince_evil1a:close_window
  [anyone, "lord_convince_evil1a", [
  ], "Superstition and nonsense! I have heard strange things of late, but where is the proof? You do little to convince me, {playername}...", "close_window", [
  ]],

  # dlga_lord_talk:lord_convince_evil1
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_3_lord),
    (neg|eq, "$cfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (this_or_next|player_has_item, "itm_manticore"),
    (troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "I have come to ask you to put aside these feudal disputes for the sake of all! You can see the proof of looming Evil before you! Behold the Manticore!", "lord_convince_evil1", [
    (assign, "$cfactiongold", 1),
  ]],

  # dlga_lord_talk:lord_convince_evil1a
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_4_lord),
    (neg|eq, "$dfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (neg|player_has_item, "itm_manticore"),
    (neg|troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "A great Evil has come upon us! You must put aside these feudal disputes for the sake of all!", "lord_convince_evil1a", [
  ]],

  # dlga_lord_convince_evil1a:close_window
  [anyone, "lord_convince_evil1a", [
  ], "Superstition and nonsense! I have heard strange things of late, but where is the proof? You do little to convince me, {playername}...", "close_window", [
  ]],

  # dlga_lord_talk:lord_convince_evil1
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_4_lord),
    (neg|eq, "$dfactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (this_or_next|player_has_item, "itm_manticore"),
    (troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "I have come to ask you to put aside these feudal disputes for the sake of all! You can see the proof of looming Evil before you! Behold the Manticore!", "lord_convince_evil1", [
    (assign, "$dfactiongold", 1),
  ]],

  # dlga_lord_talk:lord_convince_evil1a
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_5_lord),
    (neg|eq, "$efactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (neg|player_has_item, "itm_manticore"),
    (neg|troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "A great Evil has come upon us! You must put aside these feudal disputes for the sake of all!", "lord_convince_evil1a", [
  ]],

  # dlga_lord_convince_evil1a:close_window
  [anyone, "lord_convince_evil1a", [
  ], "Superstition and nonsense! I have heard strange things of late, but where is the proof? You do little to convince me, {playername}...", "close_window", [
  ]],

  # dlga_lord_talk:lord_convince_evil1
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop", trp_kingdom_5_lord),
    (neg|eq, "$efactiongold", 1),
    (eq, "$tesla", 2),
    (player_has_item, "itm_book_tesla"),
    (this_or_next|player_has_item, "itm_manticore"),
    (troop_has_item_equipped, "trp_player", "itm_manticore"),
  ], "I have come to ask you to put aside these feudal disputes for the sake of all! You can see the proof of looming Evil before you! Behold the Manticore!", "lord_convince_evil1", [
    (assign, "$efactiongold", 1),
  ]],

  # dlga_lord_convince_evil1:lord_convince_evil2
  [anyone, "lord_convince_evil1", [
  ], "Dear gods! What manner of creature... I think I'm going to be ill! Alas! I must confess I have heard tell of other strange stirrings throughout Calradia... living men ride the land on unliving steeds... demons and the shambling dead. So it is true! Then we have no choice... I will send my messengers with tidings of peace to the other kingdoms at once! Perhaps it is not too late...", "lord_convince_evil2", [
    (store_troop_faction, ":faction_no", "$g_talk_troop"),
    (call_script, "script_diplomacy_start_peace_between_kingdoms", ":faction_no", "fac_kingdom_1", 1),
    (call_script, "script_diplomacy_start_peace_between_kingdoms", ":faction_no", "fac_kingdom_2", 1),
    (call_script, "script_diplomacy_start_peace_between_kingdoms", ":faction_no", "fac_kingdom_3", 1),
    (call_script, "script_diplomacy_start_peace_between_kingdoms", ":faction_no", "fac_kingdom_4", 1),
    (call_script, "script_diplomacy_start_peace_between_kingdoms", ":faction_no", "fac_kingdom_5", 1),
  ]],

  # dlga_lord_convince_evil2:lord_convince_evil3
  [anyone|plyr, "lord_convince_evil2", [
  ], "Good! You must also tell your people about the oncoming horror. All must take up arms in this war... rally the people against Evil!", "lord_convince_evil3", [
  ]],

  # dlga_lord_convince_evil3:lord_convince_evil4
  [anyone, "lord_convince_evil3", [
  ], "Yes, of course... I have sent my heralds to make the announcement. But what can we do? We have no great power...", "lord_convince_evil4", [
    (store_troop_faction, ":faction_no", "$g_talk_troop"),
    (call_script, "script_diplomacy_start_war_between_kingdoms", "fac_kingdom_6", ":faction_no", 1),
  ]],

  # dlga_lord_convince_evil4:lord_convince_evil5
  [anyone|plyr, "lord_convince_evil4", [
  ], "Until now... this book holds the plans for The Fist of the Gods - a new weapon that even Evil has not conceived of! We will fortify your cities and castles...", "lord_convince_evil5", [
  ]],

  # dlga_lord_convince_evil5:lord_convince_evil6
  [anyone, "lord_convince_evil5", [
  ], "A new weapon? Excellent! The treasury is at your disposal - do what you must!", "lord_convince_evil6", [
  ]],

  # dlga_lord_convince_evil6:lord_convince_evil7
  [anyone|plyr, "lord_convince_evil6", [
  ], "It is already being done, as we speak. Forgive me, but I could not allow for you to say no... greater things are at stake here, and there is little time to prepare. I will repair the hole in the wall of your treasury before I leave...", "lord_convince_evil7", [
    (store_troop_faction, ":faction_no", "$g_talk_troop"),
    (try_for_range, ":i_loop", centers_begin, centers_end),
      (store_faction_of_party, ":faction_no_2", ":i_loop"),
      (eq, ":faction_no_2", ":faction_no"),
      (party_add_members, ":i_loop", "trp_fistofthegods", 4),
    (try_end),
  ]],

  # dlga_lord_convince_evil7:close_window
  [anyone, "lord_convince_evil7", [
  ], "Such cheek! Such gall! Yet I am greatly in your debt. Take this, and the blessings of the kingdom. You may have saved us all... now please... take that thing to the stable! It's looking at me...", "close_window", [
    (store_troop_faction, ":faction_no", "$g_talk_troop"),
    (store_relation, ":relation", "fac_player_supporters_faction", ":faction_no"),
    (val_add, ":relation", 100),
    (set_relation, "fac_player_supporters_faction", ":faction_no", ":relation"),
    (troop_add_gold, trp_player, 20000),
    (change_screen_map),
  ]],

  # dlga_lord_talk:lord_active_mission_1
  [anyone|plyr, "lord_talk", [
    (store_partner_quest, ":partner_quest"),
    (ge, ":partner_quest", 0),
  ], "About the task you gave me...", "lord_active_mission_1", [
  ]],

  # dlga_lord_talk:lord_pay_mercenary
  [anyone|plyr, "lord_talk", [
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (eq, "$players_kingdom", "$g_talk_troop_faction"),
    (eq, "$player_has_homage", 0),
    (gt, "$mercenary_service_accumulated_pay", 0),
  ], "{s67}, I humbly request the weekly payment for my service.", "lord_pay_mercenary", [
  ]],

  # dlga_lord_pay_mercenary:lord_pay_mercenary_2
  [anyone, "lord_pay_mercenary", [
    (assign, reg8, "$mercenary_service_accumulated_pay"),
  ], "Hmm, let me see... According to my ledgers, we owe you {reg8} denars for your work. Here you are.", "lord_pay_mercenary_2", [
    (troop_add_gold, trp_player, "$mercenary_service_accumulated_pay"),
    (assign, "$mercenary_service_accumulated_pay", 0),
  ]],

  # dlga_lord_pay_mercenary_2:lord_pretalk
  [anyone|plyr, "lord_pay_mercenary_2", [
  ], "Thank you, sir.", "lord_pretalk", [
  ]],

  # dlga_lord_talk:lord_request_mission_ask
  [anyone|plyr, "lord_talk", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (ge, "$g_talk_troop_faction_relation", 0),
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
  ], "Do you have any tasks for me?", "lord_request_mission_ask", [
  ]],

  # dlga_lord_talk:lord_ask_enter_service
  [anyone|plyr, "lord_talk", [
    (neg|gt, "$talk_context", 2),
    (ge, "$g_talk_troop_faction_relation", 0),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (neg|eq, "$players_kingdom", "$g_talk_troop_faction"),
    (store_partner_quest, ":partner_quest"),
    (neg|eq, ":partner_quest", 38),
  ], "{s66}, I have come to offer you my sword in vassalage!", "lord_ask_enter_service", [
  ]],

  # dlga_lord_talk:lord_ask_enter_service.1
  [anyone|plyr, "lord_talk", [
    (neg|gt, "$talk_context", 2),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (eq, "$players_kingdom", "$g_talk_troop_faction"),
    (eq, "$player_has_homage", 0),
    (store_partner_quest, ":partner_quest"),
    (neg|eq, ":partner_quest", 38),
  ], "{s66}, I wish to become your sworn {man/woman} and fight for your honour.", "lord_ask_enter_service", [
  ]],

  # dlga_lord_talk:lord_ask_leave_service
  [anyone|plyr, "lord_talk", [
    (neg|gt, "$talk_context", 2),
    (ge, "$g_talk_troop_faction_relation", 0),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (eq, "$players_kingdom", "$g_talk_troop_faction"),
    (eq, "$player_has_homage", 1),
  ], "{s66}, I wish to be released from my oath to you.", "lord_ask_leave_service", [
  ]],

  # dlga_lord_talk:lord_talk_preoffer
  [anyone|plyr, "lord_talk", [
    (eq, 1, 0),
    (neg|gt, "$talk_context", 2),
    (ge, "$g_talk_troop_faction_relation", 0),
  ], "I have an offer for you.", "lord_talk_preoffer", [
  ]],

  # dlga_lord_talk:lord_give_troops
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop_faction", 14),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "I want to give some troops to you.", "lord_give_troops", [
  ]],

  # dlga_lord_give_troops:lord_pretalk
  [anyone, "lord_give_troops", [
  ], "Well, I could use some good soldiers. Thank you.", "lord_pretalk", [
    (change_screen_give_members),
  ]],

  # dlga_lord_talk:lord_give_order_ask
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop_faction", "$players_kingdom"),
    (faction_slot_eq, "$players_kingdom", slot_faction_marshall, 0),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "I have a new task for you.", "lord_give_order_ask", [
  ]],

  # dlga_lord_give_order_ask:lord_give_order
  [anyone, "lord_give_order_ask", [
  ], "Yes?", "lord_give_order", [
  ]],

  # dlga_lord_give_order:lord_give_order_answer
  [anyone|plyr, "lord_give_order", [
  ], "Follow me.", "lord_give_order_answer", [
    (assign, "$temp", 11),
    (assign, "$temp_2", 0),
  ]],

  # dlga_lord_give_order:lord_give_order_details_ask
  [anyone|plyr, "lord_give_order", [
  ], "Go to...", "lord_give_order_details_ask", [
    (assign, "$temp", 7),
  ]],

  # dlga_lord_give_order:lord_give_order_details_ask.1
  [anyone|plyr, "lord_give_order", [
  ], "Raid around the village of...", "lord_give_order_details_ask", [
    (assign, "$temp", 5),
  ]],

  # dlga_lord_give_order:lord_give_order_details_ask.2
  [anyone|plyr, "lord_give_order", [
  ], "Patrol around...", "lord_give_order_details_ask", [
    (assign, "$temp", 4),
  ]],

  # dlga_lord_give_order:lord_give_order_stop
  [anyone|plyr, "lord_give_order", [
    (neg|troop_slot_eq, "$g_talk_troop", slot_troop_player_order_state, -1),
  ], "I won't need you for some time. You are free to do as you like.", "lord_give_order_stop", [
  ]],

  # dlga_lord_give_order:lord_pretalk
  [anyone|plyr, "lord_give_order", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_give_order_details_ask:lord_give_order_details
  [anyone, "lord_give_order_details_ask", [
  ], "Where?", "lord_give_order_details", [
  ]],

  # dlga_lord_give_order_details:lord_give_order_answer
  [anyone|plyr|repeat_for_parties, "lord_give_order_details", [
    (store_repeat_object, ":party_no"),
    (store_faction_of_party, ":party_faction", ":party_no"),
    (store_relation, ":relation", ":party_faction", "$players_kingdom"),
    (assign, ":continue", 0),
    (try_begin),
      (eq, "$temp", spai_holding_center),
      (try_begin),
        (this_or_next|party_slot_eq, ":party_no", slot_party_type, spt_castle),
        (party_slot_eq, ":party_no", slot_party_type, spt_town),
        (eq, ":party_faction", "$players_kingdom"),
        (assign, ":continue", 1),
      (try_end),
    (else_try),
      (eq, "$temp", spai_raiding_around_center),
      (try_begin),
        (party_slot_eq, ":party_no", slot_party_type, spt_village),
        (neg|ge, ":relation", 0),
        (assign, ":continue", 1),
      (try_end),
    (else_try),
      (eq, "$temp", spai_patrolling_around_center),
      (try_begin),
        (eq, ":party_faction", "$players_kingdom"),
        (is_between, ":party_no", p_town_1, p_salt_mine),
        (assign, ":continue", 1),
      (try_end),
    (try_end),
    (eq, ":continue", 1),
    (neg|eq, ":party_no", "$g_encountered_party"),
    (str_store_party_name, s1, ":party_no"),
  ], "{s1}", "lord_give_order_answer", [
    (store_repeat_object, "$temp_2"),
  ]],

  # dlga_lord_give_order_details:lord_pretalk
  [anyone|plyr, "lord_give_order_details", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_give_order_stop:lord_pretalk
  [anyone, "lord_give_order_stop", [
  ], "All right. I will do that.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_state, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_object, -1),
    (troop_get_slot, ":party_no", "$g_talk_troop", slot_troop_leaded_party),
    (try_begin),
      (gt, ":party_no", 0),
      (call_script, "script_party_set_ai_state", ":party_no", -1, -1),
      (party_set_slot, ":party_no", slot_party_commander_party, -1),
    (try_end),
  ]],

  # dlga_lord_give_order_answer:lord_pretalk
  [anyone, "lord_give_order_answer", [
    (assign, ":continue", 0),
    (try_begin),
      (troop_slot_ge, "$g_talk_troop", slot_troop_readiness_to_follow_orders, 60),
      (assign, ":continue", 1),
    (else_try),
      (troop_slot_ge, "$g_talk_troop", slot_troop_readiness_to_follow_orders, 10),
      (neg|troop_slot_eq, "$g_talk_troop", slot_troop_player_order_state, -1),
      (assign, ":continue", 1),
    (try_end),
    (troop_get_slot, ":party_no", "$g_talk_troop", slot_troop_leaded_party),
    (this_or_next|neg|gt, ":party_no", 0),
    (eq, ":continue", 0),
  ], "I am sorry. I need to attend my own business at the moment.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_state, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_object, -1),
  ]],

  # dlga_lord_give_order_answer:lord_give_order_answer_2
  [anyone|auto_proceed, "lord_give_order_answer", [
  ], ".", "lord_give_order_answer_2", [
    (troop_get_slot, ":party_no", "$g_talk_troop", slot_troop_leaded_party),
    (call_script, "script_party_set_ai_state", ":party_no", "$temp", "$temp_2"),
    (try_begin),
      (eq, "$temp", spai_accompanying_army),
      (party_set_slot, ":party_no", slot_party_commander_party, "$temp_2"),
    (else_try),
      (party_set_slot, ":party_no", slot_party_commander_party, -1),
    (try_end),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_state, "$temp"),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_object, "$temp_2"),
    (call_script, "script_recalculate_ai_for_troop", "$g_talk_troop"),
  ]],

  # dlga_lord_give_order_answer_2:close_window
  [anyone, "lord_give_order_answer_2", [
    (troop_get_slot, ":party_no", "$g_talk_troop", slot_troop_leaded_party),
    (party_slot_eq, ":party_no", slot_party_ai_state, "$temp"),
    (party_slot_eq, ":party_no", slot_party_ai_object, "$temp_2"),
    (assign, "$g_leave_encounter", 1),
  ], "I will do that.", "close_window", [
  ]],

  # dlga_lord_give_order_answer_2:lord_pretalk
  [anyone, "lord_give_order_answer_2", [
  ], "I am sorry, it is not possible for me to do that.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_state, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_player_order_object, -1),
  ]],

  # dlga_lord_talk:lord_give_order_call_to_arms_verify
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop_faction", "$players_kingdom"),
    (faction_slot_eq, "$players_kingdom", slot_faction_marshall, 0),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (faction_slot_eq, "$players_kingdom", slot_faction_ai_state, sfai_default),
  ], "I want to start a new campaign. Let us assemble the army here.", "lord_give_order_call_to_arms_verify", [
  ]],

  # dlga_lord_give_order_call_to_arms_verify:lord_give_order_call_to_arms_verify_2
  [anyone, "lord_give_order_call_to_arms_verify", [
  ], "You wish to summon all lords for a new campaign?", "lord_give_order_call_to_arms_verify_2", [
  ]],

  # dlga_lord_give_order_call_to_arms_verify_2:lord_give_order_call_to_arms
  [anyone|plyr, "lord_give_order_call_to_arms_verify_2", [
  ], "Yes. We must gather all our forces before we march on the enemy.", "lord_give_order_call_to_arms", [
  ]],

  # dlga_lord_give_order_call_to_arms_verify_2:lord_pretalk
  [anyone|plyr, "lord_give_order_call_to_arms_verify_2", [
  ], "On second thought, it won't be necessary to summon everyone.", "lord_pretalk", [
  ]],

  # dlga_lord_give_order_call_to_arms:lord_pretalk
  [anyone, "lord_give_order_call_to_arms", [
  ], "All right then. I will send messengers and tell everyone to come here.", "lord_pretalk", [
    (faction_set_slot, "$players_kingdom", slot_faction_ai_state, 1),
    (assign, "$g_recalculate_ais", 1),
  ]],

  # dlga_lord_talk:lord_give_order_disband_army_verify
  [anyone|plyr, "lord_talk", [
    (eq, "$g_talk_troop_faction", "$players_kingdom"),
    (faction_slot_eq, "$players_kingdom", slot_faction_marshall, 0),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (neg|faction_slot_eq, "$players_kingdom", slot_faction_ai_state, sfai_default),
  ], "I want to end the campaign and let everyone return home.", "lord_give_order_disband_army_verify", [
  ]],

  # dlga_lord_give_order_disband_army_verify:lord_give_order_disband_army_2
  [anyone, "lord_give_order_disband_army_verify", [
  ], "You want to end the current campaign and release all lords from duty?", "lord_give_order_disband_army_2", [
  ]],

  # dlga_lord_give_order_disband_army_2:lord_give_order_disband_army
  [anyone|plyr, "lord_give_order_disband_army_2", [
  ], "Yes. We no longer need all our forces here.", "lord_give_order_disband_army", [
  ]],

  # dlga_lord_give_order_disband_army_2:lord_pretalk
  [anyone|plyr, "lord_give_order_disband_army_2", [
  ], "On second thought, it will be better to stay together for now.", "lord_pretalk", [
  ]],

  # dlga_lord_give_order_disband_army:lord_pretalk
  [anyone, "lord_give_order_disband_army", [
  ], "All right. I will let everyone know that they are released from duty.", "lord_pretalk", [
    (faction_set_slot, "$players_kingdom", slot_faction_ai_state, sfai_default),
    (try_for_range, ":cur_troop", trp_npc1, trp_knight_1_1_wife),
      (troop_get_slot, ":party_no", ":cur_troop", slot_troop_leaded_party),
      (gt, ":party_no", 0),
      (party_slot_eq, ":party_no", slot_party_commander_party, 0),
      (call_script, "script_party_set_ai_state", ":party_no", -1, -1),
      (party_set_slot, ":party_no", slot_party_commander_party, -1),
    (try_end),
    (assign, "$g_recalculate_ais", 1),
  ]],

  # dlga_lord_talk:lord_talk_ask_something
  [anyone|plyr, "lord_talk", [
    (ge, "$g_talk_troop_faction_relation", 0),
  ], "I wish to ask you something.", "lord_talk_ask_something", [
  ]],

  # dlga_lord_talk_ask_something:lord_talk_ask_something_2
  [anyone, "lord_talk_ask_something", [
  ], "Aye? What is it?", "lord_talk_ask_something_2", [
  ]],

  # dlga_lord_talk_ask_something_2:lord_talk_ask_location
  [anyone|plyr, "lord_talk_ask_something_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "I want to know the location of someone.", "lord_talk_ask_location", [
  ]],

  # dlga_lord_talk_ask_something_2:lord_tell_objective
  [anyone|plyr, "lord_talk_ask_something_2", [
  ], "What are you and your men doing?", "lord_tell_objective", [
  ]],

  # dlga_lord_talk_ask_something_2:lord_talk_ask_about_war
  [anyone|plyr, "lord_talk_ask_something_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "How goes the war?", "lord_talk_ask_about_war", [
  ]],

  # dlga_lord_talk_ask_something_2:lord_pretalk
  [anyone|plyr, "lord_talk_ask_something_2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_talk_ask_location:lord_talk_ask_location_2
  [anyone, "lord_talk_ask_location", [
  ], "Very well, I may or may not have an answer for you. About whom do you wish to hear?", "lord_talk_ask_location_2", [
  ]],

  # dlga_lord_talk_ask_location_2:lord_talk_ask_location_3
  [anyone|plyr|repeat_for_troops, "lord_talk_ask_location_2", [
    (store_repeat_object, ":repeat_object"),
    (neg|eq, "$g_talk_troop", ":repeat_object"),
    (is_between, ":repeat_object", heroes_begin, heroes_end),
    (this_or_next|troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_lady),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, "$g_encountered_party_faction", ":faction_no"),
    (str_store_troop_name, s1, ":repeat_object"),
  ], "{s1}", "lord_talk_ask_location_3", [
    (store_repeat_object, "$hero_requested_to_learn_location"),
  ]],

  # dlga_lord_talk_ask_location_2:lord_pretalk
  [anyone|plyr, "lord_talk_ask_location_2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_talk_ask_location_3:lord_pretalk
  [anyone, "lord_talk_ask_location_3", [
    (call_script, "script_update_troop_location_notes", "$hero_requested_to_learn_location", 1),
    (call_script, "script_get_information_about_troops_position", "$hero_requested_to_learn_location", 0),
  ], "{s1}", "lord_pretalk", [
  ]],

  # dlga_lord_talk_ask_about_war:lord_talk_ask_about_war_2
  [anyone, "lord_talk_ask_about_war", [
  ], "{s12}", "lord_talk_ask_about_war_2", [
    (assign, ":num_enemies", 0),
    (try_for_range_backwards, ":cur_faction", kingdoms_begin, kingdoms_end),
      (faction_slot_eq, ":cur_faction", slot_faction_state, sfs_active),
      (store_relation, ":cur_relation", ":cur_faction", "$g_talk_troop_faction"),
      (neg|ge, ":cur_relation", 0),
      (try_begin),
        (eq, ":num_enemies", 0),
        (str_store_faction_name_link, s12, ":cur_faction"),
      (else_try),
        (eq, ":num_enemies", 1),
        (str_store_faction_name_link, s11, ":cur_faction"),
        (str_store_string, s12, "@{s11} and {s12}"),
      (else_try),
        (str_store_faction_name_link, s11, ":cur_faction"),
        (str_store_string, s12, "@{s11}, {s12}"),
      (try_end),
      (val_add, ":num_enemies", 1),
    (try_end),
    (try_begin),
      (eq, ":num_enemies", 0),
      (str_store_string, s12, "@We are not at war with anyone."),
    (else_try),
      (str_store_string, s12, "@We are at war with {s12}."),
    (try_end),
  ]],

  # dlga_lord_talk_ask_about_war_2:lord_talk_ask_about_war_details
  [anyone|plyr|repeat_for_factions, "lord_talk_ask_about_war_2", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", 14, 21),
    (faction_slot_eq, ":repeat_object", slot_faction_state, sfs_active),
    (store_relation, ":relation", ":repeat_object", "$g_talk_troop_faction"),
    (neg|ge, ":relation", 0),
    (str_store_faction_name, s1, ":repeat_object"),
  ], "Tell me more about the war with {s1}.", "lord_talk_ask_about_war_details", [
    (store_repeat_object, "$faction_requested_to_learn_more_details_about_the_war_against"),
  ]],

  # dlga_lord_talk_ask_about_war_2:lord_pretalk
  [anyone|plyr, "lord_talk_ask_about_war_2", [
  ], "That's all I wanted to know. Thank you.", "lord_pretalk", [
  ]],

  # dlga_lord_talk_ask_about_war_details:lord_talk_ask_about_war_2
  [anyone, "lord_talk_ask_about_war_details", [
  ], "We have {reg5?{reg5}:no} {reg3?armies:army} and they have {reg6?{reg6}:none}. Overall, {s9}.", "lord_talk_ask_about_war_2", [
    (call_script, "script_faction_get_number_of_armies", "$g_encountered_party_faction"),
    (assign, reg5, reg0),
    (assign, reg3, 1),
    (try_begin),
      (eq, reg5, 1),
      (assign, reg3, 0),
    (try_end),
    (call_script, "script_faction_get_number_of_armies", "$faction_requested_to_learn_more_details_about_the_war_against"),
    (assign, reg6, reg0),
    (assign, reg4, 1),
    (try_begin),
      (eq, reg6, 1),
      (assign, reg4, 0),
    (try_end),
    (store_div, ":our_str", reg5, 2),
    (store_div, ":enemy_str", reg6, 2),
    (store_sub, ":advantage", ":our_str", ":enemy_str"),
    (val_clamp, ":advantage", -4, 5),
    (val_add, ":advantage", 4),
    (store_add, ":adv_str", "str_war_report_minus_4", ":advantage"),
    (str_store_string, s9, ":adv_str"),
  ]],

  # dlga_lord_talk:party_encounter_lord_hostile_ultimatum_surrender
  [anyone|plyr, "lord_talk", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|ge, "$g_encountered_party_relation", 0),
    (str_store_troop_name, s4, "$g_talk_troop"),
  ], "I say this only once, {s4}! Surrender or die!", "party_encounter_lord_hostile_ultimatum_surrender", [
  ]],

  # dlga_party_encounter_lord_hostile_ultimatum_surrender:close_window
  [anyone, "party_encounter_lord_hostile_ultimatum_surrender", [
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_challenged_default"),
    (call_script, "script_make_kingdom_hostile_to_player", "$g_encountered_party_faction", -3),
    (try_begin),
      (gt, "$g_talk_troop_relation", -10),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (try_end),
    (assign, "$encountered_party_hostile", 1),
  ]],

  # dlga_lord_talk:lord_predemand
  [anyone|plyr, "lord_talk", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|eq, "$g_encountered_party_faction", "$players_kingdom"),
    (ge, "$g_encountered_party_relation", 0),
  ], "I'm here to deliver you my demands!", "lord_predemand", [
  ]],

  # dlga_lord_predemand:lord_demand
  [anyone, "lord_predemand", [
  ], "Eh? What do you want?", "lord_demand", [
  ]],

  # dlga_lord_demand:lord_ultimatum_surrender
  [anyone|plyr, "lord_demand", [
    (neg|eq, "$g_encountered_party_faction", "$players_kingdom"),
    (ge, "$g_encountered_party_relation", 0),
  ], "I offer you one chance to surrender or die.", "lord_ultimatum_surrender", [
  ]],

  # dlga_lord_ultimatum_surrender:lord_attack_verify
  [anyone, "lord_ultimatum_surrender", [
    (ge, "$g_encountered_party_relation", 0),
  ], "{s43}", "lord_attack_verify", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_unprovoked_attack_default"),
  ]],

  # dlga_lord_attack_verify:lord_attack_verify_cancel
  [anyone|plyr, "lord_attack_verify", [
  ], "Forgive me sir. I don't know what I was thinking.", "lord_attack_verify_cancel", [
  ]],

  # dlga_lord_attack_verify_cancel:close_window
  [anyone, "lord_attack_verify_cancel", [
  ], "Be gone, then.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_attack_verify:lord_attack_verify_commit
  [anyone|plyr, "lord_attack_verify", [
  ], "That is none of your business. Prepare to fight!", "lord_attack_verify_commit", [
  ]],

  # dlga_lord_ultimatum_surrender:lord_attack_verify_b
  [anyone, "lord_ultimatum_surrender", [
  ], "{s43}", "lord_attack_verify_b", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_unnecessary_attack_default"),
    (call_script, "script_make_kingdom_hostile_to_player", "$g_encountered_party_faction", -3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -5),
  ]],

  # dlga_lord_attack_verify_b:lord_attack_verify_cancel
  [anyone|plyr, "lord_attack_verify_b", [
  ], "Forgive me sir. I don't know what I was thinking.", "lord_attack_verify_cancel", [
  ]],

  # dlga_lord_attack_verify_b:lord_attack_verify_commit
  [anyone|plyr, "lord_attack_verify_b", [
  ], "I stand my ground. Prepare to fight!", "lord_attack_verify_commit", [
  ]],

  # dlga_lord_attack_verify_commit:close_window
  [anyone, "lord_attack_verify_commit", [
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_challenged_default"),
    (call_script, "script_make_kingdom_hostile_to_player", "$g_encountered_party_faction", -3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -30),
  ]],

  # dlga_lord_demand:lord_pretalk
  [anyone|plyr, "lord_demand", [
  ], "Forgive me. It's nothing.", "lord_pretalk", [
  ]],

  # dlga_lord_talk:liege_defends_claim_1
  [anyone|plyr, "lord_talk", [
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (troop_slot_eq, "$g_talk_troop", slot_troop_discussed_rebellion, 0),
    (assign, ":pretender", 0),
    (try_for_range, ":possible_pretender", pretenders_begin, pretenders_end),
      (troop_slot_eq, ":possible_pretender", slot_troop_original_faction, "$g_talk_troop_faction"),
      (assign, ":pretender", ":possible_pretender"),
    (try_end),
    (troop_slot_ge, ":pretender", slot_troop_met, 1),
    (str_store_troop_name, s45, ":pretender"),
    (troop_get_type, reg3, ":pretender"),
    (val_mod, reg3, 2),
  ], "I have met in my travels one who calls {reg3?herself:himself} {s45}...", "liege_defends_claim_1", [
  ]],

  # dlga_liege_defends_claim_1:liege_defends_claim_2
  [anyone, "liege_defends_claim_1", [
  ], "Oh really? It is not everyone who dares mention that name in my presence. I am not sure whether to reward your bravery, or punish you for your impudence.", "liege_defends_claim_2", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
  ]],

  # dlga_liege_defends_claim_2:liege_defends_claim_3
  [anyone, "liege_defends_claim_2", [
  ], "Very well. I will indulge your curiosity. But listen closely, because I do not wish to speak of this matter again.", "liege_defends_claim_3", [
  ]],

  # dlga_liege_defends_claim_3:liege_defends_claim_4
  [anyone, "liege_defends_claim_3", [
  ], "{s48}", "liege_defends_claim_4", [
    (store_sub, ":diff_val", "$g_talk_troop_faction", 15),
    (val_add, ":diff_val", "str_swadian_rebellion_monarch_response_1"),
    (str_store_string, s48, ":diff_val"),
  ]],

  # dlga_liege_defends_claim_4:lord_talk
  [anyone, "liege_defends_claim_4", [
  ], "{s48}", "lord_talk", [
    (store_sub, ":diff_val", "$g_talk_troop_faction", 15),
    (val_add, ":diff_val", "str_swadian_rebellion_monarch_response_2"),
    (str_store_string, s48, ":diff_val"),
  ]],

  # dlga_lord_talk:lord_join_rebellion_suggest
  [anyone|plyr, "lord_talk", [
    (gt, "$supported_pretender", 0),
    (eq, "$supported_pretender_old_faction", "$g_talk_troop_faction"),
    (troop_slot_eq, "$g_talk_troop", slot_troop_discussed_rebellion, 0),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (troop_slot_ge, "$g_talk_troop", slot_troop_leaded_party, 1),
    (str_store_troop_name, s12, "$supported_pretender"),
    (str_store_faction_name, s14, "$supported_pretender_old_faction"),
    (faction_get_slot, ":old_faction_lord", "$supported_pretender_old_faction", slot_faction_leader),
    (str_store_troop_name, s15, ":old_faction_lord"),
  ], "{s12} is the rightful ruler of {s14}. Join our cause against the usurper, {s15}!", "lord_join_rebellion_suggest", [
  ]],

  # dlga_lord_talk:lord_join_rebellion_suggest_cheat
  [anyone|plyr, "lord_talk", [
    (eq, "$cheat_mode", 1),
    (gt, "$supported_pretender", 0),
    (eq, "$supported_pretender_old_faction", "$g_talk_troop_faction"),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (troop_slot_ge, "$g_talk_troop", slot_troop_leaded_party, 1),
  ], "CHEAT: Join our cause by force.", "lord_join_rebellion_suggest_cheat", [
  ]],

  # dlga_party_encounter_lord_hostile_attacker_2:lord_join_rebellion_suggest_cheat
  [anyone|plyr, "party_encounter_lord_hostile_attacker_2", [
    (eq, "$cheat_mode", 1),
    (gt, "$supported_pretender", 0),
    (eq, "$supported_pretender_old_faction", "$g_talk_troop_faction"),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (troop_slot_ge, "$g_talk_troop", slot_troop_leaded_party, 1),
  ], "CHEAT: Join our cause by force.", "lord_join_rebellion_suggest_cheat", [
  ]],

  # dlga_lord_join_rebellion_suggest_cheat:lord_join_rebellion_ask_for_order
  [anyone, "lord_join_rebellion_suggest_cheat", [
  ], "Cheat:Allright.", "lord_join_rebellion_ask_for_order", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
    (call_script, "script_change_troop_faction", "$g_talk_troop", "$players_kingdom"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_party_encounter_lord_hostile_attacker_2:lord_join_rebellion_suggest
  [anyone|plyr, "party_encounter_lord_hostile_attacker_2", [
    (gt, "$supported_pretender", 0),
    (eq, "$supported_pretender_old_faction", "$g_talk_troop_faction"),
    (troop_slot_eq, "$g_talk_troop", slot_troop_discussed_rebellion, 0),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (troop_slot_ge, "$g_talk_troop", slot_troop_leaded_party, 1),
    (str_store_troop_name, s12, "$supported_pretender"),
    (str_store_faction_name, s14, "$supported_pretender_old_faction"),
    (faction_get_slot, ":old_faction_lord", "$supported_pretender_old_faction", slot_faction_leader),
    (str_store_troop_name, s15, ":old_faction_lord"),
  ], "{s12} is your rightful ruler. Join our cause against the usurper, {s15}!", "lord_join_rebellion_suggest", [
  ]],

  # dlga_lord_join_rebellion_suggest:party_encounter_lord_hostile_attacker_2
  [anyone, "lord_join_rebellion_suggest", [
    (eq, "$talk_context", tc_party_encounter),
    (encountered_party_is_attacker),
    (neg|ge, "$g_talk_troop_relation", -5),
  ], "I have no time to bandy words with the likes of you. Now defend yourself!", "party_encounter_lord_hostile_attacker_2", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
  ]],

  # dlga_lord_join_rebellion_suggest:lord_start
  [anyone, "lord_join_rebellion_suggest", [
    (neg|ge, "$g_talk_troop_relation", -10),
  ], "I have no time to bandy words with the likes of you.", "lord_start", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
  ]],

  # dlga_lord_join_rebellion_suggest:party_encounter_lord_hostile_attacker_2.1
  [anyone, "lord_join_rebellion_suggest", [
    (assign, "$g_rebellion_suggest_friends_stronger", 0),
    (call_script, "script_init_ai_calculation"),
    (troop_get_slot, ":leaded_party", "$g_talk_troop", slot_troop_leaded_party),
    (gt, ":leaded_party", 0),
    (party_get_slot, ":friend_strength", ":leaded_party", slot_party_nearby_friend_strength),
    (party_get_slot, ":enemy_strength", ":leaded_party", slot_party_nearby_enemy_strength),
    (party_get_slot, ":cached_strength", ":leaded_party", slot_party_cached_strength),
    (val_sub, ":friend_strength", ":cached_strength"),
    (val_add, ":enemy_strength", ":cached_strength"),
    (gt, ":friend_strength", ":enemy_strength"),
    (assign, "$g_rebellion_suggest_friends_stronger", 1),
    (encountered_party_is_attacker),
  ], "{s43}", "party_encounter_lord_hostile_attacker_2", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_talk_later_default"),
  ]],

  # dlga_lord_join_rebellion_suggest:lord_start.1
  [anyone, "lord_join_rebellion_suggest", [
    (eq, "$g_rebellion_suggest_friends_stronger", 1),
  ], "{s43}", "lord_start", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_talk_later_default"),
  ]],

  # dlga_lord_join_rebellion_suggest:lord_join_rebellion_suggest_1b
  [anyone, "lord_join_rebellion_suggest", [
  ], "{s43}", "lord_join_rebellion_suggest_1b", [
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
    (faction_get_slot, ":pretender", "$players_kingdom", slot_faction_leader),
    (troop_get_type, reg3, ":pretender"),
    (val_mod, reg3, 2),
    (faction_get_slot, ":current_ruler", "$g_talk_troop_faction", slot_faction_leader),
    (str_store_troop_name, s45, ":pretender"),
    (str_store_troop_name, s46, ":current_ruler"),
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_dilemma_default"),
    (call_script, "script_find_rival_from_faction", "$g_talk_troop", "$players_kingdom"),
    (assign, "$rival_lord", reg0),
    (assign, "$rebellion_chance", 40),
    (assign, "$prior_argument_value", 0),
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_claim),
    (store_mul, ":prior_claim", reg0, "$player_made_legitimacy_claim"),
    (val_add, "$prior_argument_value", ":prior_claim"),
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_ruler),
    (store_mul, ":prior_claim", reg0, "$player_made_ruler_claim"),
    (val_add, "$prior_argument_value", ":prior_claim"),
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_victory),
    (store_mul, ":prior_claim", reg0, "$player_made_strength_claim"),
    (val_add, "$prior_argument_value", ":prior_claim"),
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_benefit),
    (store_mul, ":prior_claim", reg0, "$player_made_benefit_claim"),
    (val_add, "$prior_argument_value", ":prior_claim"),
    (val_div, "$prior_argument_value", 5),
  ]],

  # dlga_lord_join_rebellion_suggest_1b:lord_join_rebellion_suggest_2
  [anyone, "lord_join_rebellion_suggest_1b", [
  ], "{s43}", "lord_join_rebellion_suggest_2", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_dilemma_2_default"),
  ]],

  # dlga_lord_join_rebellion_suggest_2:lord_join_rebellion_suggest_2
  [anyone, "lord_join_rebellion_suggest_2", [
    (neg|eq, "$prior_argument_value", 0),
  ], "{s47}", "lord_join_rebellion_suggest_2", [
    (try_begin),
      (gt, "$prior_argument_value", 10),
      (str_store_string, s47, "str_rebellion_prior_argument_very_favorable"),
      (str_store_string, s49, "str_but_comma_3"),
    (else_try),
      (gt, "$prior_argument_value", 0),
      (str_store_string, s47, "str_rebellion_prior_argument_favorable"),
      (str_store_string, s49, "str_but_comma_3"),
    (else_try),
      (is_between, "$prior_argument_value", -10, 0),
      (str_store_string, s47, "str_rebellion_prior_argument_unfavorable"),
      (str_store_string, s49, "str_and_comma_3"),
    (else_try),
      (neg|ge, "$prior_argument_value", -10),
      (str_store_string, s47, "str_rebellion_prior_argument_very_unfavorable"),
      (str_store_string, s49, "str_and_comma_3"),
    (try_end),
    (val_add, "$rebellion_chance", "$prior_argument_value"),
    (assign, reg6, "$prior_argument_value"),
    (assign, "$prior_argument_value", 0),
    (assign, reg7, "$rebellion_chance"),
    (display_message, "@Prior argument effect: {reg6}, rebellion chance: {reg7}"),
  ]],

  # dlga_lord_join_rebellion_suggest_2:lord_join_rebellion_suggest_2.1
  [anyone, "lord_join_rebellion_suggest_2", [
    (gt, "$rival_lord", 0),
  ], "{s43}", "lord_join_rebellion_suggest_2", [
    (str_store_troop_name, s44, "$rival_lord"),
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_rival_default"),
    (assign, "$rival_lord", 0),
    (val_sub, "$rebellion_chance", 30),
    (assign, reg7, "$rebellion_chance"),
    (display_message, "@Rebellion chance -30 from rival = {reg7}"),
  ]],

  # dlga_lord_join_rebellion_suggest_2:lord_join_rebellion_suggest_3
  [anyone, "lord_join_rebellion_suggest_2", [
  ], "So tell me. Why should I support {s45}?", "lord_join_rebellion_suggest_3", [
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
    (troop_get_type, reg39, "$g_talk_troop"),
    (val_mod, reg39, 2),
  ], "Legality -- {s45} has the better claim to the throne", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_claim),
    (val_add, "$player_made_legitimacy_claim", 1),
    (assign, "$current_argument", argument_claim),
    (assign, "$current_argument_value", reg0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4.1
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
    (troop_get_type, reg39, "$g_talk_troop"),
    (val_mod, reg39, 2),
  ], "Justice -- {s45} will treat {reg39?her:his} subjects better than {s46}", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_ruler),
    (val_add, "$player_made_ruler_claim", 1),
    (assign, "$current_argument", argument_ruler),
    (assign, "$current_argument_value", reg0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4.2
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
    (troop_get_type, reg39, "$g_talk_troop"),
    (val_mod, reg39, 2),
  ], "Expediency -- {s45} will win, and the sooner  {reg39?she:he} wins, the sooner this war will end.", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_victory),
    (val_add, "$player_made_strength_claim", 1),
    (assign, "$current_argument", argument_victory),
    (assign, "$current_argument_value", reg0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4.3
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
    (troop_get_type, reg39, "$g_talk_troop"),
    (val_mod, reg39, 2),
  ], "Self-interest -- {s45} will reward  {reg39?her:his} followers well.", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", argument_benefit),
    (val_add, "$player_made_benefit_claim", 1),
    (assign, "$current_argument", argument_benefit),
    (assign, "$current_argument_value", reg0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4.4
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
  ], "None of the usual reasons. My thinking is a little different.", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", 0),
    (assign, "$current_argument", 0),
    (assign, "$current_argument_value", 0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_4.5
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
  ], "There is more than one reason. I will let you make up your own mind.", "lord_join_rebellion_suggest_4", [
    (call_script, "script_rebellion_arguments", "$g_talk_troop", 0),
    (assign, "$current_argument", 0),
    (assign, "$current_argument_value", 0),
  ]],

  # dlga_lord_join_rebellion_suggest_3:lord_join_rebellion_suggest_5
  [anyone|plyr, "lord_join_rebellion_suggest_3", [
  ], "If that is your reasoning, perhaps you should remain loyal to {s46}.", "lord_join_rebellion_suggest_5", [
    (assign, "$rebellion_check", 1),
    (assign, "$rebellion_chance", 0),
  ]],

  # dlga_lord_join_rebellion_suggest_4:lord_join_rebellion_suggest_4
  [anyone, "lord_join_rebellion_suggest_4", [
    (neg|eq, "$current_argument", argument_none),
    (gt, "$current_argument_value", 0),
    (assign, ":arguments_used", 0),
    (assign, ":most_common_argument", 0),
    (try_begin),
      (gt, "$player_made_benefit_claim", 0),
      (val_add, ":arguments_used", 1),
      (assign, ":most_common_argument", argument_benefit),
    (try_end),
    (try_begin),
      (gt, "$player_made_strength_claim", 0),
      (val_add, ":arguments_used", 1),
      (try_begin),
        (gt, "$player_made_strength_claim", "$player_made_benefit_claim"),
        (assign, ":most_common_argument", argument_victory),
      (try_end),
    (try_end),
    (try_begin),
      (gt, "$player_made_ruler_claim", 0),
      (val_add, ":arguments_used", 1),
      (try_begin),
        (gt, "$player_made_ruler_claim", "$player_made_strength_claim"),
        (gt, "$player_made_ruler_claim", "$player_made_benefit_claim"),
        (assign, ":most_common_argument", argument_ruler),
      (try_end),
    (try_end),
    (try_begin),
      (gt, "$player_made_benefit_claim", 0),
      (val_add, ":arguments_used", 1),
      (try_begin),
        (gt, "$player_made_legitimacy_claim", "$player_made_ruler_claim"),
        (gt, "$player_made_legitimacy_claim", "$player_made_strength_claim"),
        (gt, "$player_made_legitimacy_claim", "$player_made_benefit_claim"),
        (assign, ":most_common_argument", argument_claim),
      (try_end),
    (try_end),
    (neg|eq, "$current_argument", ":most_common_argument"),
    (store_random_in_range, ":consistency", 1, 5),
    (assign, reg10, ":consistency"),
    (assign, reg11, ":arguments_used"),
    (display_message, "@Consistency check: {reg10}/{reg11}"),
    (neg|ge, ":consistency", ":arguments_used"),
  ], "Hmm. Do you perhaps tell each lord something different, depending on what you think he most wants to hear?", "lord_join_rebellion_suggest_4", [
    (assign, "$current_argument_value", -5),
  ]],

  # dlga_lord_join_rebellion_suggest_4:lord_join_rebellion_suggest_5
  [anyone, "lord_join_rebellion_suggest_4", [
  ], "Very well. {s51}{s52}{s53}{s54}{s55}", "lord_join_rebellion_suggest_5", [
    (try_for_range, ":clear", 51, 60),
      (str_clear, ":clear"),
    (try_end),
    (try_begin),
      (neg|eq, "$current_argument", argument_none),
      (try_begin),
        (gt, "$current_argument_value", 0),
        (str_store_string, s51, "str_rebellion_argument_favorable"),
      (else_try),
        (eq, "$current_argument_value", 0),
        (str_store_string, s51, "str_rebellion_argument_neutral"),
      (else_try),
        (neg|ge, "$current_argument_value", 0),
        (str_store_string, s51, "str_rebellion_argument_unfavorable"),
      (try_end),
      (val_add, "$rebellion_chance", "$current_argument_value"),
      (assign, reg6, "$current_argument_value"),
      (assign, reg7, "$rebellion_chance"),
      (display_message, "@Current argument effect: {reg6}, rebellion chance: {reg7}"),
      (store_skill_level, ":persuasion_level", skl_persuasion, trp_player),
      (val_mul, ":persuasion_level", 5),
      (store_random_in_range, ":persuasion_value", -10, ":persuasion_level"),
      (store_add, ":persuasion_plus_argument", ":persuasion_value", "$current_argument_value"),
      (str_store_string, s52, "str_and_comma_1"),
      (try_begin),
        (gt, ":persuasion_value", 10),
        (str_store_string, s53, "str_rebellion_persuasion_favorable"),
        (try_begin),
          (neg|ge, "$current_argument_value", 0),
          (str_store_string, s52, "str_but_comma_1"),
        (try_end),
      (else_try),
        (neg|ge, ":persuasion_plus_argument", 0),
        (neg|ge, ":persuasion_value", 0),
        (str_store_string, s53, "str_rebellion_persuasion_unfavorable"),
        (try_begin),
          (ge, "$current_argument_value", 0),
          (str_store_string, s52, "str_but_comma_1"),
        (try_end),
      (else_try),
        (str_store_string, s53, "str_rebellion_persuasion_neutral"),
        (try_begin),
          (neg|ge, "$current_argument_value", 0),
          (str_store_string, s52, "str_but_comma_1"),
        (try_end),
      (try_end),
      (val_add, "$rebellion_chance", ":persuasion_value"),
      (assign, reg6, ":persuasion_value"),
      (assign, reg7, "$rebellion_chance"),
      (display_message, "@Persuasion effect: {reg6}, rebellion chance: {reg7}"),
      (str_store_string, s54, "str_and_comma_2"),
      (try_begin),
        (gt, ":persuasion_plus_argument", 0),
        (neg|ge, "$g_talk_troop_relation", 5),
        (str_store_string, s54, "str_but_comma_2"),
      (else_try),
        (neg|gt, ":persuasion_plus_argument", 0),
        (ge, "$g_talk_troop_relation", 5),
        (str_store_string, s54, "str_but_comma_2"),
      (try_end),
    (try_end),
    (try_begin),
      (gt, "$g_talk_troop_relation", 20),
      (str_store_string, s55, "str_rebellion_relation_very_favorable"),
    (else_try),
      (gt, "$g_talk_troop_relation", 5),
      (str_store_string, s55, "str_rebellion_relation_favorable"),
    (else_try),
      (gt, "$g_talk_troop_relation", -5),
      (str_store_string, s55, "str_rebellion_relation_neutral"),
    (else_try),
      (str_store_string, s55, "str_rebellion_relation_unfavorable"),
    (try_end),
    (val_add, "$rebellion_chance", "$g_talk_troop_relation"),
    (assign, reg6, "$g_talk_troop_relation"),
    (assign, reg7, "$rebellion_chance"),
    (display_message, "@Personal relation effect: {reg6}, rebellion chance: {reg7}"),
    (store_random_in_range, "$rebellion_check", 0, 100),
    (assign, reg6, "$rebellion_check"),
    (display_message, "@Rebellion check: {reg6}"),
  ]],

  # dlga_lord_join_rebellion_suggest_5:lord_join_rebellion_ask_for_order
  [anyone, "lord_join_rebellion_suggest_5", [
    (neg|ge, "$rebellion_check", "$rebellion_chance"),
  ], "{s43}", "lord_join_rebellion_ask_for_order", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_agree_default"),
    (troop_set_slot, "$g_talk_troop", slot_troop_discussed_rebellion, 1),
    (call_script, "script_change_troop_faction", "$g_talk_troop", "$players_kingdom"),
    (troop_get_slot, ":lords_party", "$g_talk_troop", slot_troop_leaded_party),
    (party_set_faction, ":lords_party", "$players_kingdom"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_join_rebellion_suggest_5:party_encounter_lord_hostile_attacker_2
  [anyone, "lord_join_rebellion_suggest_5", [
    (encountered_party_is_attacker),
  ], "{s43}", "party_encounter_lord_hostile_attacker_2", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_refuse_default"),
  ]],

  # dlga_lord_join_rebellion_suggest_5:lord_talk
  [anyone, "lord_join_rebellion_suggest_5", [
  ], "{s43}", "lord_talk", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_rebellion_refuse_default"),
  ]],

  # dlga_lord_join_rebellion_ask_for_order:lord_give_order
  [anyone, "lord_join_rebellion_ask_for_order", [
  ], "All right. So, what's the plan? What do you want me to do?", "lord_give_order", [
  ]],

  # dlga_lord_talk:lord_suggest_action_ask
  [anyone|plyr, "lord_talk", [
    (eq, "$cheat_mode", 1),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "CHEAT:I want to suggest a course of action.", "lord_suggest_action_ask", [
  ]],

  # dlga_lord_tell_objective:lord_pretalk
  [anyone, "lord_tell_objective", [
    (troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "What am I doing? What does it look like I'm doing?! I'm a prisoner here!", "lord_pretalk", [
  ]],

  # dlga_lord_tell_objective:lord_pretalk.1
  [anyone, "lord_tell_objective", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_leaded_party, -1),
  ], "I am not commanding any men at the moment.", "lord_pretalk", [
  ]],

  # dlga_lord_tell_objective:lord_pretalk.2
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_holding_center),
    (party_get_attached_to, ":attached_party", "$g_talk_troop_party"),
    (try_begin),
      (neg|ge, ":attached_party", 0),
      (party_get_cur_town, ":attached_party", "$g_talk_troop_party"),
    (try_end),
    (is_between, ":attached_party", p_town_1, p_salt_mine),
  ], "We are resting at {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.3
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_holding_center),
  ], "We are travelling to {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.4
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_recruiting_troops),
  ], "We are recruiting new soldiers from {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.5
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_patrolling_around_center),
  ], "We are scouting for the enemy around {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.6
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_raiding_around_center),
  ], "We are laying waste to the village of {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.7
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_retreating_to_center),
  ], "We are retreating to {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.8
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_besieging_center),
  ], "We are besieging {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.9
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_engaging_army),
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (party_is_active, ":ai_object"),
  ], "We are fighting against {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.10
  [anyone, "lord_tell_objective", [
    (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_accompanying_army),
  ], "We are accompanying {s1}.", "lord_pretalk", [
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_tell_objective:lord_pretalk.11
  [anyone, "lord_tell_objective", [
    (assign, ":pass", 0),
    (try_begin),
      (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_undefined),
      (assign, ":pass", 1),
    (else_try),
      (party_slot_eq, "$g_talk_troop_party", slot_party_ai_state, spai_engaging_army),
      (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
      (neg|party_is_active, ":ai_object"),
      (assign, ":pass", 1),
    (try_end),
    (eq, ":pass", 1),
  ], "We are reconsidering our next objective.", "lord_pretalk", [
  ]],

  # dlga_lord_tell_objective:lord_pretalk.12
  [anyone, "lord_tell_objective", [
  ], "I don't know: {reg1} {s1}", "lord_pretalk", [
    (party_get_slot, reg1, "$g_talk_troop_party", slot_party_ai_state),
    (party_get_slot, ":ai_object", "$g_talk_troop_party", slot_party_ai_object),
    (str_store_party_name, s1, ":ai_object"),
  ]],

  # dlga_lord_talk:lord_ask_follow
  [anyone|plyr, "lord_talk", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_talk_troop_faction", "$players_kingdom"),
    (party_slot_eq, "$g_encountered_party", slot_party_following_player, 0),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_marshall, 0),
  ], "Will you follow me? I have a plan.", "lord_ask_follow", [
  ]],

  # dlga_lord_ask_follow:close_window
  [anyone, "lord_ask_follow", [
    (party_get_slot, ":dont_follow_player_until_time", "$g_encountered_party", slot_party_dont_follow_player_until_time),
    (store_current_hours, ":cur_hours"),
    (neg|ge, ":cur_hours", ":dont_follow_player_until_time"),
  ], "I enjoy your company, {playername}, but there are other things I must attend to. Perhaps in a few days I can ride with you again.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_follow:close_window.1
  [anyone, "lord_ask_follow", [
    (troop_get_slot, ":renown", "$g_talk_troop", slot_troop_renown),
    (troop_get_slot, ":renown_2", "trp_player", slot_troop_renown),
    (val_mul, ":renown", 3),
    (val_div, ":renown", 4),
    (neg|ge, ":renown_2", ":renown"),
  ], "That would hardly be proper, {playername}. Why don't you follow me instead?", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_follow:close_window.2
  [anyone, "lord_ask_follow", [
    (neg|ge, "$g_talk_troop_relation", 25),
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_follow_refusal_default"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_follow:close_window.3
  [anyone, "lord_ask_follow", [
  ], "Lead the way, {playername}! Let us bring death and defeat to all our enemies.", "close_window", [
    (party_set_slot, "$g_talk_troop_party", slot_party_commander_party, 0),
    (call_script, "script_party_decide_next_ai_state_under_command", "$g_talk_troop_party"),
    (store_current_hours, ":follow_until_time"),
    (store_add, ":follow_period", 30, "$g_talk_troop_relation"),
    (val_div, ":follow_period", 2),
    (val_add, ":follow_until_time", ":follow_period"),
    (party_set_slot, "$g_encountered_party", slot_party_follow_player_until_time, ":follow_until_time"),
    (party_set_slot, "$g_encountered_party", slot_party_following_player, 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_talk_preoffer:lord_talk_offer
  [anyone, "lord_talk_preoffer", [
  ], "Yes?", "lord_talk_offer", [
  ]],

  # dlga_lord_talk_offer:knight_offer_join
  [anyone|plyr, "lord_talk_offer", [
    (eq, 1, 0),
  ], "I wish to ransom one of your prisoners.", "knight_offer_join", [
  ]],

  # dlga_lord_talk_offer:lord_pretalk
  [anyone|plyr, "lord_talk_offer", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_knight_offer_join:hero_pretalk
  [anyone, "knight_offer_join", [
    (call_script, "script_cf_is_quest_troop", "$g_talk_troop"),
  ], "I fear I cannot join you at the moment, {playername}, I've important business to attend to and it cannot wait.", "hero_pretalk", [
  ]],

  # dlga_knight_offer_join:hero_pretalk.1
  [anyone, "knight_offer_join", [
    (neg|ge, "$g_talk_troop_relation", 5),
    (store_character_level, ":char_level", trp_player),
    (store_character_level, ":char_level_2", "$g_talk_troop"),
    (val_mul, ":char_level", 2),
    (neg|ge, ":char_level", ":char_level_2"),
  ], "You forget your place, {sir/madam}. I do not take orders from the likes of you.", "hero_pretalk", [
  ]],

  # dlga_knight_offer_join:knight_offer_join_2
  [anyone, "knight_offer_join", [
    (assign, ":num_player_companions", 0),
    (try_for_range, ":hero_id", heroes_begin, heroes_end),
      (troop_slot_eq, ":hero_id", slot_troop_occupation, slto_player_companion),
      (val_add, ":num_player_companions", 1),
    (try_end),
    (assign, reg5, ":num_player_companions"),
    (store_add, reg6, reg5, 1),
    (val_mul, reg6, reg6),
    (val_mul, reg6, 1000),
    (gt, reg6, 0),
  ], "I would be glad to fight at your side, my friend, but there is a problem... The thing is, I've found myself in a bit of debt that I must repay very soon. {reg6} denars altogether, and I am honour-bound to return every coin. Unless you've got {reg6} denars with you that you can spare, I've to keep my mind on getting this weight off my neck.", "knight_offer_join_2", [
  ]],

  # dlga_knight_offer_join:close_window
  [anyone, "knight_offer_join", [
    (gt, reg6, 100000),
  ], "Join you? I think not.", "close_window", [
  ]],

  # dlga_knight_offer_join:knight_offer_join_2.1
  [anyone, "knight_offer_join", [
  ], "Aye, my friend, I'll be happy to join you.", "knight_offer_join_2", [
  ]],

  # dlga_knight_offer_join_2:knight_offer_join_accept
  [anyone|plyr, "knight_offer_join_2", [
    (gt, reg6, 0),
    (store_troop_gold, ":gold", trp_player),
    (gt, ":gold", reg6),
  ], "Here, take it, all {reg6} denars you need. 'Tis only money.", "knight_offer_join_accept", [
    (troop_remove_gold, trp_player, reg6),
  ]],

  # dlga_knight_offer_join_2:knight_offer_join_accept.1
  [anyone|plyr, "knight_offer_join_2", [
    (neg|gt, reg6, 0),
  ], "Then let us ride together, my friend.", "knight_offer_join_accept", [
  ]],

  # dlga_knight_offer_join_2:close_window
  [anyone|plyr, "knight_offer_join_2", [
    (eq, "$talk_context", tc_hero_freed),
  ], "That's good to know. I will think on it.", "close_window", [
  ]],

  # dlga_knight_offer_join_2:hero_pretalk
  [anyone|plyr, "knight_offer_join_2", [
    (neg|eq, "$talk_context", tc_hero_freed),
  ], "That's good to know. I will think on it.", "hero_pretalk", [
  ]],

  # dlga_knight_offer_join_accept:knight_offer_join_accept_party
  [anyone, "knight_offer_join_accept", [
    (troop_slot_ge, "$g_talk_troop", slot_troop_leaded_party, 1),
  ], "I've some trusted men in my band who could be of use to you. What do you wish to do with them?", "knight_offer_join_accept_party", [
  ]],

  # dlga_knight_offer_join_accept:close_window
  [anyone, "knight_offer_join_accept", [
  ], "Ah, certainly, it might be fun!", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_knight_offer_join_accept_party:knight_join_party_disband
  [anyone|plyr, "knight_offer_join_accept_party", [
  ], "You may disband your men. I've no need for other troops.", "knight_join_party_disband", [
  ]],

  # dlga_knight_offer_join_accept_party:knight_join_party_join
  [anyone|plyr, "knight_offer_join_accept_party", [
    (troop_get_slot, ":leaded_party", "$g_talk_troop", slot_troop_leaded_party),
    (party_can_join_party, ":leaded_party", 0),
  ], "Your men may join as well. We need every soldier we can muster.", "knight_join_party_join", [
  ]],

  # dlga_knight_offer_join_accept_party:knight_join_party_lead_out
  [anyone|plyr, "knight_offer_join_accept_party", [
    (is_between, "$g_encountered_party", p_town_1, p_salt_mine),
  ], "Lead your men out of the town. I shall catch up with you on the road.", "knight_join_party_lead_out", [
  ]],

  # dlga_knight_offer_join_accept_party:knight_join_party_lead_out.1
  [anyone|plyr, "knight_offer_join_accept_party", [
    (neg|is_between, "$g_encountered_party", p_town_1, p_salt_mine),
  ], "Keep doing what you were doing. I'll catch up with you later.", "knight_join_party_lead_out", [
  ]],

  # dlga_knight_join_party_disband:close_window
  [anyone, "knight_join_party_disband", [
  ], "Ah . . . Very well, {playername}. Much as I dislike losing good men, the decision is yours. I'll disband my troops and join you.", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
    (troop_get_slot, ":companions_party", "$g_talk_troop", slot_troop_leaded_party),
    (party_detach, ":companions_party"),
    (remove_party, ":companions_party"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_knight_join_party_join:close_window
  [anyone, "knight_join_party_join", [
  ], "Excellent. My lads and I will ride with you.", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
    (party_remove_members, 0, "$g_talk_troop", 1),
    (troop_get_slot, ":companions_party", "$g_talk_troop", slot_troop_leaded_party),
    (assign, "$g_move_heroes", 1),
    (call_script, "script_party_add_party", 0, ":companions_party"),
    (party_detach, ":companions_party"),
    (remove_party, ":companions_party"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_knight_join_party_lead_out:close_window
  [anyone, "knight_join_party_lead_out", [
  ], "Very well then. I shall maintain a patrol of this area. Return if you have further orders for me.", "close_window", [
    (call_script, "script_recruit_troop_as_companion", "$g_talk_troop"),
    (party_remove_members, 0, "$g_talk_troop", 1),
    (troop_get_slot, ":companions_party", "$g_talk_troop", slot_troop_leaded_party),
    (party_set_faction, ":companions_party", "fac_player_supporters_faction"),
    (party_detach, ":companions_party"),
    (party_set_ai_behavior, ":companions_party", ai_bhvr_patrol_location),
    (party_set_flags, ":companions_party", pf_default_behavior, 0),
  ]],

  # dlga_lord_enter_service_reject:close_window
  [anyone, "lord_enter_service_reject", [
  ], "What pigswill! And to think I would offer you a place among my nobles. Begone, beggar, before I lose my temper!", "close_window", [
    (try_begin),
      (store_partner_quest, ":lords_quest"),
      (eq, ":lords_quest", 38),
      (call_script, "script_abort_quest", qst_join_faction, 1),
    (try_end),
    (assign, "$g_invite_faction", 0),
    (assign, "$g_invite_faction_lord", 0),
    (assign, "$g_invite_offered_center", 0),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_enter_service:lord_give_oath_under_oath_already
  [anyone, "lord_ask_enter_service", [
    (gt, "$players_kingdom", 0),
    (neg|eq, "$players_kingdom", "$g_talk_troop_faction"),
    (faction_get_slot, ":leader", "$players_kingdom", slot_faction_leader),
    (neg|eq, ":leader", 0),
    (str_store_troop_name, s5, ":leader"),
  ], "You are already oath-bound to serve {s5}, are you not?", "lord_give_oath_under_oath_already", [
  ]],

  # dlga_lord_give_oath_under_oath_already:lord_pretalk
  [anyone|plyr, "lord_give_oath_under_oath_already", [
  ], "Indeed I am, {s65}. Forgive my rambling.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_enter_service:lord_pretalk
  [anyone, "lord_ask_enter_service", [
    (neg|ge, "$g_talk_troop_relation", -5),
  ], "I accept oaths only from those I can trust to keep them, {playername}.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_enter_service:lord_give_oath_1
  [anyone, "lord_ask_enter_service", [
    (assign, "$g_invite_offered_center", -1),
    (troop_get_slot, ":renown", "trp_player", slot_troop_renown),
    (store_mul, ":vassal_potential", "$g_talk_troop_relation", 5),
    (val_add, ":vassal_potential", ":renown"),
    (call_script, "script_get_number_of_hero_centers", 0),
    (assign, ":num_centers_owned", reg0),
    (store_mul, ":center_affect", ":num_centers_owned", 50),
    (val_add, ":vassal_potential", ":center_affect"),
    (ge, ":vassal_potential", 150),
    (try_begin),
      (eq, ":num_centers_owned", 0),
      (call_script, "script_get_poorest_village_of_faction", "$g_talk_troop_faction"),
      (gt, reg0, 0),
      (assign, "$g_invite_offered_center", reg0),
    (try_end),
  ], "You are known as a brave {man-at-arms/warrior} and a fine leader of men, {playername}. I shall be pleased to accept your sword into my service and bestow vassalage upon you, if you are ready to swear homage to me.", "lord_give_oath_1", [
  ]],

  # dlga_lord_ask_enter_service:lord_pretalk.1
  [anyone, "lord_ask_enter_service", [
  ], "You've yet to show yourself as a competent commander, {playername}. Take your sword to my enemies and prove to me that you are worthy of becoming my vassal. Then we may speak more of this.", "lord_pretalk", [
  ]],

  # dlga_lord_give_oath_1:lord_give_oath_2
  [anyone|plyr, "lord_give_oath_1", [
  ], "I am ready, {s65}.", "lord_give_oath_2", [
  ]],

  # dlga_lord_give_oath_1:lord_give_oath_give_up
  [anyone|plyr, "lord_give_oath_1", [
  ], "Forgive me, {s65}, I must give the matter more thought first...", "lord_give_oath_give_up", [
  ]],

  # dlga_lord_give_oath_give_up:close_window
  [anyone, "lord_give_oath_give_up", [
  ], "What are you playing at, {playername}? Go and make up your mind, and stop wasting my time.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_give_oath_2:lord_give_oath_3
  [anyone, "lord_give_oath_2", [
  ], "Good. Then repeat the words of the oath with me: I swear homage to you as lawful ruler of the {s41}.", "lord_give_oath_3", [
    (str_store_faction_name, s41, "$g_talk_troop_faction"),
    (try_begin),
      (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
      (troop_get_slot, ":rebel_faction", "$g_talk_troop", slot_troop_original_faction),
      (str_store_faction_name, s41, ":rebel_faction"),
    (try_end),
  ]],

  # dlga_lord_give_oath_3:lord_give_oath_4
  [anyone|plyr, "lord_give_oath_3", [
  ], "I pledge homage to you as lawful ruler of the {s41}.", "lord_give_oath_4", [
  ]],

  # dlga_lord_give_oath_3:lord_give_oath_give_up
  [anyone|plyr, "lord_give_oath_3", [
  ], "Excuse me, {reg65?my lady:sir}. But I feel I need to think about this.", "lord_give_oath_give_up", [
  ]],

  # dlga_lord_give_oath_4:lord_give_oath_5
  [anyone, "lord_give_oath_4", [
  ], "I will remain as your loyal and devoted {man/follower} as long as my breath remains....", "lord_give_oath_5", [
  ]],

  # dlga_lord_give_oath_5:lord_give_oath_6
  [anyone|plyr, "lord_give_oath_5", [
  ], "I will remain as your loyal and devoted {man/follower} as long as my breath remains...", "lord_give_oath_6", [
  ]],

  # dlga_lord_give_oath_5:lord_give_oath_give_up
  [anyone|plyr, "lord_give_oath_5", [
  ], "{reg65?My lady:Sir}, may I ask for some time to think about this?", "lord_give_oath_give_up", [
  ]],

  # dlga_lord_give_oath_6:lord_give_oath_7
  [anyone, "lord_give_oath_6", [
  ], "...and I will be at your side to fight your enemies should you need my sword.", "lord_give_oath_7", [
  ]],

  # dlga_lord_give_oath_7:lord_give_oath_8
  [anyone|plyr, "lord_give_oath_7", [
  ], "...and I will be at your side to fight your enemies should you need my sword.", "lord_give_oath_8", [
  ]],

  # dlga_lord_give_oath_7:lord_give_oath_give_up
  [anyone|plyr, "lord_give_oath_7", [
  ], "{reg65?My lady:My lord}, please give me more time to think about this.", "lord_give_oath_give_up", [
  ]],

  # dlga_lord_give_oath_8:lord_give_oath_9
  [anyone, "lord_give_oath_8", [
  ], "Finally, I will uphold your lawful claims and those of your legitimate heirs.", "lord_give_oath_9", [
  ]],

  # dlga_lord_give_oath_9:lord_give_oath_10
  [anyone|plyr, "lord_give_oath_9", [
  ], "Finally, I will uphold your lawful claims and those of your legitimate heirs.", "lord_give_oath_10", [
  ]],

  # dlga_lord_give_oath_9:lord_give_oath_give_up
  [anyone|plyr, "lord_give_oath_9", [
  ], "{reg65?My lady:Sir}, I must have more time to consider this.", "lord_give_oath_give_up", [
  ]],

  # dlga_lord_give_oath_10:lord_give_oath_go_on_2
  [anyone, "lord_give_oath_10", [
  ], "Very well. You have given me your solemn oath, {playername}. May you uphold it always, with proper courage and devotion.", "lord_give_oath_go_on_2", [
  ]],

  # dlga_lord_give_oath_go_on_2:lord_give_oath_go_on_3
  [anyone, "lord_give_oath_go_on_2", [
    (assign, reg1, 1),
    (try_begin),
      (neg|gt, "$g_invite_offered_center", 0),
      (assign, reg1, 0),
    (else_try),
      (str_store_party_name, s1, "$g_invite_offered_center"),
    (try_end),
  ], "Let it be known that from this day forward, you are my sworn {man/follower} and vassal. I give you my protection and grant you the right to bear arms in my name, and I pledge that I shall not deprive you of your life, liberty or properties except by the lawful judgment of your peers or by the law and custom of the land.{reg1? Furthermore I give you the fief of {s1} with all its rents and revenues.:}", "lord_give_oath_go_on_3", [
  ]],

  # dlga_lord_give_oath_go_on_3:lord_give_conclude
  [anyone, "lord_give_oath_go_on_3", [
  ], "You have done a wise thing, {playername}. Serve me well and I promise, you will rise high.", "lord_give_conclude", [
  ]],

  # dlga_lord_give_conclude:lord_give_conclude_2
  [anyone|plyr, "lord_give_conclude", [
    (troop_get_type, reg39, "$g_talk_troop"),
    (val_mod, reg39, 2),
  ], "I thank you, {reg39?my lady:lord}.", "lord_give_conclude_2", [
    (try_begin),
      (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
      (assign, "$supported_pretender", "$g_talk_troop"),
      (troop_get_slot, "$supported_pretender_old_faction", "$g_talk_troop", slot_troop_original_faction),
      (troop_set_faction, "$g_talk_troop", "fac_player_supporters_faction"),
      (faction_set_slot, "fac_player_supporters_faction", slot_faction_leader, "$g_talk_troop"),
      (assign, "$g_talk_troop_faction", 14),
      (quest_set_slot, qst_rebel_against_kingdom, slot_quest_giver_troop, "$g_talk_troop"),
      (quest_set_slot, qst_rebel_against_kingdom, slot_quest_target_faction, "$supported_pretender_old_faction"),
      (str_store_faction_name_link, s14, "$supported_pretender_old_faction"),
      (str_store_troop_name_link, s13, "$g_talk_troop"),
      (setup_quest_text, qst_rebel_against_kingdom),
      (str_store_string, s2, "@You promised to help {s13} claim the throne of {s14}."),
      (call_script, "script_start_quest", qst_rebel_against_kingdom, "$g_talk_troop"),
    (try_end),
    (try_begin),
      (is_between, "$players_oath_renounced_against_kingdom", 14, 21),
      (neg|eq, "$players_oath_renounced_against_kingdom", "$g_talk_troop_faction"),
      (store_relation, ":relation", "fac_player_supporters_faction", "$players_oath_renounced_against_kingdom"),
      (val_min, ":relation", -40),
      (call_script, "script_set_player_relation_with_faction", "$players_oath_renounced_against_kingdom", ":relation"),
      (call_script, "script_update_all_notes"),
      (assign, "$g_recalculate_ais", 1),
    (try_end),
    (try_begin),
      (is_between, "$players_kingdom", 14, 21),
      (neg|eq, "$players_kingdom", fac_player_supporters_faction),
      (faction_get_slot, ":leader", "$players_kingdom", slot_faction_leader),
      (call_script, "script_add_log_entry", 23, 0, -1, ":leader", "$players_kingdom"),
      (call_script, "script_player_leave_faction", 1),
    (try_end),
    (call_script, "script_player_join_faction", "$g_talk_troop_faction"),
    (try_begin),
      (gt, "$g_invite_offered_center", 0),
      (call_script, "script_give_center_to_lord", "$g_invite_offered_center", "trp_player", 0),
      (call_script, "script_add_log_entry", 22, 0, "$g_invite_offered_center", "$g_talk_troop", "$g_talk_troop_faction"),
    (try_end),
    (call_script, "script_add_log_entry", 21, 0, -1, "$g_talk_troop", "$g_talk_troop_faction"),
    (try_begin),
      (check_quest_active, "qst_join_faction"),
      (eq, "$g_invite_faction_lord", "$g_talk_troop"),
      (call_script, "script_end_quest", qst_join_faction),
    (else_try),
      (check_quest_active, "qst_join_faction"),
      (call_script, "script_abort_quest", qst_join_faction, 0),
    (try_end),
    (try_begin),
      (store_troop_faction, ":faction_no", "$g_talk_troop"),
      (eq, ":faction_no", fac_kingdom_6),
      (eq, "$background_answer_4", cb4_fanatic),
      (assign, "$pmusic", 0),
      (assign, "$pblessing", 0),
      (assign, "$pnopirates", 0),
      (assign, "$psacrifice", -13000),
      (try_begin),
        (eq, "$pavatar", 1),
        (assign, "$pavatar", 0),
        (assign, "$Kraken", 1),
        (display_message, "@Poseidon has forsaken you! You feel his blessing disappear!"),
        (display_message, "@Strength -6! Agility -6! Intelligence -6! Charisma -6!"),
        (troop_raise_attribute, trp_player, ca_intelligence, -6),
        (troop_raise_attribute, trp_player, ca_charisma, -6),
        (troop_raise_attribute, trp_player, ca_strength, -6),
        (troop_raise_attribute, trp_player, ca_agility, -6),
        (str_clear, s20),
        (str_clear, s21),
        (str_clear, s22),
        (str_clear, s23),
        (str_clear, s24),
        (str_clear, s25),
        (str_clear, s26),
        (str_clear, s27),
        (str_clear, s28),
        (str_clear, s29),
        (str_clear, s30),
        (str_clear, s31),
        (try_begin),
          (eq, "$background_type", cb_fairy),
          (str_store_string, s28, "str_isfairykin"),
        (try_end),
        (try_begin),
          (eq, "$background_type", cb_maneater),
          (str_store_string, s31, "str_ismaneater"),
        (try_end),
        (try_begin),
          (eq, "$background_answer_4", cb4_undeath),
          (str_store_string, s29, "str_isundeath"),
        (try_end),
        (try_begin),
          (eq, "$headlesscurse", 1),
          (str_store_string, s20, "str_isaghost"),
        (try_end),
        (try_begin),
          (eq, "$infected", 1),
          (str_store_string, s21, "str_isavampire"),
        (try_end),
        (try_begin),
          (eq, "$infected", 2),
          (str_store_string, s22, "str_isawerewolf"),
        (try_end),
        (try_begin),
          (eq, "$infected", 3),
          (str_store_string, s23, "str_isaghoul"),
        (try_end),
        (try_begin),
          (eq, "$infected", 4),
          (str_store_string, s21, "str_iscuredvampire"),
        (try_end),
        (try_begin),
          (eq, "$infected", 5),
          (str_store_string, s22, "str_iscuredwerewolf"),
        (try_end),
        (try_begin),
          (eq, "$lichdom", 1),
          (str_store_string, s24, "str_isalich"),
        (try_end),
        (try_begin),
          (eq, "$antihero", 1),
          (str_store_string, s25, "str_isanantihero"),
        (try_end),
        (try_begin),
          (eq, "$pavatar", 1),
          (str_store_string, s30, "str_isavatar"),
        (try_end),
        (try_begin),
          (eq, "$deathitself", 1),
          (str_store_string, s26, "str_isdeath"),
        (try_end),
        (try_begin),
          (eq, "$relicmaster", 2),
          (str_store_string, s27, "str_isrelicmaster"),
        (try_end),
        (add_troop_note_from_sreg, trp_player, 4, "@{s28}{s31}{s29}{s20}{s21}{s22}{s23}{s24}{s25}{s30}{s26}{s27}", 0),
      (try_end),
    (try_end),
    (assign, "$player_has_homage", 1),
    (assign, "$g_player_banner_granted", 1),
    (assign, "$g_invite_faction", 0),
    (assign, "$g_invite_faction_lord", 0),
    (assign, "$g_invite_offered_center", 0),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_give_conclude_2:close_window.1
  [anyone, "lord_give_conclude_2", [
  ], "I have great hopes for you {playername}. I know you shall prove yourself worthy of the trust I have placed in you.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_enter_service:lord_enter_service_swear
  [anyone, "lord_ask_enter_service", [
    (str_store_faction_name, s5, "$g_talk_troop_faction"),
  ], "Heh, a wise move, {playername}. With loyal service, a {man/woman} in my service could become wealthy and powerful, and our enemies... Well, our enemies are as wheat before a scythe. However, to enter my service you must first renounce all worldly oaths and bonds, and swear to serve only the {s5}.", "lord_enter_service_swear", [
  ]],

  # dlga_lord_enter_service_swear:lord_enter_service_swear_accepted
  [anyone|plyr, "lord_enter_service_swear", [
  ], "I do so swear, {s65}.", "lord_enter_service_swear_accepted", [
  ]],

  # dlga_lord_enter_service_swear:lord_enter_service_swear_denied
  [anyone|plyr, "lord_enter_service_swear", [
  ], "I need some time to think about this.", "lord_enter_service_swear_denied", [
  ]],

  # dlga_lord_enter_service_swear_denied:close_window
  [anyone, "lord_enter_service_swear_denied", [
  ], "Are you having me on? I've no time for games, {playername}. Make up your mind and stop wasting my time.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_enter_service_swear_accepted:lord_enter_service_swear_accepted_2
  [anyone, "lord_enter_service_swear_accepted", [
    (str_store_faction_name, s5, "$g_talk_troop_faction"),
  ], "Then it is my pleasure to welcome you to the service of my house. From this day on, {playername}, you are a soldier of the {s5} with all the duties and privileges that come with it.", "lord_enter_service_swear_accepted_2", [
  ]],

  # dlga_lord_enter_service_swear_accepted_2:close_window
  [anyone, "lord_enter_service_swear_accepted_2", [
    (str_store_faction_name, s5, "$g_talk_troop_faction"),
  ], "I charge you with rooting out and destroying the forces of our enemies wherever you may find them. Moreover, I will have special tasks for you from time to time, as may some of my other vassal lords. Serve, fight, and honour your oaths. These things will take you far, if you've a mind for promotion. May God grant us long lives and many victories to toast in my hall!", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_ask_leave_service:lord_ask_leave_service_verify
  [anyone, "lord_ask_leave_service", [
    (ge, "$g_talk_troop_relation", 1),
  ], "Hrm. Has your oath become burdensome, {playername}? It is unusual to request release from homage, but in respect of your fine service, I will not hold you if you truly wish to end it. Though you would be sorely missed.", "lord_ask_leave_service_verify", [
  ]],

  # dlga_lord_ask_leave_service:lord_ask_leave_service_verify.1
  [anyone, "lord_ask_leave_service", [
  ], "Release from homage? Hmm, perhaps it would be for the best... However, {playername}, you must be sure that release is what you desire. This is not a thing done lightly.", "lord_ask_leave_service_verify", [
  ]],

  # dlga_lord_ask_leave_service_verify:lord_ask_leave_service_2
  [anyone|plyr, "lord_ask_leave_service_verify", [
  ], "It is something I must do, {s65}.", "lord_ask_leave_service_2", [
  ]],

  # dlga_lord_ask_leave_service_verify:lord_ask_leave_service_giveup
  [anyone|plyr, "lord_ask_leave_service_verify", [
  ], "You are right, {s65}. My place is here.", "lord_ask_leave_service_giveup", [
  ]],

  # dlga_lord_ask_leave_service_giveup:lord_pretalk
  [anyone, "lord_ask_leave_service_giveup", [
  ], "I am pleased to hear it, {playername}. I hope you'll banish such unworthy thoughts from your mind from now on.", "lord_pretalk", [
  ]],

  # dlga_lord_ask_leave_service_2:lord_ask_leave_service_verify_again
  [anyone, "lord_ask_leave_service_2", [
  ], "Then you are sure?", "lord_ask_leave_service_verify_again", [
  ]],

  # dlga_lord_ask_leave_service_verify_again:lord_ask_leave_service_3
  [anyone|plyr, "lord_ask_leave_service_verify_again", [
  ], "Yes, {s65}.", "lord_ask_leave_service_3", [
  ]],

  # dlga_lord_ask_leave_service_verify_again:lord_ask_leave_service_giveup
  [anyone|plyr, "lord_ask_leave_service_verify_again", [
  ], "Of course not, {s65}. I am ever your loyal vassal.", "lord_ask_leave_service_giveup", [
  ]],

  # dlga_lord_ask_leave_service_3:lord_ask_leave_service_end
  [anyone, "lord_ask_leave_service_3", [
  ], "As you wish. I hereby declare your oaths to be null and void. You will no longer hold land or titles in my name, and you are released from your duties to my house. You are free, {playername}.", "lord_ask_leave_service_end", [
    (call_script, "script_add_log_entry", 23, 0, -1, "$g_talk_troop", "$g_talk_troop_faction"),
    (call_script, "script_player_leave_faction", 1),
  ]],

  # dlga_lord_ask_leave_service_end:lord_ask_leave_service_end_2
  [anyone|plyr, "lord_ask_leave_service_end", [
  ], "Thank you, sir. It was an honour to serve you..", "lord_ask_leave_service_end_2", [
  ]],

  # dlga_lord_ask_leave_service_end:lord_ask_leave_service_end_2.1
  [anyone|plyr, "lord_ask_leave_service_end", [
  ], "My thanks. It feels good to be {a free man/free} once again.", "lord_ask_leave_service_end_2", [
  ]],

  # dlga_lord_ask_leave_service_end_2:close_window
  [anyone, "lord_ask_leave_service_end_2", [
  ], "Farewell then, {playername}, and good luck go with you.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_active_mission_1:lord_lend_companion_end
  [anyone, "lord_active_mission_1", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 11),
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (check_quest_active, "qst_lend_companion"),
    (quest_slot_eq, qst_lend_companion, slot_quest_giver_troop, "$g_talk_troop"),
    (store_current_day, ":cur_day"),
    (quest_get_slot, ":quest_target_amount", qst_lend_companion, slot_quest_target_amount),
    (ge, ":cur_day", ":quest_target_amount"),
  ], "Oh, you want your companion back? I see...", "lord_lend_companion_end", [
  ]],

  # dlga_lord_active_mission_1:lord_pretalk
  [anyone, "lord_active_mission_1", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 11),
  ], "{playername}, I must beg your patience, I still have need of your companion. Please return later when things have settled.", "lord_pretalk", [
  ]],

  # dlga_lord_active_mission_1:lord_active_mission_2
  [anyone, "lord_active_mission_1", [
  ], "Yes, have you made any progress on it?", "lord_active_mission_2", [
  ]],

  # dlga_lord_active_mission_2:lord_generic_mission_thank
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (check_quest_active, "qst_capture_prisoners"),
    (quest_slot_eq, qst_capture_prisoners, slot_quest_giver_troop, "$g_talk_troop"),
    (quest_get_slot, ":quest_target_amount", qst_capture_prisoners, slot_quest_target_amount),
    (quest_get_slot, ":quest_target_troop", qst_capture_prisoners, slot_quest_target_troop),
    (party_count_prisoners_of_type, ":count_prisoners", p_main_party, ":quest_target_troop"),
    (ge, ":count_prisoners", ":quest_target_amount"),
    (assign, reg1, ":quest_target_amount"),
    (str_store_troop_name_plural, s1, ":quest_target_troop"),
  ], "Indeed. I brought you {reg1} {s1} as prisoners.", "lord_generic_mission_thank", [
    (quest_get_slot, ":quest_target_amount", qst_capture_prisoners, slot_quest_target_amount),
    (quest_get_slot, ":quest_target_troop", qst_capture_prisoners, slot_quest_target_troop),
    (party_remove_prisoners, 0, ":quest_target_troop", ":quest_target_amount"),
    (party_add_prisoners, "$g_encountered_party", ":quest_target_troop", ":quest_target_amount"),
    (call_script, "script_finish_quest", qst_capture_prisoners, 100),
  ]],

  # dlga_lord_active_mission_2:capture_enemy_hero_thank
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 10),
    (assign, ":has_prisoner", 0),
    (quest_get_slot, ":quest_target_faction", qst_capture_enemy_hero, slot_quest_target_faction),
    (party_get_num_prisoner_stacks, ":num_stacks", p_main_party),
    (try_for_range, ":i_stack", 0, ":num_stacks"),
      (party_prisoner_stack_get_troop_id, ":stack_troop", p_main_party, ":i_stack"),
      (troop_is_hero, ":stack_troop"),
      (store_troop_faction, ":stack_faction", ":stack_troop"),
      (eq, ":quest_target_faction", ":stack_faction"),
      (troop_slot_eq, ":stack_troop", slot_troop_occupation, slto_kingdom_hero),
      (assign, ":has_prisoner", 1),
      (quest_set_slot, qst_capture_enemy_hero, slot_quest_target_troop, ":stack_troop"),
    (try_end),
    (eq, ":has_prisoner", 1),
    (str_store_faction_name, s13, ":quest_target_faction"),
  ], "Oh, indeed. I've captured a lord from {s13} for you.", "capture_enemy_hero_thank", [
  ]],

  # dlga_capture_enemy_hero_thank:capture_enemy_hero_thank_2
  [anyone, "capture_enemy_hero_thank", [
  ], "Many thanks, my friend. He will serve very well for a bargain. You've done a fine work here. Please accept these {reg5} denars for your help.", "capture_enemy_hero_thank_2", [
    (quest_get_slot, ":quest_target_troop", qst_capture_enemy_hero, slot_quest_target_troop),
    (quest_get_slot, ":quest_target_faction", qst_capture_enemy_hero, slot_quest_target_faction),
    (party_remove_prisoners, 0, ":quest_target_troop", 1),
    (store_relation, ":reln", "$g_encountered_party_faction", ":quest_target_faction"),
    (try_begin),
      (neg|ge, ":reln", 0),
      (party_add_prisoners, "$g_encountered_party", ":quest_target_troop", 1),
    (else_try),
      (troop_set_slot, ":quest_target_troop", slot_troop_prisoner_of_party, -1),
    (try_end),
    (quest_get_slot, ":reward", qst_capture_enemy_hero, slot_quest_gold_reward),
    (call_script, "script_troop_add_gold", 0, ":reward"),
    (add_xp_as_reward, 2500),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
    (call_script, "script_end_quest", qst_capture_enemy_hero),
  ]],

  # dlga_capture_enemy_hero_thank_2:lord_pretalk
  [anyone|plyr, "capture_enemy_hero_thank_2", [
  ], "Certainly, {s65}.", "lord_pretalk", [
  ]],

  # dlga_capture_enemy_hero_thank_2:lord_pretalk.1
  [anyone|plyr, "capture_enemy_hero_thank_2", [
  ], "It was nothing.", "lord_pretalk", [
  ]],

  # dlga_capture_enemy_hero_thank_2:lord_pretalk.2
  [anyone|plyr, "capture_enemy_hero_thank_2", [
  ], "Give me more of a challenge next time.", "lord_pretalk", [
  ]],

  # dlga_lord_active_mission_2:lord_raise_troops_thank
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 2),
    (quest_get_slot, ":quest_target_troop", ":lords_quest", slot_quest_target_troop),
    (quest_get_slot, ":quest_target_amount", ":lords_quest", slot_quest_target_amount),
    (party_count_companions_of_type, ":num_companions", p_main_party, ":quest_target_troop"),
    (ge, ":num_companions", ":quest_target_amount"),
    (assign, reg1, ":quest_target_amount"),
    (str_store_troop_name_plural, s13, ":quest_target_troop"),
  ], "Indeed. I have raised {reg1} {s13}. You can take them.", "lord_raise_troops_thank", [
    (quest_get_slot, ":quest_target_troop", qst_raise_troops, slot_quest_target_troop),
    (quest_get_slot, ":quest_target_amount", qst_raise_troops, slot_quest_target_amount),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 8),
    (party_remove_members, 0, ":quest_target_troop", ":quest_target_amount"),
    (call_script, "script_end_quest", qst_raise_troops),
    (troop_get_slot, ":cur_lords_party", "$g_talk_troop", slot_troop_leaded_party),
    (gt, ":cur_lords_party", 0),
    (party_add_members, ":cur_lords_party", ":quest_target_troop", ":quest_target_amount"),
  ]],

  # dlga_lord_raise_troops_thank:lord_raise_troops_thank_2
  [anyone, "lord_raise_troops_thank", [
  ], "These men may well turn the tide in my plans, {playername}. I am confident you've trained them well. My thanks and my compliments to you.", "lord_raise_troops_thank_2", [
  ]],

  # dlga_lord_raise_troops_thank_2:lord_pretalk
  [anyone|plyr, "lord_raise_troops_thank_2", [
  ], "Well, the lads are at your command now, sir. I am sure you will take good care of them.", "lord_pretalk", [
  ]],

  # dlga_lord_active_mission_2:lord_collect_taxes_success
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 5),
    (check_quest_succeeded, qst_collect_taxes),
    (eq, "$qst_collect_taxes_halve_taxes", 0),
    (quest_get_slot, ":quest_gold_reward", qst_collect_taxes, slot_quest_gold_reward),
    (store_mul, ":required_gold", ":quest_gold_reward", 8),
    (val_div, ":required_gold", 10),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", ":required_gold"),
    (assign, reg19, ":quest_gold_reward"),
    (quest_get_slot, ":quest_target_center", qst_collect_taxes, slot_quest_target_center),
    (str_store_party_name, s3, ":quest_target_center"),
  ], "Here are all the taxes from {s3}. It comes up to {reg19} denars.", "lord_collect_taxes_success", [
  ]],

  # dlga_lord_active_mission_2:lord_collect_taxes_half_success
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 5),
    (check_quest_succeeded, qst_collect_taxes),
    (eq, "$qst_collect_taxes_halve_taxes", 1),
    (quest_get_slot, ":quest_gold_reward", qst_collect_taxes, slot_quest_gold_reward),
    (store_mul, ":required_gold", ":quest_gold_reward", 95),
    (val_div, ":required_gold", 100),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", ":required_gold"),
    (assign, reg19, ":quest_gold_reward"),
    (quest_get_slot, ":quest_target_center", qst_collect_taxes, slot_quest_target_center),
    (str_store_party_name, s3, ":quest_target_center"),
  ], "Here are the taxes from {s3}. It comes up to {reg19} denars.", "lord_collect_taxes_half_success", [
  ]],

  # dlga_lord_active_mission_2:lord_collect_taxes_fail
  [anyone|plyr, "lord_active_mission_2", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 5),
    (check_quest_failed, qst_collect_taxes),
    (quest_get_slot, ":quest_gold_reward", qst_collect_taxes, slot_quest_gold_reward),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", ":quest_gold_reward"),
    (assign, reg19, ":quest_gold_reward"),
    (quest_get_slot, ":quest_target_center", qst_collect_taxes, slot_quest_target_center),
    (str_store_party_name, s3, ":quest_target_center"),
  ], "Unfortunately, a revolt broke up while I was collecting the taxes. I could only collect {reg19} denars.", "lord_collect_taxes_fail", [
  ]],

  # dlga_lord_collect_taxes_success:lord_pretalk
  [anyone, "lord_collect_taxes_success", [
    (quest_get_slot, ":total_revenue", qst_collect_taxes, slot_quest_gold_reward),
    (store_mul, ":owner_share", ":total_revenue", 8),
    (val_div, ":owner_share", 10),
    (assign, reg20, ":owner_share"),
    (store_sub, reg21, ":total_revenue", ":owner_share"),
  ], "Well done, {playername}, very well done indeed! You were truly the right {man/person} for the job. I promised you a fifth of the taxes, so that amounts to {reg21} denars. If you give me {reg20} denars, you may keep the difference. A good result for everyone, eh?", "lord_pretalk", [
    (troop_remove_gold, trp_player, reg20),
    (quest_set_slot, qst_collect_taxes, slot_quest_gold_reward, 0),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
    (call_script, "script_end_quest", qst_collect_taxes),
  ]],

  # dlga_lord_collect_taxes_half_success:lord_pretalk
  [anyone, "lord_collect_taxes_half_success", [
    (quest_get_slot, ":gold_reward", qst_collect_taxes, slot_quest_gold_reward),
    (val_mul, ":gold_reward", 95),
    (val_div, ":gold_reward", 100),
    (assign, reg20, ":gold_reward"),
  ], "What?! Is this some scheme of yours, {playername}? That's less than half the taxes I'm owed! You have let them get away with murder as well as my money. What a farce! You can forget the money I promised you, I'm taking {reg20} denars from what you collected, and you're lucky I'm leaving you a few coins for honour's sake.", "lord_pretalk", [
    (troop_remove_gold, trp_player, reg20),
    (quest_set_slot, qst_collect_taxes, slot_quest_gold_reward, 0),
    (call_script, "script_end_quest", qst_collect_taxes),
  ]],

  # dlga_lord_collect_taxes_fail:lord_pretalk
  [anyone, "lord_collect_taxes_fail", [
  ], "God, what a bloody mess you've gotten us into, {playername}.This could turn very ugly if I do not take immediate action.I certainly hope you're not here expecting to be paid for failure.Hand over my {reg19} denars, if you please, and end our business together.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (quest_get_slot, ":gold_reward", qst_collect_taxes, slot_quest_gold_reward),
    (troop_remove_gold, trp_player, ":gold_reward"),
    (quest_set_slot, qst_collect_taxes, slot_quest_gold_reward, 0),
    (call_script, "script_end_quest", qst_collect_taxes),
  ]],

  # dlga_lord_active_mission_2:lord_hunt_down_fugitive_success
  [anyone|plyr, "lord_active_mission_2", [
    (store_partner_quest, ":lords_quest"),
    (eq, ":lords_quest", 6),
    (check_quest_succeeded, qst_hunt_down_fugitive),
    (quest_get_slot, ":quest_target_center", qst_hunt_down_fugitive, slot_quest_target_center),
    (str_store_party_name, s3, ":quest_target_center"),
    (quest_get_slot, ":quest_target_dna", qst_hunt_down_fugitive, slot_quest_target_dna),
    (call_script, "script_get_name_from_dna_to_s50", ":quest_target_dna"),
    (str_store_string, s4, s50),
  ], "I found {s4} hiding at {s3} and gave him his punishment.", "lord_hunt_down_fugitive_success", [
  ]],

  # dlga_lord_active_mission_2:lord_hunt_down_fugitive_fail
  [anyone|plyr, "lord_active_mission_2", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 6),
    (check_quest_failed, qst_hunt_down_fugitive),
  ], "I'm afraid he got away.", "lord_hunt_down_fugitive_fail", [
  ]],

  # dlga_lord_hunt_down_fugitive_success:lord_hunt_down_fugitive_success_2
  [anyone, "lord_hunt_down_fugitive_success", [
  ], "And we'll all be a lot better off without him! Thank you, {playername}, for removing this long-festering thorn from my side. 'Tis good to know you can be trusted to handle things with an appropriate level of tactfulness. A bounty I promised, and a bounty you shall have. 300 denars and not a copper less!", "lord_hunt_down_fugitive_success_2", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (add_xp_as_reward, 600),
    (else_try),
      (add_xp_as_reward, 300),
    (try_end),
  ]],

  # dlga_lord_hunt_down_fugitive_success_2:lord_hunt_down_fugitive_reward_accept
  [anyone|plyr, "lord_hunt_down_fugitive_success_2", [
  ], "Let me take the money, {s65}. Thank you.", "lord_hunt_down_fugitive_reward_accept", [
  ]],

  # dlga_lord_hunt_down_fugitive_success_2:lord_hunt_down_fugitive_reward_reject
  [anyone|plyr, "lord_hunt_down_fugitive_success_2", [
  ], "This is blood money. I can't accept it.", "lord_hunt_down_fugitive_reward_reject", [
  ]],

  # dlga_lord_hunt_down_fugitive_reward_accept:lord_pretalk
  [anyone, "lord_hunt_down_fugitive_reward_accept", [
  ], "Of course, {playername}. Here you are. Once again, you've my thanks for ridding me of that {s44}.", "lord_pretalk", [
    (troop_get_slot, ":reputation_type", "$g_talk_troop", slot_lord_reputation_type),
    (val_add, ":reputation_type", "str_lord_insult_default"),
    (str_store_string, s44, ":reputation_type"),
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (call_script, "script_troop_add_gold", 0, 600),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 4),
      (call_script, "script_end_quest", qst_hunt_down_fugitive),
    (else_try),
      (call_script, "script_troop_add_gold", 0, 300),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
      (call_script, "script_end_quest", qst_hunt_down_fugitive),
    (try_end),
  ]],

  # dlga_lord_hunt_down_fugitive_reward_reject:lord_pretalk
  [anyone, "lord_hunt_down_fugitive_reward_reject", [
  ], "You are a {man/woman} for whom justice is its own reward, eh? As you wish it, {playername}, as you wish it. An honourable sentiment, to be true. Regardless, you've my thanks for ridding me of that {s44}.", "lord_pretalk", [
    (troop_get_slot, ":insult_string", "$g_talk_troop", slot_lord_reputation_type),
    (val_add, ":insult_string", "str_lord_insult_default"),
    (str_store_string, s44, ":insult_string"),
    (call_script, "script_change_player_honor", 3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (call_script, "script_end_quest", qst_hunt_down_fugitive),
  ]],

  # dlga_lord_hunt_down_fugitive_fail:lord_pretalk
  [anyone, "lord_hunt_down_fugitive_fail", [
  ], "It is a sad day when that {s44} manages to avoid the hand of justice yet again. I thought you would be able to do this, {playername}. Clearly I was wrong.", "lord_pretalk", [
    (troop_get_slot, ":insult_string", "$g_talk_troop", slot_lord_reputation_type),
    (val_add, ":insult_string", "str_lord_insult_default"),
    (str_store_string, s44, ":insult_string"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (call_script, "script_end_quest", qst_hunt_down_fugitive),
  ]],

  # dlga_lord_active_mission_2:lord_active_mission_3
  [anyone|plyr, "lord_active_mission_2", [
  ], "I am still working on it.", "lord_active_mission_3", [
  ]],

  # dlga_lord_active_mission_2:lord_mission_failed
  [anyone|plyr, "lord_active_mission_2", [
  ], "I am afraid I won't be able to do this quest.", "lord_mission_failed", [
  ]],

  # dlga_lord_active_mission_3:lord_pretalk
  [anyone, "lord_active_mission_3", [
  ], "Good. Remember, I am counting on you.", "lord_pretalk", [
  ]],

  # dlga_lord_mission_failed:lord_pretalk
  [anyone, "lord_mission_failed", [
  ], "{s43}", "lord_pretalk", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_mission_failed_default"),
    (store_partner_quest, ":partner_quest"),
    (call_script, "script_abort_quest", ":partner_quest", 1),
  ]],

  # dlga_lord_suggest_action_ask:lord_suggest_action
  [anyone, "lord_suggest_action_ask", [
  ], "What do you suggest?", "lord_suggest_action", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_join_faction
  [anyone|plyr, "lord_suggest_action", [
  ], "I want to join your faction.", "lord_suggest_join_faction", [
  ]],

  # dlga_lord_suggest_join_faction:lord_give_oath_5
  [anyone, "lord_suggest_join_faction", [
  ], "Alright then.", "lord_give_oath_5", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_learn_party_id
  [anyone|plyr, "lord_suggest_action", [
  ], "Cheat:I want to know your leaded party ID.", "lord_suggest_learn_party_id", [
  ]],

  # dlga_lord_suggest_learn_party_id:lord_pretalk
  [anyone, "lord_suggest_learn_party_id", [
    (troop_get_slot, reg0, "$g_talk_troop", slot_troop_leaded_party),
  ], "It is {reg0}.", "lord_pretalk", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_become_marshall
  [anyone|plyr, "lord_suggest_action", [
    (eq, "$players_kingdom", "$g_talk_troop_faction"),
  ], "I want to be your kingdom's marshall.", "lord_suggest_become_marshall", [
  ]],

  # dlga_lord_suggest_become_marshall:lord_pretalk
  [anyone, "lord_suggest_become_marshall", [
  ], "Alright then.", "lord_pretalk", [
    (faction_set_slot, "$g_talk_troop_faction", slot_faction_marshall, 0),
    (faction_set_slot, "$g_talk_troop_faction", slot_faction_ai_state, 0),
    (assign, "$g_recalculate_ais", 1),
  ]],

  # dlga_lord_suggest_action:lord_suggest_attack_enemy_castle
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Let us attack an enemy town or castle.", "lord_suggest_attack_enemy_castle", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_go_to_friendly_town
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Let us return back to a friendly town.", "lord_suggest_go_to_friendly_town", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_attack_enemy_party
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Let us attack an enemy war party.", "lord_suggest_attack_enemy_party", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_lift_siege
  [anyone|plyr, "lord_suggest_action", [
    (eq, "$talk_context", tc_siege_commander),
  ], "Let us lift this siege.", "lord_suggest_lift_siege", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_follow_me
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Follow me.", "lord_suggest_follow_me", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_follow_other
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Follow someone.", "lord_suggest_follow_other", [
  ]],

  # dlga_lord_suggest_action:lord_suggest_raid_village
  [anyone|plyr, "lord_suggest_action", [
    (neg|eq, "$talk_context", tc_siege_commander),
  ], "Raid a village.", "lord_suggest_raid_village", [
  ]],

  # dlga_lord_suggest_action:lord_pretalk
  [anyone|plyr, "lord_suggest_action", [
  ], "Like me.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 20),
  ]],

  # dlga_lord_suggest_lift_siege:close_window
  [anyone, "lord_suggest_lift_siege", [
  ], "As you wish, {playername}.", "close_window", [
    (call_script, "script_party_set_ai_state", "$g_talk_troop_party", -1),
    (party_leave_cur_battle, "$g_talk_troop_party"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_suggest_go_to_friendly_town:lord_suggest_go_to_friendly_town2
  [anyone, "lord_suggest_go_to_friendly_town", [
  ], "Hmm. Which town or castle do you suggest we go to?", "lord_suggest_go_to_friendly_town2", [
  ]],

  # dlga_lord_suggest_go_to_friendly_town2:lord_suggest_go_to_friendly_town3
  [anyone|plyr|repeat_for_parties, "lord_suggest_go_to_friendly_town2", [
    (store_repeat_object, ":repeat_object"),
    (this_or_next|party_slot_eq, ":repeat_object", slot_party_type, spt_castle),
    (party_slot_eq, ":repeat_object", slot_party_type, spt_town),
    (neg|eq, ":repeat_object", "$g_encountered_party"),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", "$g_talk_troop_faction"),
    (str_store_party_name, s1, ":repeat_object"),
  ], "{s1}", "lord_suggest_go_to_friendly_town3", [
    (store_repeat_object, "$town_suggested_to_go_to"),
  ]],

  # dlga_lord_suggest_go_to_friendly_town2:lord_pretalk
  [anyone|plyr, "lord_suggest_go_to_friendly_town2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_suggest_go_to_friendly_town3:lord_pretalk
  [anyone, "lord_suggest_go_to_friendly_town3", [
    (str_store_party_name, s1, "$town_suggested_to_go_to"),
  ], "Very well, we go to {s1}.", "lord_pretalk", [
    (call_script, "script_party_set_ai_state", "$g_talk_troop_party", 7, "$town_suggested_to_go_to"),
  ]],

  # dlga_lord_suggest_attack_enemy_party:lord_suggest_attack_enemy_party2
  [anyone, "lord_suggest_attack_enemy_party", [
  ], "Hmm. Which party do you suggest we attack?", "lord_suggest_attack_enemy_party2", [
  ]],

  # dlga_lord_suggest_attack_enemy_party2:lord_suggest_attack_enemy_party3
  [anyone|plyr|repeat_for_parties, "lord_suggest_attack_enemy_party2", [
    (store_repeat_object, ":party_no"),
    (party_slot_eq, ":party_no", slot_party_type, spt_kingdom_hero_party),
    (party_is_active, ":party_no"),
    (store_faction_of_party, ":party_faction", ":party_no"),
    (store_relation, ":party_relation", ":party_faction", "$g_talk_troop_faction"),
    (neg|gt, ":party_relation", -10),
    (call_script, "script_get_closest_walled_center", ":party_no"),
    (assign, ":center_no", reg0),
    (str_store_party_name, s3, ":center_no"),
    (str_store_faction_name, s2, ":party_faction"),
    (str_store_party_name, s1, ":party_no"),
  ], "{s1} of {s2} around {s3}", "lord_suggest_attack_enemy_party3", [
    (store_repeat_object, "$suggested_to_attack_party"),
  ]],

  # dlga_lord_suggest_attack_enemy_party2:lord_pretalk
  [anyone|plyr, "lord_suggest_attack_enemy_party2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_suggest_attack_enemy_party3:lord_pretalk
  [anyone, "lord_suggest_attack_enemy_party3", [
    (str_store_party_name, s1, "$suggested_to_attack_party"),
  ], "As you wish, we will attack {s1}.", "lord_pretalk", [
    (call_script, "script_party_set_ai_state", "$g_talk_troop_party", 10, "$suggested_to_attack_party"),
  ]],

  # dlga_lord_suggest_attack_enemy_castle:lord_suggets_attack_enemy_castle2
  [anyone, "lord_suggest_attack_enemy_castle", [
  ], "Hmm. Which one do you suggest we attack?", "lord_suggets_attack_enemy_castle2", [
  ]],

  # dlga_lord_suggets_attack_enemy_castle2:lord_suggets_attack_enemy_castle3
  [anyone|plyr|repeat_for_parties, "lord_suggets_attack_enemy_castle2", [
    (store_repeat_object, ":repeat_object"),
    (this_or_next|party_slot_eq, ":repeat_object", slot_party_type, spt_castle),
    (party_slot_eq, ":repeat_object", slot_party_type, spt_town),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (store_relation, ":relation", ":faction_no", "$g_talk_troop_faction"),
    (neg|gt, ":relation", -10),
    (str_store_faction_name, s2, ":faction_no"),
    (str_store_party_name, s1, ":repeat_object"),
  ], "{s1} of {s2}", "lord_suggets_attack_enemy_castle3", [
    (store_repeat_object, "$suggested_to_attack_center"),
  ]],

  # dlga_lord_suggets_attack_enemy_castle2:lord_pretalk
  [anyone|plyr, "lord_suggets_attack_enemy_castle2", [
  ], "Never mind my lord.", "lord_pretalk", [
  ]],

  # dlga_lord_suggets_attack_enemy_castle3:lord_pretalk
  [anyone, "lord_suggets_attack_enemy_castle3", [
    (str_store_party_name, s1, "$suggested_to_attack_center"),
  ], "That should be possible. Very well, we'll attack {s1}.", "lord_pretalk", [
    (call_script, "script_party_set_ai_state", "$g_talk_troop_party", 1, "$suggested_to_attack_center"),
  ]],

  # dlga_lord_suggest_raid_village:lord_suggest_raid_village_2
  [anyone, "lord_suggest_raid_village", [
  ], "Hmm. Which village do you suggest we attack?", "lord_suggest_raid_village_2", [
  ]],

  # dlga_lord_suggest_raid_village_2:lord_suggest_raid_village_3
  [anyone|plyr|repeat_for_parties, "lord_suggest_raid_village_2", [
    (store_repeat_object, ":repeat_object"),
    (party_slot_eq, ":repeat_object", slot_party_type, spt_village),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (store_relation, ":relation", ":faction_no", "$g_talk_troop_faction"),
    (neg|gt, ":relation", -10),
    (str_store_faction_name, s2, ":faction_no"),
    (str_store_party_name, s1, ":repeat_object"),
  ], "{s1} of {s2}", "lord_suggest_raid_village_3", [
    (store_repeat_object, "$suggested_to_attack_center"),
  ]],

  # dlga_lord_suggest_raid_village_2:lord_pretalk
  [anyone|plyr, "lord_suggest_raid_village_2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_suggest_raid_village_3:lord_pretalk
  [anyone, "lord_suggest_raid_village_3", [
    (str_store_party_name, s1, "$suggested_to_attack_center"),
  ], "That should be possible. Very well, we'll attack {s1}.", "lord_pretalk", [
    (call_script, "script_party_set_ai_state", "$g_talk_troop_party", 5, "$suggested_to_attack_center"),
  ]],

  # dlga_lord_suggest_follow_me:lord_pretalk
  [anyone, "lord_suggest_follow_me", [
  ], "Aye, I'll follow you.", "lord_pretalk", [
    (party_set_slot, "$g_talk_troop_party", slot_party_commander_party, 0),
    (call_script, "script_party_decide_next_ai_state_under_command", "$g_talk_troop_party"),
  ]],

  # dlga_lord_suggest_follow_other:lord_suggest_follow_other_2
  [anyone, "lord_suggest_follow_other", [
  ], "Who do you want me to follow?", "lord_suggest_follow_other_2", [
  ]],

  # dlga_lord_suggest_follow_other_2:lord_suggest_follow_other_3
  [anyone|plyr|repeat_for_parties, "lord_suggest_follow_other_2", [
    (store_repeat_object, ":repeat_object"),
    (party_slot_eq, ":repeat_object", slot_party_type, spt_kingdom_hero_party),
    (neg|eq, ":repeat_object", "$g_talk_troop"),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", "$g_talk_troop_faction"),
    (str_store_party_name, s1, ":repeat_object"),
  ], "{s1}", "lord_suggest_follow_other_3", [
    (store_repeat_object, "$town_suggested_to_go_to"),
  ]],

  # dlga_lord_suggest_follow_other_2:lord_pretalk
  [anyone|plyr, "lord_suggest_follow_other_2", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_lord_suggest_follow_other_3:lord_pretalk
  [anyone, "lord_suggest_follow_other_3", [
    (str_store_party_name, s1, "$town_suggested_to_go_to"),
  ], "As you wish, I shall be accompanying {s1}.", "lord_pretalk", [
    (party_set_slot, "$g_talk_troop_party", slot_party_commander_party, "$town_suggested_to_go_to"),
    (call_script, "script_party_decide_next_ai_state_under_command", "$g_talk_troop_party"),
  ]],

  # dlga_lord_suggest_action:lord_pretalk.1
  [anyone|plyr, "lord_suggest_action", [
  ], "Nothing, {s65}. It's not important.", "lord_pretalk", [
  ]],

  # dlga_lord_request_mission_ask:lord_propose_mercenary
  [anyone|auto_proceed, "lord_request_mission_ask", [
    (eq, "$players_kingdom", 0),
    (ge, "$g_talk_troop_faction_relation", 0),
    (ge, "$g_talk_troop_relation", 0),
    (troop_slot_ge, trp_player, slot_troop_renown, 30),
    (neg|faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
    (faction_get_slot, ":last_offer_time", "$g_talk_troop_faction", slot_faction_last_mercenary_offer_time),
    (assign, ":num_enemies", 0),
    (try_for_range, ":faction_no", kingdoms_begin, kingdoms_end),
      (faction_slot_eq, "$g_talk_troop_faction", slot_faction_state, sfs_active),
      (store_relation, ":reln", "$g_talk_troop_faction", ":faction_no"),
      (neg|ge, ":reln", 0),
      (val_add, ":num_enemies", 1),
    (try_end),
    (ge, ":num_enemies", 1),
    (store_current_hours, ":cur_hours"),
    (store_add, ":week_past_last_offer_time", ":last_offer_time", 168),
    (val_add, ":last_offer_time", 24),
    (ge, ":cur_hours", ":last_offer_time"),
    (store_random_in_range, ":rand", 0, 100),
    (this_or_next|neg|ge, ":rand", 20),
    (ge, ":cur_hours", ":week_past_last_offer_time"),
  ], "Warning: This line should never display.", "lord_propose_mercenary", [
    (store_current_hours, ":cur_hours"),
    (faction_set_slot, "$g_talk_troop_faction", slot_faction_last_mercenary_offer_time, ":cur_hours"),
  ]],

  # dlga_lord_propose_mercenary:lord_mercenary_service
  [anyone, "lord_propose_mercenary", [
    (call_script, "script_party_calculate_strength", 0, 0),
    (assign, ":offer_value", reg0),
    (val_add, ":offer_value", 100),
    (call_script, "script_round_value", ":offer_value"),
    (assign, ":offer_value", reg0),
    (assign, "$temp", ":offer_value"),
    (faction_get_slot, ":faction_leader", "$g_talk_troop_faction", slot_faction_leader),
    (neg|eq, ":faction_leader", "$g_talk_troop"),
    (str_store_faction_name, s9, "$g_talk_troop_faction"),
    (str_store_troop_name, s10, ":faction_leader"),
  ], "As it happens, {playername}, I promised {s10} that I would hire a company of mercenaries for an upcoming campaign. What do you say to entering the service of {s9} as a mercenary captain? I've no doubt that you would be up to the task.", "lord_mercenary_service", [
  ]],

  # dlga_lord_mercenary_service:lord_mercenary_service_reject
  [anyone|plyr, "lord_mercenary_service", [
  ], "I'm not interested, thank you.", "lord_mercenary_service_reject", [
  ]],

  # dlga_lord_mercenary_service:lord_mercenary_service_accept
  [anyone|plyr, "lord_mercenary_service", [
  ], "Aye, I'll join {s9}.", "lord_mercenary_service_accept", [
  ]],

  # dlga_lord_mercenary_service:lord_mercenary_elaborate_pay
  [anyone|plyr, "lord_mercenary_service", [
  ], "I'm interested. Please tell me more.", "lord_mercenary_elaborate_pay", [
  ]],

  # dlga_lord_mercenary_service_accept:lord_mercenary_service_verify
  [anyone, "lord_mercenary_service_accept", [
    (str_store_faction_name, s9, "$g_talk_troop_faction"),
  ], "Perfect. Of course you shall have to make a formal declaration of allegiance, and give your oath that you and your company will remain in service to {s9} for a period of no less than three months.", "lord_mercenary_service_verify", [
  ]],

  # dlga_lord_mercenary_service_verify:lord_mercenary_service_verify_2
  [anyone|plyr, "lord_mercenary_service_verify", [
  ], "As you wish. Your enemies are my enemies.", "lord_mercenary_service_verify_2", [
  ]],

  # dlga_lord_mercenary_service_verify:lord_mercenary_service_reject
  [anyone|plyr, "lord_mercenary_service_verify", [
  ], "On second thought, forget it.", "lord_mercenary_service_reject", [
  ]],

  # dlga_lord_mercenary_service_verify_2:lord_mercenary_service_accept_3
  [anyone, "lord_mercenary_service_verify_2", [
  ], "That will do. You've made a wise choice, my friend. {s9} does well by its loyal fighters, you will receive many rewards for your service.", "lord_mercenary_service_accept_3", [
    (call_script, "script_troop_add_gold", 0, "$temp"),
    (store_current_hours, ":cur_hours"),
    (store_add, "$mercenary_service_next_pay_time", ":cur_hours", 168),
    (assign, "$mercenary_service_accumulated_pay", 0),
    (store_current_day, ":cur_day"),
    (store_add, "$mercenary_service_next_renew_day", ":cur_day", 90),
    (call_script, "script_player_join_faction", "$g_talk_troop_faction"),
    (str_store_faction_name, s9, "$g_talk_troop_faction"),
  ]],

  # dlga_lord_mercenary_service_accept_3:lord_pretalk
  [anyone, "lord_mercenary_service_accept_3", [
  ], "Now, I suggest you prepare for a serious campaign. Train and equip your soldiers as best you can in the meantime, and respond quickly when you are summoned for duty.", "lord_pretalk", [
  ]],

  # dlga_lord_mercenary_service_reject:lord_pretalk
  [anyone, "lord_mercenary_service_reject", [
    (str_store_faction_name, s9, "$g_talk_troop_faction"),
  ], "I'm very sorry to hear that. You'll find no better place than {s9}, be sure of that.", "lord_pretalk", [
  ]],

  # dlga_lord_mercenary_elaborate_pay:lord_mercenary_elaborate_1
  [anyone, "lord_mercenary_elaborate_pay", [
    (assign, reg12, "$temp"),
  ], "I can offer you a contract for three months. At the end of those three, it can be extended month by month. An initial sum of {reg12} denars will be paid to you to seal the contract. After that, you'll receive wages from {s10} each week, according to the number and quality of the soldiers in your company. You still have your rights to battlefield loot and salvage, as well as any prisoners you capture. War can be very profitable at times...", "lord_mercenary_elaborate_1", [
    (faction_get_slot, ":leader", "$g_talk_troop_faction", slot_faction_leader),
    (str_store_troop_name, s10, ":leader"),
  ]],

  # dlga_lord_mercenary_service_elaborate_duty:lord_mercenary_elaborate_1
  [anyone, "lord_mercenary_service_elaborate_duty", [
  ], "Duties... There are only a few, none of them difficult. The very first thing is to declare your allegiance. An oath of loyalty to our cause. Once that's done, you shall be required to fulfill certain responsibilities. You'll participate in military campaigns, fulfill any duties given to you by your commanders, and most of all you shall attack the enemies of our kingdom wherever you might find them.", "lord_mercenary_elaborate_1", [
    (faction_get_slot, ":leader", "$g_talk_troop_faction", slot_faction_leader),
    (str_store_troop_name, s10, ":leader"),
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_service_elaborate_duty
  [anyone|plyr, "lord_mercenary_elaborate_1", [
  ], "And what about my duties as a mercenary?", "lord_mercenary_service_elaborate_duty", [
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_elaborate_castle
  [anyone|plyr, "lord_mercenary_elaborate_1", [
  ], "Can I hold on to any castles I take?", "lord_mercenary_elaborate_castle", [
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_elaborate_banner
  [anyone|plyr, "lord_mercenary_elaborate_1", [
    (neg|troop_slot_ge, trp_player, slot_troop_banner_scene_prop, 1),
  ], "Can I fly my own banner?", "lord_mercenary_elaborate_banner", [
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_elaborate_pay
  [anyone|plyr, "lord_mercenary_elaborate_1", [
  ], "How much will you pay me for my service?", "lord_mercenary_elaborate_pay", [
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_service_accept
  [anyone|plyr, "lord_mercenary_elaborate_1", [
  ], "Sounds good. I wish to enter your service as a mercenary.", "lord_mercenary_service_accept", [
  ]],

  # dlga_lord_mercenary_elaborate_1:lord_mercenary_service_reject
  [anyone|plyr, "lord_mercenary_elaborate_1", [
  ], "Apologies, my sword is not for hire.", "lord_mercenary_service_reject", [
  ]],

  # dlga_lord_mercenary_elaborate_castle:lord_mercenary_elaborate_1
  [anyone, "lord_mercenary_elaborate_castle", [
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "Only my loyal vassals can own lands and castles in my realm. A mercenary can not be trusted with such a responsibility. However, after serving for some time, you can swear homage to me and become my vassal. Then you will be rewarded with a fief.", "lord_mercenary_elaborate_1", [
  ]],

  # dlga_lord_mercenary_elaborate_castle:lord_mercenary_elaborate_1.1
  [anyone, "lord_mercenary_elaborate_castle", [
  ], "Only loyal vassals of {s10} can own lands and castles. You understand, a simple mercenary cannot be trusted with such responsibility. However, after serving for some time, you may earn the right to swear homage to {s10} and become his vassal. Then you would be rewarded with a fief.", "lord_mercenary_elaborate_1", [
  ]],

  # dlga_lord_mercenary_elaborate_banner:lord_mercenary_elaborate_1
  [anyone, "lord_mercenary_elaborate_banner", [
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "Only my noble vassals have the honour of carrying their own banners. However, after some time in mercenary service, you may earn the opportunity to swear homage to me and become my vassal, gaining the right to choose a banner of your own and fight under it in battle.", "lord_mercenary_elaborate_1", [
  ]],

  # dlga_lord_mercenary_elaborate_banner:lord_mercenary_elaborate_1.1
  [anyone, "lord_mercenary_elaborate_banner", [
  ], "Only noble vassals of {s10} have the honour of carrying their own banners. However, after some time of mercenary service, perhaps you can earn the opportunity to swear homage to {s10} and become his vassal, gaining the right to choose a banner of your own and fight under it in battle.", "lord_mercenary_elaborate_1", [
  ]],

  # dlga_lord_request_mission_ask:lord_pretalk
  [anyone, "lord_request_mission_ask", [
    (store_partner_quest, ":partner_quest"),
    (ge, ":partner_quest", 0),
  ], "You still haven't finished the last job I gave you, {playername}. You should be working on that, not asking me for other things to do.", "lord_pretalk", [
  ]],

  # dlga_lord_request_mission_ask:lord_pretalk.1
  [anyone, "lord_request_mission_ask", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ], "I don't have any other jobs for you right now.", "lord_pretalk", [
  ]],

  # dlga_lord_request_mission_ask:lord_tell_mission
  [anyone|auto_proceed, "lord_request_mission_ask", [
  ], "A task?", "lord_tell_mission", [
    (call_script, "script_get_random_quest", "$g_talk_troop"),
    (assign, "$random_quest_no", reg0),
  ]],

  # dlga_lord_tell_mission:lord_mission_deliver_message
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 0),
  ], "I need to send a letter to {s13} who should be currently at {s4}. If you will be heading towards there, would you deliver it to him? The letter needs to be in his hands in 30 days.", "lord_mission_deliver_message", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s4, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to take a message to {s13}. {s13} was believed to be at {s4} when you were given this quest."),
  ]],

  # dlga_lord_mission_deliver_message:lord_mission_deliver_message_accepted
  [anyone|plyr, "lord_mission_deliver_message", [
  ], "Certainly, I intend to pass by {s4} and it would be no trouble.", "lord_mission_deliver_message_accepted", [
  ]],

  # dlga_lord_mission_deliver_message:lord_mission_deliver_message_rejected
  [anyone|plyr, "lord_mission_deliver_message", [
  ], "I doubt I'll be seeing {s13} anytime soon, {s65}. You'd best send it with someone else.", "lord_mission_deliver_message_rejected", [
  ]],

  # dlga_lord_mission_deliver_message:lord_mission_deliver_message_rejected_rudely
  [anyone|plyr, "lord_mission_deliver_message", [
  ], "I am no errand boy, sir. Hire a courier for your trivialities.", "lord_mission_deliver_message_rejected_rudely", [
  ]],

  # dlga_lord_mission_deliver_message_accepted:close_window
  [anyone, "lord_mission_deliver_message_accepted", [
  ], "I appreciate it, {playername}. Here's the letter, and a small sum to cover your travel expenses. Give my regards to {s13} when you see him.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_troop_add_gold", 0, 30),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_deliver_message_rejected:lord_pretalk
  [anyone, "lord_mission_deliver_message_rejected", [
  ], "Ah, all right then. Well, I am sure I will find someone else.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_mission_deliver_message_rejected_rudely:lord_mission_deliver_message_rejected_rudely_2
  [anyone, "lord_mission_deliver_message_rejected_rudely", [
  ], "Hm, is this how you respond to a polite request for a small favor? A poor show, {playername}. I didn't know you would take offence.", "lord_mission_deliver_message_rejected_rudely_2", [
  ]],

  # dlga_lord_mission_deliver_message_rejected_rudely_2:lord_mission_deliver_message_rejected_rudely_3
  [anyone|plyr, "lord_mission_deliver_message_rejected_rudely_2", [
  ], "Then you shall know better from now on.", "lord_mission_deliver_message_rejected_rudely_3", [
  ]],

  # dlga_lord_mission_deliver_message_rejected_rudely_2:lord_mission_deliver_message_accepted
  [anyone|plyr, "lord_mission_deliver_message_rejected_rudely_2", [
  ], "Forgive my temper, {s65}. I'll deliver your letter.", "lord_mission_deliver_message_accepted", [
  ]],

  # dlga_lord_mission_deliver_message_rejected_rudely_3:close_window
  [anyone, "lord_mission_deliver_message_rejected_rudely_3", [
  ], "All right. I will remember that.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -4),
    (quest_set_slot, "$random_quest_no", slot_quest_dont_give_again_remaining_days, 150),
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_deliver_message.1
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 1),
  ], "I need to deliver a letter to {s13} of {s15}, who must be at {s4} currently. If you are going towards there, would you deliver my letter to him? The letter needs to reach him in 40 days.", "lord_mission_deliver_message", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s4, ":quest_target_center"),
    (store_troop_faction, ":target_faction", ":quest_target_troop"),
    (str_store_faction_name_link, s15, ":target_faction"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to take a message to {s13} of {s15}. {s13} was believed to be at {s4} when you were given this quest."),
  ]],

  # dlga_lord_tell_mission:lord_mission_told
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 3),
  ], "There is a small thing... My {s17} {s13} is due for a visit to her relatives at {s14}. The visit has been postponed several times already with all the trouble on the roads, but this time she is adamant about going. So, I want to at least make sure she's well-guarded. I trust you well, {playername} so I would be very grateful if you could escort her to {s14} and make sure she arrives safe and sound.", "lord_mission_told", [
    (quest_get_slot, ":quest_object_troop", "$random_quest_no", slot_quest_object_troop),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (try_begin),
      (troop_slot_eq, "$g_talk_troop", slot_troop_daughter, ":quest_object_troop"),
      (str_store_string, s17, "str_daughter"),
    (else_try),
      (str_store_string, s17, "str_wife"),
    (try_end),
    (str_store_troop_name_link, s11, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_object_troop"),
    (str_store_party_name_link, s14, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} asked you to escort his {s17} {s13} to {s14}."),
  ]],

  # dlga_lord_tell_mission:lord_mission_deal_with_bandits_told
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 4),
  ], "A group of bandits have taken refuge in my village of {s1}. They are plundering nearby farms, and getting rich and fat stealing my taxes and feasting on my cattle.I'd like nothing better than to go out there and teach them a lesson, but I have my hands full at the moment, so I can't do anything about it.", "lord_mission_deal_with_bandits_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s15, ":quest_target_center"),
    (str_store_troop_name_link, s13, "$g_talk_troop"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s13} asked you to deal with the bandits who are occupying the village of {s15} and then report back to him."),
  ]],

  # dlga_lord_mission_deal_with_bandits_told:lord_mission_deal_with_bandits_accepted
  [anyone|plyr, "lord_mission_deal_with_bandits_told", [
  ], "Worry not, I can go to {s1} and deal with these scum for you.", "lord_mission_deal_with_bandits_accepted", [
  ]],

  # dlga_lord_mission_deal_with_bandits_told:lord_mission_deal_with_bandits_rejected
  [anyone|plyr, "lord_mission_deal_with_bandits_told", [
  ], "You shall have to find help elsewhere, I am too busy.", "lord_mission_deal_with_bandits_rejected", [
  ]],

  # dlga_lord_mission_deal_with_bandits_accepted:close_window
  [anyone, "lord_mission_deal_with_bandits_accepted", [
  ], "Will you do that? Know that, I will be grateful to you. Here is some money for the expenses of your campaign. Make an example of those {s44}s.", "close_window", [
    (troop_get_slot, ":insult_string", "$g_talk_troop", slot_lord_reputation_type),
    (val_add, ":insult_string", "str_lord_insult_default"),
    (str_store_string, s44, ":insult_string"),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_troop_add_gold", 0, 200),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_deal_with_bandits_rejected:lord_pretalk
  [anyone, "lord_mission_deal_with_bandits_rejected", [
  ], "Ah... Very well then, forget I brought it up.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_raise_troops
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 2),
  ], "No lord should have to admit this, {playername}, but I was inspecting my soldiers the other day and there are men here who don't know which end of a sword to hold. {s44} You are a warrior of renown, {playername}. Will you train some troops for me? I would be grateful to you.", "lord_tell_mission_raise_troops", [
    (troop_get_slot, ":reputation_type", "$g_talk_troop", slot_lord_reputation_type),
    (val_add, ":reputation_type", "str_troop_train_request_default"),
    (str_store_string, s44, ":reputation_type"),
  ]],

  # dlga_lord_tell_mission_raise_troops:lord_tell_mission_raise_troops_2
  [anyone|plyr, "lord_tell_mission_raise_troops", [
  ], "How many men do you need?", "lord_tell_mission_raise_troops_2", [
  ]],

  # dlga_lord_tell_mission_raise_troops_2:lord_mission_raise_troops_told
  [anyone, "lord_tell_mission_raise_troops_2", [
  ], "If you can raise {reg1} {s14} and bring them to me, that will probably be enough.", "lord_mission_raise_troops_told", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (quest_get_slot, reg1, "$random_quest_no", slot_quest_target_amount),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name_plural, s14, ":quest_target_troop"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to raise {reg1} {s14} and bring them to him."),
  ]],

  # dlga_lord_mission_raise_troops_told:lord_mission_raise_troops_accepted
  [anyone|plyr, "lord_mission_raise_troops_told", [
    (quest_get_slot, reg1, "$random_quest_no", slot_quest_target_amount),
  ], "Of course, {s65}. Give me {reg1} fresh recruits and I'll train them to be {s14}.", "lord_mission_raise_troops_accepted", [
  ]],

  # dlga_lord_mission_raise_troops_told:lord_mission_raise_troops_rejected
  [anyone|plyr, "lord_mission_raise_troops_told", [
  ], "I am too busy these days to train anyone.", "lord_mission_raise_troops_rejected", [
  ]],

  # dlga_lord_mission_raise_troops_accepted:close_window
  [anyone, "lord_mission_raise_troops_accepted", [
  ], "You've taken a weight off my shoulders, {playername}. I shall tell my sergeants to send you the recruits and attach them to your command. Also, I'll advance you some money to help with expenses. Here, this purse should do it. Thank you for your help.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_troop_add_gold", 0, 100),
    (quest_get_slot, ":recruit_troop", "$random_quest_no", slot_quest_object_troop),
    (quest_get_slot, ":num_recruits", "$random_quest_no", slot_quest_target_amount),
    (party_add_members, "p_main_party", ":recruit_troop", ":num_recruits"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_raise_troops_rejected:lord_pretalk
  [anyone, "lord_mission_raise_troops_rejected", [
  ], "Oh, of course. I had expected as much. Well, good luck to you then.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_collect_taxes_told
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 5),
    (assign, reg9, 0),
    (try_begin),
      (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
      (party_slot_eq, ":quest_target_center", slot_party_type, spt_town),
      (assign, reg9, 1),
    (try_end),
  ], "You probably know that I am the lord of the {reg9?town:village} of {s3}. However, it has been months since {s3} has delivered the taxes and rents due me as its rightful lord. Apparently the populace there has grown unruly lately and I need someone to go there and remind them of their obligations. And to . . . persuade them if they won't listen. If you go there and raise the taxes they owe me, I will grant you one-fifth of everything you collect.", "lord_mission_collect_taxes_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to collect taxes from {s3}. He offered to leave you one-fifth of all the money you collect there."),
  ]],

  # dlga_lord_mission_collect_taxes_told:lord_mission_collect_taxes_accepted
  [anyone|plyr, "lord_mission_collect_taxes_told", [
  ], "A fair offer, {s65}. We have an agreement.", "lord_mission_collect_taxes_accepted", [
  ]],

  # dlga_lord_mission_collect_taxes_told:lord_mission_collect_taxes_rejected
  [anyone|plyr, "lord_mission_collect_taxes_told", [
  ], "Forgive me, I don't have the time.", "lord_mission_collect_taxes_rejected", [
  ]],

  # dlga_lord_mission_collect_taxes_accepted:close_window
  [anyone, "lord_mission_collect_taxes_accepted", [
  ], "Welcome news, {playername}. I will entrust this matter to you. Remember, those {reg9?townsmen:peasants} are foxy beasts, they will make every excuse not to pay me my rightful incomes. Do not let them fool you.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (assign, "$g_leave_encounter", 1),
    (assign, reg9, 0),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (try_begin),
      (party_slot_eq, ":quest_target_center", slot_party_type, spt_town),
      (assign, reg9, 1),
    (try_end),
  ]],

  # dlga_lord_mission_collect_taxes_rejected:lord_pretalk
  [anyone, "lord_mission_collect_taxes_rejected", [
  ], "Oh, yes. Well, good luck to you then.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_hunt_down_fugitive_told
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 6),
  ], "I have something you could help with, an issue with the lawless villain known as {s4}.  He murdered one of my men and has been on the run from his judgment ever since. I can't let him get away with avoiding justice, so I've put a bounty of 300 denars on his head. Friends of the murdered man reckon that this assassin may have taken refuge with his kinsmen at {s3}. You might be able to hunt him down and give him what he deserves, and claim the bounty for yourself.", "lord_mission_hunt_down_fugitive_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, ":quest_target_dna", "$random_quest_no", slot_quest_target_dna),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (call_script, "script_get_name_from_dna_to_s50", ":quest_target_dna"),
    (str_store_string, s4, s50),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to hunt down a fugitive named {s4}. He is currently believed to be at {s3}."),
  ]],

  # dlga_lord_mission_hunt_down_fugitive_told:lord_mission_hunt_down_fugitive_accepted
  [anyone|plyr, "lord_mission_hunt_down_fugitive_told", [
  ], "Then I will hunt him down and execute the law.", "lord_mission_hunt_down_fugitive_accepted", [
  ]],

  # dlga_lord_mission_hunt_down_fugitive_told:lord_mission_hunt_down_fugitive_rejected
  [anyone|plyr, "lord_mission_hunt_down_fugitive_told", [
  ], "I am too busy to go after him at the moment.", "lord_mission_hunt_down_fugitive_rejected", [
  ]],

  # dlga_lord_mission_hunt_down_fugitive_accepted:close_window
  [anyone, "lord_mission_hunt_down_fugitive_accepted", [
  ], "That's excellent, {playername}. I will be grateful to you and so will the family of the man he murdered. And of course the bounty on his head will be yours if you can get him. Well, good hunting to you.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_mission_hunt_down_fugitive_rejected:lord_pretalk
  [anyone, "lord_mission_hunt_down_fugitive_rejected", [
  ], "As you wish, {playername}.I suppose there are plenty of bounty hunters around to get the job done . . .", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_told_kill_local_merchant
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 7),
  ], "The wretched truth is that I owe a considerable sum of money to one of the merchants here in {s3}. I've no intention of paying it back, of course, but that loud-mouthed fool is making a terrible fuss about it. He even had the audacity to come and threaten me -- me! -- with a letter of complaint to the trade guilds and bankers. Why, he'd ruin my good reputation! So I need a {man/woman} I can trust, someone who will guarantee the man's silence. For good.", "lord_mission_told_kill_local_merchant", [
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s3, "$current_town"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to assassinate a local merchant at {s3}."),
  ]],

  # dlga_lord_mission_told_kill_local_merchant:lord_mission_accepted_kill_local_merchant
  [anyone|plyr, "lord_mission_told_kill_local_merchant", [
  ], "Worry not, he shan't breathe a word.", "lord_mission_accepted_kill_local_merchant", [
  ]],

  # dlga_lord_mission_told_kill_local_merchant:lord_mission_rejected
  [anyone|plyr, "lord_mission_told_kill_local_merchant", [
  ], "I'm no common murderer, sir. Find someone else for your dirty job.", "lord_mission_rejected", [
  ]],

  # dlga_lord_mission_accepted_kill_local_merchant:close_window
  [anyone, "lord_mission_accepted_kill_local_merchant", [
  ], "Very good. I trust in your skill and discretion, {playername}. Do not disappoint me. Go now and wait for my word, I'll send you a message telling when and where you can catch the merchant. Dispose of him for me and I shall reward you generously.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (assign, "$g_leave_town", 1),
    (assign, "$qst_kill_local_merchant_center", "$current_town"),
    (rest_for_hours, 10, 4, 0),
    (finish_mission),
  ]],

  # dlga_lord_tell_mission:lord_mission_told_meet_spy_in_enemy_town
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 15),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name, s13, ":quest_target_center"),
    (store_faction_of_party, ":quest_target_center_faction"),
    (str_store_faction_name, s14, ":quest_target_center_faction"),
  ], "I have a sensitive matter which needs tending to, {playername}, and no trustworthy retainers to take care of it. The fact is that I have a spy in {s13} to keep an eye on things for me, and report anything that might warrant my attention. Every week I send someone to collect the spy's reports and bring them back to me. The job's yours if you wish it.", "lord_mission_told_meet_spy_in_enemy_town", [
  ]],

  # dlga_lord_mission_told_meet_spy_in_enemy_town:quest_meet_spy_in_enemy_town_accepted
  [anyone|plyr, "lord_mission_told_meet_spy_in_enemy_town", [
  ], "I don't mind a bit of skullduggery. Count me in.", "quest_meet_spy_in_enemy_town_accepted", [
  ]],

  # dlga_lord_mission_told_meet_spy_in_enemy_town:quest_meet_spy_in_enemy_town_rejected
  [anyone|plyr, "lord_mission_told_meet_spy_in_enemy_town", [
  ], "I must decline. This cloak-and-dagger work isn't fit for me.", "quest_meet_spy_in_enemy_town_rejected", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted:quest_meet_spy_in_enemy_town_accepted_response
  [anyone, "quest_meet_spy_in_enemy_town_accepted", [
  ], "Excellent! Make your way to {s13} as soon as you can, the spy will be waiting.", "quest_meet_spy_in_enemy_town_accepted_response", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, ":secret_sign", "$random_quest_no", slot_quest_target_amount),
    (store_sub, ":countersign", ":secret_sign", "str_secret_sign_1"),
    (val_add, ":countersign", "str_countersign_1"),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_string, s11, ":secret_sign"),
    (str_store_string, s12, ":countersign"),
    (str_store_party_name_link, s13, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} has asked you to meet with a spy in {s13}."),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_cf_center_get_free_walker", ":quest_target_center"),
    (call_script, "script_center_set_walker_to_type", ":quest_target_center", reg0, walkert_spy),
    (str_store_item_name, s14, "$spy_item_worn"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_response:quest_meet_spy_in_enemy_town_accepted_2
  [anyone|plyr, "quest_meet_spy_in_enemy_town_accepted_response", [
    (quest_get_slot, ":target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s13, ":target_center"),
  ], "{s13} is heavily defended. How can I get close without being noticed?", "quest_meet_spy_in_enemy_town_accepted_2", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_2:quest_meet_spy_in_enemy_town_accepted_response
  [anyone, "quest_meet_spy_in_enemy_town_accepted_2", [
  ], "You shall have to use stealth. Take care to avoid enemy strongholds, villages and patrols, and don't bring too many men with you. If you fail to sneak in the first time, give it a while for the garrison to lower its guard again, or you may have a difficult time infiltrating the town.", "quest_meet_spy_in_enemy_town_accepted_response", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_response:quest_meet_spy_in_enemy_town_accepted_3
  [anyone|plyr, "quest_meet_spy_in_enemy_town_accepted_response", [
  ], "How will I recognise the spy?", "quest_meet_spy_in_enemy_town_accepted_3", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_3:quest_meet_spy_in_enemy_town_accepted_response
  [anyone, "quest_meet_spy_in_enemy_town_accepted_3", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s13, ":quest_target_center"),
    (troop_get_type, reg7, "$spy_quest_troop"),
    (val_mod, reg7, 2),
    (quest_get_slot, ":secret_sign", "$random_quest_no", slot_quest_target_amount),
    (store_sub, ":countersign", ":secret_sign", "str_secret_sign_1"),
    (val_add, ":countersign", "str_countersign_1"),
    (str_store_string, s11, ":secret_sign"),
    (str_store_string, s12, ":countersign"),
  ], "Once you get to {s13} you must talk to the locals, the spy will be one of them. If you think you've found the spy, say the phrase '{s11}' The spy will respond with the phrase '{s12}' Thus you will know the other, and {reg7?she:he} will give you any information {reg7?she:he}'s gathered in my service.", "quest_meet_spy_in_enemy_town_accepted_response", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_response:quest_meet_spy_in_enemy_town_accepted_4
  [anyone|plyr, "quest_meet_spy_in_enemy_town_accepted_response", [
  ], "Will I be paid?", "quest_meet_spy_in_enemy_town_accepted_4", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_4:quest_meet_spy_in_enemy_town_accepted_response
  [anyone, "quest_meet_spy_in_enemy_town_accepted_4", [
  ], "Of course, I have plenty of silver in my coffers for loyal {men/women} like you. Do well by me, {playername}, and you'll rise high.", "quest_meet_spy_in_enemy_town_accepted_response", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_response:quest_meet_spy_in_enemy_town_accepted_end
  [anyone|plyr, "quest_meet_spy_in_enemy_town_accepted_response", [
  ], "I know what to do. Farewell, my lord.", "quest_meet_spy_in_enemy_town_accepted_end", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_accepted_end:lord_pretalk
  [anyone, "quest_meet_spy_in_enemy_town_accepted_end", [
    (quest_get_slot, ":secret_sign", "$random_quest_no", slot_quest_target_amount),
    (store_sub, ":countersign", ":secret_sign", "str_secret_sign_1"),
    (val_add, ":countersign", "str_countersign_1"),
    (str_store_string, s11, ":secret_sign"),
    (str_store_string, s12, ":countersign"),
  ], "Good luck, {playername}. Remember, the secret phrase is '{s11}' The counterphrase is '{s12}' Bring any reports back to me, and I'll compensate you for your trouble.", "lord_pretalk", [
  ]],

  # dlga_quest_meet_spy_in_enemy_town_rejected:lord_pretalk
  [anyone, "quest_meet_spy_in_enemy_town_rejected", [
  ], "As you wish, {playername}, but I strongly advise you to forget anything I told you about any spies. They do not exist, have never existed, and no one will ever find them. Remember that.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_told_raid_caravan_to_start_war
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 14),
    (quest_get_slot, ":target_faction", "$random_quest_no", slot_quest_target_faction),
    (str_store_faction_name_link, s13, ":target_faction"),
  ], "This peace with {s13} ill suits me, {playername}. We've let those swine have their way for far too long. Now they get stronger with each passing and their arrogance knows no bounds. I say, we must wage war on them before it's too late! Unfortunately, some of the bleeding hearts among our realm's lords are blocking a possible declaration of war. Witless cowards with no stomach for blood.", "lord_mission_told_raid_caravan_to_start_war", [
  ]],

  # dlga_lord_mission_told_raid_caravan_to_start_war:lord_mission_tell_raid_caravan_to_start_war_2
  [anyone|plyr, "lord_mission_told_raid_caravan_to_start_war", [
  ], "You are right, {s65}, but what can we do?", "lord_mission_tell_raid_caravan_to_start_war_2", [
  ]],

  # dlga_lord_mission_told_raid_caravan_to_start_war:quest_raid_caravan_to_start_war_rejected_1
  [anyone|plyr, "lord_mission_told_raid_caravan_to_start_war", [
  ], "I disagree, sir. Peace is prefarable to war.", "quest_raid_caravan_to_start_war_rejected_1", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_2:lord_mission_tell_raid_caravan_to_start_war_3
  [anyone, "lord_mission_tell_raid_caravan_to_start_war_2", [
    (quest_get_slot, ":target_faction", "$random_quest_no", slot_quest_target_faction),
    (str_store_faction_name_link, s13, ":target_faction"),
  ], "Ah, 'tis good to hear someone who understands! As a matter of fact, there is something we can do, {playername}. A little bit of provocation. The dogs in {s13} are very fond of their merchant caravans, and rely on them overmuch. If one of our war parties managed to enter their territory and pillage some of their caravans, they would have ample cause to declare war on our kingdom. And then, well, even the cowards among us must rise to defend themselves. So what do you say? Are you interested?", "lord_mission_tell_raid_caravan_to_start_war_3", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_3:quest_raid_caravan_to_start_war_accepted
  [anyone|plyr, "lord_mission_tell_raid_caravan_to_start_war_3", [
  ], "An excellent plan. Count me in.", "quest_raid_caravan_to_start_war_accepted", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_3:lord_mission_tell_raid_caravan_to_start_war_4
  [anyone|plyr, "lord_mission_tell_raid_caravan_to_start_war_3", [
  ], "Why don't you raid the caravans yourself?", "lord_mission_tell_raid_caravan_to_start_war_4", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_4:lord_mission_tell_raid_caravan_to_start_war_5
  [anyone, "lord_mission_tell_raid_caravan_to_start_war_4", [
  ], "Well, {playername}, some of the lords in our kingdom won't like the idea of someone inciting a war without their consent. They are already looking for an excuse to get at me, and if I did this they could make me pay for it dearly. You, on the other hand, are young and well liked and daring, so you might just get away with it. And of course I will back you up and defend your actions against your opponents. All in all, a few lords might be upset at your endeavour, but I am sure you won't be bothered with that.", "lord_mission_tell_raid_caravan_to_start_war_5", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_5:quest_raid_caravan_to_start_war_accepted
  [anyone|plyr, "lord_mission_tell_raid_caravan_to_start_war_5", [
  ], "Then I will go and raid those caravans!", "quest_raid_caravan_to_start_war_accepted", [
  ]],

  # dlga_lord_mission_tell_raid_caravan_to_start_war_5:quest_raid_caravan_to_start_war_rejected_2
  [anyone|plyr, "lord_mission_tell_raid_caravan_to_start_war_5", [
  ], "I don't like this. Find yourself someone else to take the blame for your schemes.", "quest_raid_caravan_to_start_war_rejected_2", [
  ]],

  # dlga_quest_raid_caravan_to_start_war_accepted:close_window
  [anyone, "quest_raid_caravan_to_start_war_accepted", [
  ], "Very good! Now, don't forget that you must capture and loot at least {reg13} caravans to make sure that those fools in {s13} get really infuriated. Once you do that, return to me and make sure you are not captured by their patrols. If they catch you, our plan will fail without a doubt and you will be facing a long time in prisons. Now, good luck and good hunting to you.", "close_window", [
    (quest_get_slot, ":quest_target_faction", "$random_quest_no", slot_quest_target_faction),
    (quest_get_slot, ":quest_target_amount", "$random_quest_no", slot_quest_target_amount),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_faction_name_link, s13, ":quest_target_faction"),
    (assign, reg13, ":quest_target_amount"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to capture and loot {reg13} caravans so as to provoke a war with {s13}."),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 5),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_quest_raid_caravan_to_start_war_rejected_1:lord_pretalk
  [anyone, "quest_raid_caravan_to_start_war_rejected_1", [
  ], "Ah, you think so? But how long will your precious peace last? Not long, believe me.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_quest_raid_caravan_to_start_war_rejected_2:lord_pretalk
  [anyone, "quest_raid_caravan_to_start_war_rejected_2", [
  ], "Hm. As you wish, {playername}. I thought you had some fire in you, but it seems I was wrong.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_mission_told.1
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 8),
  ], "Well, some of the serfs working my fields in {s4} have run away. The ungrateful swine, I let them plough my fields and rent my cottages, and this is how they repay me! From what I've been hearing, they're running to {s3} as fast as they can, and have split up into three groups to try and avoid capture. I want you to capture all three groups and fetch them back to {s4} by whatever means necessary. I should really have them hanged for attempting to escape, but we need hands for the upcoming harvest, so I'll let them go off this time with a good beating.", "lord_mission_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, ":quest_object_center", "$random_quest_no", slot_quest_object_center),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (str_store_party_name_link, s4, ":quest_object_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to catch the three groups of runaway serfs and bring them back to {s4}, alive and breathing. He said that all three groups are heading towards {s3}."),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_follow_spy
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 9),
  ], "I have good information that a man in this very town is actually an enemy spy. He should be seized and hanged for his impudence, but we also believe that very soon he will leave town to meet with his master, the man to whom the spy feeds all his little whispers. The spy himself is of little import, but the master is a dangerous man, and could tell us a great deal if we could only get our hands on him...", "lord_tell_mission_follow_spy", [
  ]],

  # dlga_lord_tell_mission_follow_spy:lord_tell_mission_follow_spy_2
  [anyone, "lord_tell_mission_follow_spy", [
  ], "I want you to wait here until the spy leaves town. Then you must follow him, stealthily, to the meeting place. You must take absolute care not to be seen by the spy on your way, else he may suspect foul play and turn back. When the master appears, you must ambush and arrest them and bring the pair back to me. Alive, if you please.", "lord_tell_mission_follow_spy_2", [
  ]],

  # dlga_lord_tell_mission_follow_spy_2:lord_tell_mission_follow_spy_accepted
  [anyone|plyr, "lord_tell_mission_follow_spy_2", [
  ], "I'll do it, {s65}.", "lord_tell_mission_follow_spy_accepted", [
  ]],

  # dlga_lord_tell_mission_follow_spy_2:lord_tell_mission_follow_spy_rejected
  [anyone|plyr, "lord_tell_mission_follow_spy_2", [
  ], "No, this skulking is not for me.", "lord_tell_mission_follow_spy_rejected", [
  ]],

  # dlga_lord_tell_mission_follow_spy_accepted:close_window
  [anyone, "lord_tell_mission_follow_spy_accepted", [
  ], "Good, I'm sure you'll do a fine job of it. One of my men will point the spy out to you when he leaves, so you will know the man to follow. Remember, I want them both, and I want them alive.", "close_window", [
    (str_store_troop_name_link, s11, "$g_talk_troop"),
    (str_store_party_name_link, s12, "$g_encountered_party"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} asked you to follow the spy that will leave {s12}. Be careful not to let the spy see you on the way, or he may get suspicious and turn back. Once the spy meets with his accomplice, you are to capture them and bring them back to {s11}."),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (spawn_around_party, "p_main_party", "pt_spy_partners"),
    (assign, "$qst_follow_spy_spy_partners_party", reg0),
    (party_set_position, "$qst_follow_spy_spy_partners_party", pos63),
    (party_set_ai_behavior, "$qst_follow_spy_spy_partners_party", ai_bhvr_hold),
    (party_set_flags, "$qst_follow_spy_spy_partners_party", pf_default_behavior, 0),
    (set_spawn_radius, 0),
    (spawn_around_party, "$g_encountered_party", "pt_spy"),
    (assign, "$qst_follow_spy_spy_party", reg0),
    (party_set_ai_behavior, "$qst_follow_spy_spy_party", ai_bhvr_travel_to_party),
    (party_set_ai_object, "$qst_follow_spy_spy_party", "$qst_follow_spy_spy_partners_party"),
    (party_set_flags, "$qst_follow_spy_spy_party", pf_default_behavior, 0),
    (assign, "$g_leave_town", 1),
    (rest_for_hours, 2, 4, 0),
  ]],

  # dlga_lord_tell_mission_follow_spy_rejected:lord_pretalk
  [anyone, "lord_tell_mission_follow_spy_rejected", [
  ], "A shame. Well, carry on as you were, {playername}...", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_capture_enemy_hero
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 10),
  ], "There is a difficult job I need done, {playername}, and you may be the {man/one} who can carry it off. I need someone to capture one of the noble lords of {s13} and bring him to me. Afterwards, I'll be able to exchange him in return for a relative of mine held by {s13}. It is a simple enough job, but whomever you choose will be guarded by an elite band of personal retainers. Are you up for a fight?", "lord_tell_mission_capture_enemy_hero", [
    (quest_get_slot, ":target_faction", "$random_quest_no", slot_quest_target_faction),
    (str_store_faction_name, s13, ":target_faction"),
  ]],

  # dlga_lord_tell_mission_capture_enemy_hero:lord_tell_mission_capture_enemy_hero_accepted
  [anyone|plyr, "lord_tell_mission_capture_enemy_hero", [
  ], "Consider it done, {s65}.", "lord_tell_mission_capture_enemy_hero_accepted", [
  ]],

  # dlga_lord_tell_mission_capture_enemy_hero:lord_tell_mission_capture_enemy_hero_rejected
  [anyone|plyr, "lord_tell_mission_capture_enemy_hero", [
  ], "I must refuse, {s65}. I am not a kidnapper.", "lord_tell_mission_capture_enemy_hero_rejected", [
  ]],

  # dlga_lord_tell_mission_capture_enemy_hero_accepted:close_window
  [anyone, "lord_tell_mission_capture_enemy_hero_accepted", [
  ], "I like your spirit! Go and bring me one of our enemies, and I'll toast your name in my hall when you return! And reward you for your efforts, of course...", "close_window", [
    (quest_get_slot, ":quest_target_faction", "$random_quest_no", slot_quest_target_faction),
    (str_store_troop_name_link, s11, "$g_talk_troop"),
    (str_store_faction_name_link, s13, ":quest_target_faction"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} asked you to capture a lord from {s13}, any lord, and then drag your victim back to {s11} for safekeeping."),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],
]
