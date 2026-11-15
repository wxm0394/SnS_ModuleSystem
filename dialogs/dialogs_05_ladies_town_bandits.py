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

  # dlga_lord_tell_mission_capture_enemy_hero_rejected:lord_pretalk
  [anyone, "lord_tell_mission_capture_enemy_hero_rejected", [
  ], "Clearly you lack the mettle I had thought you possessed. Very well, {playername}, I will find someone else.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_lend_companion
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 11),
  ], "I don't have a job for you right now, but your companion {s3} is a skilled {reg3?lass:fellow} and I need someone with {reg3?her:his} talents. Will you lend {reg3?her:him} to me for a while?", "lord_tell_mission_lend_companion", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (quest_get_slot, ":quest_target_amount", "$random_quest_no", slot_quest_target_amount),
    (val_add, ":quest_target_amount", 1),
    (assign, reg1, ":quest_target_amount"),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name, s3, ":quest_target_troop"),
    (setup_quest_text, "$random_quest_no"),
    (troop_get_type, reg3, ":quest_target_troop"),
    (val_mod, reg3, 2),
    (str_store_string, s2, "@{s9} asked you to lend your companion {s3} to him for a week."),
  ]],

  # dlga_lord_tell_mission_lend_companion:lord_tell_mission_lend_companion_2
  [anyone|plyr, "lord_tell_mission_lend_companion", [
  ], "How long will you be needing {reg3?her:him}?", "lord_tell_mission_lend_companion_2", [
  ]],

  # dlga_lord_tell_mission_lend_companion_2:lord_mission_lend_companion_told
  [anyone, "lord_tell_mission_lend_companion_2", [
  ], "Just a few days, a week at most.", "lord_mission_lend_companion_told", [
  ]],

  # dlga_lord_mission_lend_companion_told:lord_tell_mission_lend_companion_accepted
  [anyone|plyr, "lord_mission_lend_companion_told", [
    (quest_get_slot, ":target_troop", "$random_quest_no", slot_quest_target_troop),
    (str_store_troop_name, s3, ":target_troop"),
  ], "Then I will leave {s3} with you for one week.", "lord_tell_mission_lend_companion_accepted", [
  ]],

  # dlga_lord_mission_lend_companion_told:lord_tell_mission_lend_companion_rejected
  [anyone|plyr, "lord_mission_lend_companion_told", [
    (quest_get_slot, ":target_troop", "$random_quest_no", slot_quest_target_troop),
    (str_store_troop_name, s3, ":target_troop"),
  ], "I am sorry, but I cannot do without {s3} for a whole week.", "lord_tell_mission_lend_companion_rejected", [
  ]],

  # dlga_lord_tell_mission_lend_companion_accepted:close_window
  [anyone, "lord_tell_mission_lend_companion_accepted", [
  ], "I cannot thank you enough, {playername}. Worry not, your companion shall be returned to you with due haste.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (party_remove_members, 0, ":quest_target_troop", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_tell_mission_lend_companion_rejected:lord_pretalk
  [anyone, "lord_tell_mission_lend_companion_rejected", [
  ], "Well, that's damned unfortunate, but I suppose I cannot force you or {s3} to agree. I shall have to make do without.", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_collect_debt
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 12),
  ], "Some time ago, I loaned out a considerable sum of money to {s3}. {reg4} denars, to be precise. He was supposed to pay it back within a month but I haven't received a copper from him since. That was months ago. If you could collect the debt from him on my behalf, I would be grateful indeed. I would even let you keep one fifth of the money for your trouble. What do you say?", "lord_tell_mission_collect_debt", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, reg4, "$random_quest_no", slot_quest_target_amount),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name_link, s3, ":quest_target_troop"),
    (str_store_party_name_link, s4, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} asked you to collect the debt of {reg4} denars {s3} owes to him. {s3} was at {s4} when you were given this quest."),
  ]],

  # dlga_lord_tell_mission_collect_debt:lord_tell_mission_collect_debt_2
  [anyone|plyr, "lord_tell_mission_collect_debt", [
  ], "Do you know where I can find {s3}, {s65}?", "lord_tell_mission_collect_debt_2", [
  ]],

  # dlga_lord_tell_mission_collect_debt_2:lord_tell_mission_collect_debt_3
  [anyone, "lord_tell_mission_collect_debt_2", [
  ], "If you leave now, you should be able to find him at {s4}. I've no doubt that he will be suitably embarassed by his conduct and give you all the money he owes me.", "lord_tell_mission_collect_debt_3", [
  ]],

  # dlga_lord_tell_mission_collect_debt_3:lord_tell_mission_collect_debt_accepted
  [anyone|plyr, "lord_tell_mission_collect_debt_3", [
  ], "Then I will talk to {s3} on your behalf.", "lord_tell_mission_collect_debt_accepted", [
  ]],

  # dlga_lord_tell_mission_collect_debt_3:lord_tell_mission_collect_debt_rejected
  [anyone|plyr, "lord_tell_mission_collect_debt_3", [
  ], "Forgive me, {s65}, but I doubt I would be more successful than yourself.", "lord_tell_mission_collect_debt_rejected", [
  ]],

  # dlga_lord_tell_mission_collect_debt_accepted:close_window
  [anyone, "lord_tell_mission_collect_debt_accepted", [
  ], "You made me very happy by accepting this {playername}. Please, talk to {s3} and don't leave him without my money.", "close_window", [
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_tell_mission_collect_debt_rejected:lord_pretalk
  [anyone, "lord_tell_mission_collect_debt_rejected", [
  ], "Perhaps not, {playername}. I suppose I'm never getting that money back...", "lord_pretalk", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_tell_mission:lord_tell_mission_incriminate_commander
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 13),
    (quest_get_slot, ":quest_target_troop", qst_incriminate_loyal_commander, slot_quest_target_troop),
    (quest_get_slot, ":quest_object_troop", qst_incriminate_loyal_commander, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_center", qst_incriminate_loyal_commander, slot_quest_target_center),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s14, ":quest_target_center"),
    (str_store_troop_name_link, s15, ":quest_object_troop"),
  ], "I tell you, that blubbering fool {s13} is not fit to rule {s14}. God knows he would be divested of his lands in an instant were it not for one of his loyal vassals, {s15}. As long as he has his vassal aiding him, it will be a difficult job beating him. So I need to get {s15} out of the picture, and I have a plan just to do that... With your help, naturally.", "lord_tell_mission_incriminate_commander", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander:lord_tell_mission_incriminate_commander_2
  [anyone|plyr, "lord_tell_mission_incriminate_commander", [
  ], "{s66}, I am all ears.", "lord_tell_mission_incriminate_commander_2", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander:lord_tell_mission_incriminate_commander_rejected
  [anyone|plyr, "lord_tell_mission_incriminate_commander", [
  ], "I don't wish to involve myself in anything dishonourable against {s15}.", "lord_tell_mission_incriminate_commander_rejected", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_rejected:lord_pretalk
  [anyone, "lord_tell_mission_incriminate_commander_rejected", [
  ], "Dishonourable? Bah! I was hoping I could count on you, {playername}, but you've shown me what a fool I was. I shall have to find someone whose loyalty I can trust.", "lord_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -5),
    (call_script, "script_change_player_honor", 2),
  ]],

  # dlga_lord_tell_mission_incriminate_commander_2:lord_tell_mission_incriminate_commander_3
  [anyone, "lord_tell_mission_incriminate_commander_2", [
  ], "I have written a fake letter to {s15}, bearing my own seal, which implicates him in a conspiracy with us to stage a coup in {s14}, in my favour. If we can make {s13} believe the letter is genuine, he will deal with {s15} very swiftly. Of course, the challenge there is to convince {s13} that the letter is indeed real...", "lord_tell_mission_incriminate_commander_3", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_3:lord_tell_mission_incriminate_commander_4
  [anyone|plyr, "lord_tell_mission_incriminate_commander_3", [
  ], "Please continue, {s65}...", "lord_tell_mission_incriminate_commander_4", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_3:lord_tell_mission_incriminate_commander_rejected
  [anyone|plyr, "lord_tell_mission_incriminate_commander_3", [
  ], "No, I will not sully myself with this dishonourable scheme.", "lord_tell_mission_incriminate_commander_rejected", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_4:lord_tell_mission_incriminate_commander_5
  [anyone, "lord_tell_mission_incriminate_commander_4", [
  ], "This is where you come into play. You'll take the letter to {s14}, then give it to one of your soldiers and instruct him to take it to {s15}. I will have one of my spies inform the town garrison so that your man will be arrested on his way. The guards will then find the letter and take it to {s13}. They'll torture your man, of course, to try and get the truth out of him, but all he knows is that you ordered the letter to be delivered to {s15} under the utmost secrecy. {s13} knows you serve me, and the fool will certainly believe the whole charade.", "lord_tell_mission_incriminate_commander_5", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_5:lord_tell_mission_incriminate_commander_7
  [anyone|plyr, "lord_tell_mission_incriminate_commander_5", [
  ], "Is that all?", "lord_tell_mission_incriminate_commander_7", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_7:lord_tell_mission_incriminate_commander_8
  [anyone, "lord_tell_mission_incriminate_commander_7", [
    (str_store_troop_name, s8, "$incriminate_quest_sacrificed_troop"),
    (str_store_troop_name_plural, s9, "$incriminate_quest_sacrificed_troop"),
  ], "There is one more thing... Your messenger must be someone trustworthy. If you sent the letter with a simple peasant, someone expendable, {s13} might suspect a plot. He may have the wits of a snail, but even a snail can see the obvious. Give the letter to someone of rank. One of your {s9}, perhaps.", "lord_tell_mission_incriminate_commander_8", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_8:lord_tell_mission_incriminate_commander_9
  [anyone|plyr, "lord_tell_mission_incriminate_commander_8", [
  ], "What? I can't send one of my trusted {s9} to his death!", "lord_tell_mission_incriminate_commander_9", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_8:lord_tell_mission_incriminate_commander_fin
  [anyone|plyr, "lord_tell_mission_incriminate_commander_8", [
  ], "Then a {s8} it will be.", "lord_tell_mission_incriminate_commander_fin", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_9:lord_tell_mission_incriminate_commander_10
  [anyone, "lord_tell_mission_incriminate_commander_9", [
  ], "Come now, {playername}. There is a place for sentimentality, but this is not it. Believe me, you shall be generously compensated, and what is the purpose of soldiers if not to die at our say-so?", "lord_tell_mission_incriminate_commander_10", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_10:lord_tell_mission_incriminate_commander_fin
  [anyone|plyr, "lord_tell_mission_incriminate_commander_10", [
  ], "A {s8} it is.", "lord_tell_mission_incriminate_commander_fin", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_10:lord_tell_mission_incriminate_commander_rejected
  [anyone|plyr, "lord_tell_mission_incriminate_commander_10", [
  ], "No, I'll not sacrifice one of my chosen men.", "lord_tell_mission_incriminate_commander_rejected", [
  ]],

  # dlga_lord_tell_mission_incriminate_commander_fin:lord_pretalk
  [anyone, "lord_tell_mission_incriminate_commander_fin", [
  ], "I can't tell you how pleased I am to hear that, {playername}. You are removing one of the greatest obstacles in my path. Here is the letter, as well as 300 denars for your expenses. Remember, there'll be more once you succeed. Much, much more...", "lord_pretalk", [
    (quest_get_slot, ":quest_target_troop", qst_incriminate_loyal_commander, slot_quest_target_troop),
    (quest_get_slot, ":quest_object_troop", qst_incriminate_loyal_commander, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_center", qst_incriminate_loyal_commander, slot_quest_target_center),
    (call_script, "script_troop_add_gold", 0, 300),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
    (str_store_troop_name_link, s11, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s14, ":quest_target_center"),
    (str_store_troop_name_plural, s15, "$incriminate_quest_sacrificed_troop"),
    (str_store_troop_name_link, s16, ":quest_object_troop"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} gave you a fake letter to fool {s13} into banishing his vassal {s16}. You are to go near {s14}, give the letter to one of your {s15} and send him into the town as a messenger, believing his orders to be genuine."),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
  ]],

  # dlga_lord_tell_mission:lord_mission_told.2
  [anyone, "lord_tell_mission", [
    (eq, "$random_quest_no", 16),
  ], "A group of my soldiers were captured in a recent skirmish with the enemy. Thankfully we have a mutual agreement of prisoner exchange, and they will release my men, but they want us to give them prisoners of equal rank and number. Prisoners I don't currently have. So, I need a good {man/warrior} to find me {reg1} {s3} as prisoners, that I may exchange them.", "lord_mission_told", [
    (quest_get_slot, ":quest_target_troop", qst_capture_prisoners, slot_quest_target_troop),
    (quest_get_slot, ":quest_target_amount", qst_capture_prisoners, slot_quest_target_amount),
    (assign, reg1, ":quest_target_amount"),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_troop_name_by_count, s3, ":quest_target_troop", ":quest_target_amount"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s9} has requested you to bring him {reg1} {s3} as prisoners."),
  ]],

  # dlga_lord_tell_mission:lord_pretalk
  [anyone, "lord_tell_mission", [
  ], "No {playername}. I do not need your help at this time.", "lord_pretalk", [
  ]],

  # dlga_lord_mission_told:lord_mission_accepted
  [anyone|plyr, "lord_mission_told", [
  ], "You can count on me, {s65}.", "lord_mission_accepted", [
  ]],

  # dlga_lord_mission_told:lord_mission_rejected
  [anyone|plyr, "lord_mission_told", [
  ], "I fear I cannot accept such a mission at the moment.", "lord_mission_rejected", [
  ]],

  # dlga_lord_mission_accepted:close_window
  [anyone, "lord_mission_accepted", [
  ], "Excellent, {playername}, excellent. I have every confidence in you.", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (try_begin),
      (eq, "$random_quest_no", 3),
      (quest_get_slot, ":quest_object_troop", "$random_quest_no", slot_quest_object_troop),
      (troop_set_slot, ":quest_object_troop", slot_troop_cur_center, 0),
      (troop_join, ":quest_object_troop"),
    (else_try),
      (eq, "$random_quest_no", 1),
      (call_script, "script_troop_add_gold", 0, 10),
    (else_try),
      (eq, "$random_quest_no", 8),
      (quest_get_slot, ":quest_giver_center", "$random_quest_no", slot_quest_giver_center),
      (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
      (quest_get_slot, ":quest_target_party_template", "$random_quest_no", slot_quest_target_party_template),
      (set_spawn_radius, 3),
      (spawn_around_party, ":quest_giver_center", ":quest_target_party_template"),
      (assign, "$qst_bring_back_runaway_serfs_party_1", reg0),
      (party_set_ai_behavior, "$qst_bring_back_runaway_serfs_party_1", ai_bhvr_travel_to_party),
      (party_set_ai_object, "$qst_bring_back_runaway_serfs_party_1", ":quest_target_center"),
      (party_set_flags, "$qst_bring_back_runaway_serfs_party_1", pf_default_behavior, 0),
      (spawn_around_party, ":quest_giver_center", ":quest_target_party_template"),
      (assign, "$qst_bring_back_runaway_serfs_party_2", reg0),
      (party_set_ai_behavior, "$qst_bring_back_runaway_serfs_party_2", ai_bhvr_travel_to_party),
      (party_set_ai_object, "$qst_bring_back_runaway_serfs_party_2", ":quest_target_center"),
      (party_set_flags, "$qst_bring_back_runaway_serfs_party_2", pf_default_behavior, 0),
      (spawn_around_party, ":quest_giver_center", ":quest_target_party_template"),
      (assign, "$qst_bring_back_runaway_serfs_party_3", reg0),
      (party_set_ai_behavior, "$qst_bring_back_runaway_serfs_party_3", ai_bhvr_travel_to_party),
      (party_set_ai_object, "$qst_bring_back_runaway_serfs_party_3", ":quest_target_center"),
      (party_set_flags, "$qst_bring_back_runaway_serfs_party_3", pf_default_behavior, 0),
      (rest_for_hours, 1, 4),
    (try_end),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (try_begin),
      (eq, "$random_quest_no", 17),
      (assign, "$g_leave_town_outside", 1),
      (assign, "$auto_enter_town", "$g_encountered_party"),
      (rest_for_hours, 4),
      (assign, "$lord_requested_to_talk_to", "$g_talk_troop"),
    (try_end),
  ]],

  # dlga_lord_mission_rejected:close_window
  [anyone, "lord_mission_rejected", [
  ], "Is that so? Well, I suppose you're just not up to the task. I shall have to look for somebody with more mettle.", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (try_begin),
      (quest_slot_eq, "$random_quest_no", slot_quest_dont_give_again_remaining_days, 0),
      (quest_set_slot, "$random_quest_no", slot_quest_dont_give_again_remaining_days, 1),
    (try_end),
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lord_talk:lord_leave_prison
  [anyone|plyr, "lord_talk", [
    (troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
  ], "I must leave now.", "lord_leave_prison", [
  ]],

  # dlga_lord_talk:lord_leave
  [anyone|plyr, "lord_talk", [
    (neg|ge, "$g_talk_troop_faction_relation", 0),
  ], "This audience is over. I leave now.", "lord_leave", [
  ]],

  # dlga_lord_talk:lord_leave.1
  [anyone|plyr, "lord_talk", [
    (ge, "$g_talk_troop_faction_relation", 0),
  ], "I must beg my leave.", "lord_leave", [
  ]],

  # dlga_lord_leave:lord_leave_give_quest
  [anyone, "lord_leave", [
    (neg|troop_slot_ge, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (neg|ge, "$g_talk_troop_faction_relation", 0),
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_does_not_give_quest, 0),
    (call_script, "script_get_random_quest", "$g_talk_troop"),
    (assign, "$random_quest_no", reg0),
    (ge, "$random_quest_no", 0),
  ], "Before you go, {playername}, I have something to ask of you... We may be enemies in this war, but I pray that you believe, as I do, that we can still be civil towards each other. Thus I hoped that you would be kind enough to assist me in something important to me.", "lord_leave_give_quest", [
  ]],

  # dlga_lord_leave_give_quest:enemy_lord_tell_mission
  [anyone|plyr, "lord_leave_give_quest", [
  ], "I am listening.", "enemy_lord_tell_mission", [
  ]],

  # dlga_enemy_lord_tell_mission:lord_mission_told
  [anyone, "enemy_lord_tell_mission", [
    (eq, "$random_quest_no", 17),
  ], "I have a friend here, an old warrior, who is very sick. Pestilence has infected an old battle wound, and unless he is seen to by a surgeon soon,  he will surely die. This man is dear to me, {playername}, but he's also stubborn as a hog and refuses to have anyone look at his injury because he doesn't trust the physicians here. I have heard that you've a capable surgeon with you. If you would let your surgeon come here and have a look, {reg3?she:he} may be able to convince him to give his consent to an operation. Please, I will be deeply indebted to you if you grant me this request.", "lord_mission_told", [
    (quest_get_slot, ":quest_object_troop", "$random_quest_no", slot_quest_object_troop),
    (str_store_troop_name_link, s1, "$g_talk_troop"),
    (str_store_troop_name, s3, ":quest_object_troop"),
    (troop_get_type, reg3, ":quest_object_troop"),
    (val_mod, reg3, 2),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@Lend your experienced surgeon {s3} to {s1}."),
  ]],

  # dlga_enemy_lord_tell_mission:close_window
  [anyone, "enemy_lord_tell_mission", [
    (str_store_quest_name, s7, "$random_quest_no"),
  ], "ERROR: MATCHED WITH QUEST: {s7}.", "close_window", [
  ]],

  # dlga_lord_leave_prison:close_window
  [anyone, "lord_leave_prison", [
  ], "We'll meet again.", "close_window", [
  ]],

  # dlga_lord_leave:close_window
  [anyone|auto_proceed, "lord_leave", [
    (faction_slot_eq, "$g_talk_troop_faction", slot_faction_leader, "$g_talk_troop"),
  ], "Of course, {playername}. Farewell.", "close_window", [
    (eq, "$talk_context", tc_party_encounter),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_leave:close_window.1
  [anyone|auto_proceed, "lord_leave", [
    (ge, "$g_talk_troop_relation", 10),
  ], "Good journeys to you, {playername}.", "close_window", [
    (eq, "$talk_context", tc_party_encounter),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_leave:close_window.2
  [anyone|auto_proceed, "lord_leave", [
    (ge, "$g_talk_troop_faction_relation", 0),
  ], "Yes, yes. Farewell.", "close_window", [
    (eq, "$talk_context", tc_party_encounter),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_lord_leave:close_window.3
  [anyone|auto_proceed, "lord_leave", [
  ], "We will meet again.", "close_window", [
    (eq, "$talk_context", tc_party_encounter),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_member_chat:lady_journey_1
  [anyone|plyr, "member_chat", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
  ], "Are you enjoying the journey, {s65}?", "lady_journey_1", [
  ]],

  # dlga_lady_journey_1:close_window
  [anyone, "lady_journey_1", [
  ], "I am doing quite fine, {playername}. Thank you for your concern.", "close_window", [
  ]],

  # dlga_start:lady_qst_duel_for_lady_succeeded_1
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (check_quest_active, "qst_duel_for_lady"),
    (check_quest_succeeded, qst_duel_for_lady),
    (quest_slot_eq, qst_duel_for_lady, slot_quest_giver_troop, "$g_talk_troop"),
    (neg|gt, "$talk_context", 4),
    (quest_get_slot, ":target_troop", qst_duel_for_lady, slot_quest_target_troop),
    (str_store_troop_name_link, s13, ":target_troop"),
  ], "My dear {playername}, how joyous to see you again! I heard you gave that vile {s13} a well-deserved lesson. I hope he never forgets his humiliation. I've a reward for you, but I fear it's little compared to what you've done for me.", "lady_qst_duel_for_lady_succeeded_1", [
  ]],

  # dlga_lady_qst_duel_for_lady_succeeded_1:lady_qst_duel_for_lady_succeeded_2
  [anyone|plyr, "lady_qst_duel_for_lady_succeeded_1", [
  ], "Oh, it will just have to do.", "lady_qst_duel_for_lady_succeeded_2", [
    (str_store_string, s10, "@Then take it, with my eternal thanks. You are a noble {man/woman}. I will never forget that you helped me in my time of need."),
  ]],

  # dlga_lady_qst_duel_for_lady_succeeded_1:lady_qst_duel_for_lady_succeeded_2.1
  [anyone|plyr, "lady_qst_duel_for_lady_succeeded_1", [
  ], "{s66}, this is far too much!", "lady_qst_duel_for_lady_succeeded_2", [
    (str_store_string, s10, "@Forgive me, {playername}, but I must insist you accept it. The money means little to me, and I owe you so much. Here, take it, and let us speak no more of this."),
    (call_script, "script_change_player_honor", 1),
  ]],

  # dlga_lady_qst_duel_for_lady_succeeded_1:lady_qst_duel_for_lady_succeeded_2.2
  [anyone|plyr, "lady_qst_duel_for_lady_succeeded_1", [
  ], "Please, {s65}, no reward is necessary.", "lady_qst_duel_for_lady_succeeded_2", [
    (str_store_string, s10, "@{playername}, what a dear {man/woman} you are, but I will not allow you to refuse this. I owe you far more than I can say, and I am sure you can put this money to far better use than I."),
    (call_script, "script_change_player_honor", 2),
  ]],

  # dlga_lady_qst_duel_for_lady_succeeded_2:lady_pretalk
  [anyone, "lady_qst_duel_for_lady_succeeded_2", [
  ], "{s10}", "lady_pretalk", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 20),
      (add_xp_as_reward, 2000),
      (call_script, "script_troop_add_gold", 0, 4000),
      (call_script, "script_end_quest", qst_duel_for_lady),
    (else_try),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 10),
      (add_xp_as_reward, 1000),
      (call_script, "script_troop_add_gold", 0, 2000),
      (call_script, "script_end_quest", qst_duel_for_lady),
    (try_end),
  ]],

  # dlga_start:lady_qst_duel_for_lady_failed
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (check_quest_active, "qst_duel_for_lady"),
    (check_quest_failed, qst_duel_for_lady),
    (quest_slot_eq, qst_duel_for_lady, slot_quest_giver_troop, "$g_talk_troop"),
    (neg|gt, "$talk_context", 4),
    (quest_get_slot, ":target_troop", qst_duel_for_lady, slot_quest_target_troop),
    (str_store_troop_name_link, s13, ":target_troop"),
  ], "I was told that you sought satisfaction from {s13} to prove my innocence, {playername}. It was a fine gesture, and I thank you for your efforts.", "lady_qst_duel_for_lady_failed", [
  ]],

  # dlga_lady_qst_duel_for_lady_failed:lady_qst_duel_for_lady_failed_2
  [anyone|plyr, "lady_qst_duel_for_lady_failed", [
  ], "I beg your forgiveness for my defeat, {s65}...", "lady_qst_duel_for_lady_failed_2", [
  ]],

  # dlga_lady_qst_duel_for_lady_failed_2:lady_pretalk
  [anyone, "lady_qst_duel_for_lady_failed_2", [
  ], "It matters not, dear {playername}. You tried. The truth cannot be proven at the point of a sword, but you willingly put your life at stake for my honour. That alone will convince many of my innocence.", "lady_pretalk", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 6),
    (add_xp_as_reward, 400),
    (call_script, "script_end_quest", qst_duel_for_lady),
  ]],

  # dlga_start:lady_escort_lady_succeeded
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (check_quest_active, "qst_escort_lady"),
    (eq, "$talk_context", tc_entering_center_quest_talk),
    (quest_slot_eq, qst_escort_lady, slot_quest_object_troop, "$g_talk_troop"),
  ], "Thank you for escorting me here, {playername}. Please accept this gift as a token of my gratitude. I hope we shall meet again sometime in the future.", "lady_escort_lady_succeeded", [
    (quest_get_slot, ":target_center", qst_escort_lady, slot_quest_target_center),
    (add_xp_as_reward, 300),
    (call_script, "script_troop_add_gold", 0, 250),
    (call_script, "script_end_quest", qst_escort_lady),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (try_begin),
      (this_or_next|eq, "$background_answer_3", cb3_eunuch),
      (eq, "$background_answer_3", cb3_courtesan),
      (add_xp_as_reward, 300),
      (call_script, "script_troop_add_gold", 0, 250),
      (call_script, "script_end_quest", qst_escort_lady),
      (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 2),
    (try_end),
    (troop_set_slot, "$g_talk_troop", slot_troop_cur_center, ":target_center"),
    (remove_member_from_party, "$g_talk_troop"),
  ]],

  # dlga_lady_escort_lady_succeeded:close_window
  [anyone|plyr, "lady_escort_lady_succeeded", [
  ], "It was an honor to serve you, {s65}.", "close_window", [
  ]],

  # dlga_start:lady_generic_mission_succeeded
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (neg|gt, "$talk_context", tc_siege_commander),
    (check_quest_active, "qst_rescue_lord_by_replace"),
    (check_quest_succeeded, qst_rescue_lord_by_replace),
    (quest_slot_eq, qst_rescue_lord_by_replace, slot_quest_giver_troop, "$g_talk_troop"),
    (troop_get_slot, ":cur_lord", "$g_talk_troop", slot_troop_father),
    (try_begin),
      (gt, ":cur_lord", 0),
      (str_store_string, s17, "str_father"),
    (else_try),
      (str_store_string, s17, "str_husband"),
    (try_end),
  ], "Oh, {playername}, you brought him back to me! Thank you ever so much for rescuing my {s17}. Please, take this as some small repayment for your noble deed.", "lady_generic_mission_succeeded", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 8),
    (add_xp_as_reward, 2000),
    (call_script, "script_troop_add_gold", 0, 1500),
    (call_script, "script_end_quest", qst_rescue_lord_by_replace),
  ]],

  # dlga_lady_generic_mission_succeeded:lady_pretalk
  [anyone|plyr, "lady_generic_mission_succeeded", [
  ], "Always an honour to serve, {s65}.", "lady_pretalk", [
  ]],

  # dlga_start:lady_premeet
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (eq, "$g_talk_troop_met", 0),
    (neg|gt, "$talk_context", 4),
  ], "I say, you don't look familiar...", "lady_premeet", [
  ]],

  # dlga_lady_premeet:lady_meet
  [anyone|plyr, "lady_premeet", [
  ], "I am {playername}.", "lady_meet", [
  ]],

  # dlga_lady_premeet:lady_meet.1
  [anyone|plyr, "lady_premeet", [
  ], "My name is {playername}. At your service.", "lady_meet", [
  ]],

  # dlga_lady_meet:lady_meet_end
  [anyone, "lady_meet", [
  ], "{playername}? I do not believe I've heard of you before.", "lady_meet_end", [
  ]],

  # dlga_lady_meet_end:lady_talk
  [anyone, "lady_meet_end", [
  ], "Can I help you with anything?", "lady_talk", [
  ]],

  # dlga_start:lady_talk
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
    (neg|gt, "$talk_context", 4),
  ], "Yes?", "lady_talk", [
  ]],

  # dlga_lady_pretalk:lady_talk
  [anyone, "lady_pretalk", [
  ], "Anything else?", "lady_talk", [
  ]],

  # dlga_lady_talk:lady_ask_for_quest
  [anyone|plyr, "lady_talk", [
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
  ], "Is there anything I can do to win your favour?", "lady_ask_for_quest", [
    (call_script, "script_get_random_quest", "$g_talk_troop"),
    (assign, "$random_quest_no", reg0),
  ]],

  # dlga_lady_ask_for_quest:lady_pretalk
  [anyone, "lady_ask_for_quest", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ], "I don't have anything else for you to do right now.", "lady_pretalk", [
  ]],

  # dlga_lady_ask_for_quest:lady_mission_told
  [anyone, "lady_ask_for_quest", [
    (eq, "$random_quest_no", 23),
  ], "Oh, I fear I may never see my {s17}, {s13}, again... He is a prisoner in the dungeon of {s14}. We have tried to negotiate his ransom, but it has been set too high. We can never hope to raise that much money without selling everything we own, and God knows {s13} would rather spend his life in prison than make us destitute. Instead I came up with a plan to get him out of there, but it requires someone to make a great sacrifice, and so far my pleas have fallen on deaf ears...", "lady_mission_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (try_begin),
      (troop_get_slot, ":cur_lord", "$g_talk_troop", slot_troop_spouse),
      (gt, ":cur_lord", 0),
      (str_store_string, s17, "str_husband"),
    (else_try),
      (str_store_string, s17, "str_father"),
    (try_end),
    (str_store_troop_name, s11, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s14, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} asked you to rescue her {s17}, {s13}, from {s14} by switching clothes and taking his place in prison."),
  ]],

  # dlga_lady_ask_for_quest:lady_mission_told.1
  [anyone, "lady_ask_for_quest", [
    (eq, "$random_quest_no", 24),
  ], "My poor {s17}, {s13}, is a prisoner in the {s14} dungeons. The only way we can talk to each other is by exchanging letters whenever we can, but the journey is so dangerous that we get little chance to do so. Please, would you deliver one for me?", "lady_mission_told", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (try_begin),
      (troop_get_slot, ":cur_lord", "$g_talk_troop", slot_troop_spouse),
      (gt, ":cur_lord", 0),
      (str_store_string, s17, "str_husband"),
    (else_try),
      (str_store_string, s17, "str_father"),
    (try_end),
    (str_store_troop_name, s11, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_party_name_link, s14, ":quest_target_center"),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@{s11} asked you to deliver a message to {s13}, who is imprisoned at {s14}."),
  ]],

  # dlga_lady_ask_for_quest:lady_quest_duel_for_lady
  [anyone, "lady_ask_for_quest", [
    (eq, "$random_quest_no", 25),
  ], "Dear {playername}, you are kind to ask, but you know little of my troubles and I can't possibly ask you to throw yourself into danger on my behalf.", "lady_quest_duel_for_lady", [
  ]],

  # dlga_lady_quest_duel_for_lady:lady_quest_duel_for_lady_2
  [anyone|plyr, "lady_quest_duel_for_lady", [
  ], "Tell me what the problem is, and I can make my own decision.", "lady_quest_duel_for_lady_2", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (str_store_troop_name, s11, "$g_talk_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_string, s2, "@You agreed to challenge {s13} to defend {s11}'s honour."),
    (setup_quest_text, "$random_quest_no"),
  ]],

  # dlga_lady_quest_duel_for_lady_2:lady_quest_duel_for_lady_3
  [anyone, "lady_quest_duel_for_lady_2", [
  ], "Very well, as you wish it... My husband has made certain enemies in his life, {playername}. One of the most insidious is {s13}. He is going around making terrible accusations against me, impugning my honour at every turn! Because he cannot harm my husband directly, he is using me as a target to try and stain our name. You should hear the awful things he's said! I only wish there was someone brave enough to make him recant his slander, but {s13} is a very fine swordsman, and he's widely feared...", "lady_quest_duel_for_lady_3", [
  ]],

  # dlga_lady_quest_duel_for_lady_3:lady_quest_duel_for_lady_3_accepted
  [anyone|plyr, "lady_quest_duel_for_lady_3", [
  ], "I fear him not, {s65}. I will make him take back his lies.", "lady_quest_duel_for_lady_3_accepted", [
  ]],

  # dlga_lady_quest_duel_for_lady_3_accepted:close_window
  [anyone, "lady_quest_duel_for_lady_3_accepted", [
  ], "Oh! I can't ask that of you, {playername}, but... I would be forever indebted to you, and you are so sure. It would mean so much if you would defend my honour. Thank you a thousand times, all my prayers and my favour go with you.", "close_window", [
    (quest_get_slot, ":quest_target_troop", "$random_quest_no", slot_quest_target_troop),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
    (call_script, "script_report_quest_troop_positions", "$random_quest_no", ":quest_target_troop", 3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", 3),
  ]],

  # dlga_lady_quest_duel_for_lady_3:lady_quest_duel_for_lady_3_rejected
  [anyone|plyr, "lady_quest_duel_for_lady_3", [
  ], "If he's that dangerous, perhaps maybe it would be better to ignore him...", "lady_quest_duel_for_lady_3_rejected", [
  ]],

  # dlga_lady_quest_duel_for_lady_3_rejected:close_window
  [anyone, "lady_quest_duel_for_lady_3_rejected", [
  ], "Oh... Perhaps you're right, {playername}. I should let go of these silly childhood ideas of chivalry and courage. {Men/People} are not like that, not anymore. Good day to you.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
  ]],

  # dlga_lady_ask_for_quest:lady_pretalk.1
  [anyone, "lady_ask_for_quest", [
  ], "No, {playername}, I've no need for a champion right now.", "lady_pretalk", [
  ]],

  # dlga_lady_mission_told:lady_mission_accepted
  [anyone|plyr, "lady_mission_told", [
  ], "As you wish it, {s65}, it shall be done.", "lady_mission_accepted", [
  ]],

  # dlga_lady_mission_told:lady_mission_rejected
  [anyone|plyr, "lady_mission_told", [
  ], "{s66}, I fear I cannot help you right now.", "lady_mission_rejected", [
  ]],

  # dlga_lady_mission_accepted:close_window
  [anyone, "lady_mission_accepted", [
  ], "You are a true {gentleman/lady}, {playername}. Thank you so much for helping me", "close_window", [
    (try_begin),
      (eq, "$random_quest_no", 24),
      (call_script, "script_troop_add_gold", 0, 10),
    (try_end),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
  ]],

  # dlga_lady_mission_rejected:close_window
  [anyone, "lady_mission_rejected", [
  ], "You'll not help a woman in need? You should be ashamed, {playername}... Please leave me, I have some important embroidery to catch up.", "close_window", [
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_lady_talk:lady_restore_relation
  [anyone|plyr, "lady_talk", [
  ], "I want to improve my relation with a lord. Can you help me?", "lady_restore_relation", [
  ]],

  # dlga_lady_restore_relation:lady_pretalk
  [anyone, "lady_restore_relation", [
    (neg|gt, "$g_talk_troop_relation", 0),
  ], "{playername}, I don't know you well enough to act on your behalf. I am sorry.", "lady_pretalk", [
  ]],

  # dlga_lady_restore_relation:lady_restore_relation_2
  [anyone, "lady_restore_relation", [
  ], "Hmm. I guess you got on the wrong side of somebody. Very well, who do you want to restore your relation with?", "lady_restore_relation_2", [
  ]],

  # dlga_lady_restore_relation_2:lady_restore_relation_2b
  [anyone|plyr|repeat_for_troops, "lady_restore_relation_2", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", heroes_begin, heroes_end),
    (store_troop_faction, ":faction_no", ":repeat_object"),
    (eq, "$g_talk_troop_faction", ":faction_no"),
    (call_script, "script_troop_get_player_relation", ":repeat_object"),
    (neg|ge, reg0, 0),
    (str_store_troop_name, s1, ":repeat_object"),
  ], "{s1}", "lady_restore_relation_2b", [
    (store_repeat_object, "$troop_to_restore_relations_with"),
  ]],

  # dlga_lady_restore_relation_2:lady_pretalk
  [anyone|plyr, "lady_restore_relation_2", [
  ], "Never mind. I get along with everyone well enough.", "lady_pretalk", [
  ]],

  # dlga_lady_restore_relation_2b:lady_restore_relation_3
  [anyone, "lady_restore_relation_2b", [
    (str_store_troop_name, s10, "$troop_to_restore_relations_with"),
  ], "Well I can try to help you there. I am sure a few expensive gifts will make {s10} look at you more favorably.", "lady_restore_relation_3", [
  ]],

  # dlga_lady_restore_relation_3:lady_restore_relation_4
  [anyone, "lady_restore_relation_3", [
    (str_store_troop_name, s10, "$troop_to_restore_relations_with"),
    (assign, "$lady_restore_cost_1", 1000),
    (assign, "$lady_restore_cost_2", 2000),
    (assign, "$lady_restore_cost_3", 3000),
    (assign, reg10, "$lady_restore_cost_1"),
    (assign, reg11, "$lady_restore_cost_2"),
    (assign, reg12, "$lady_restore_cost_3"),
    (troop_get_type, reg4, "$troop_to_restore_relations_with"),
    (val_mod, reg4, 2),
  ], "You can improve your relation with {s10} by sending {reg4?her:him} a gift worth {reg10} denars. But if you can afford spending {reg11} denars on the gift, it would make a good impression on {reg4?her:him}. And if you can go up to {reg12} denars, that would really help smooth things out.", "lady_restore_relation_4", [
  ]],

  # dlga_lady_restore_relation_4:lady_restore_relation_5
  [anyone|plyr, "lady_restore_relation_4", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$lady_restore_cost_1"),
    (assign, reg10, "$lady_restore_cost_1"),
  ], "I think a gift of {reg10} denars will do.", "lady_restore_relation_5", [
    (assign, "$temp", 1),
    (assign, "$temp_2", "$lady_restore_cost_1"),
  ]],

  # dlga_lady_restore_relation_4:lady_restore_relation_5.1
  [anyone|plyr, "lady_restore_relation_4", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$lady_restore_cost_2"),
    (assign, reg11, "$lady_restore_cost_2"),
  ], "Maybe I can afford {reg11} denars.", "lady_restore_relation_5", [
    (assign, "$temp", 2),
    (assign, "$temp_2", "$lady_restore_cost_2"),
  ]],

  # dlga_lady_restore_relation_4:lady_restore_relation_5.2
  [anyone|plyr, "lady_restore_relation_4", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$lady_restore_cost_3"),
    (assign, reg12, "$lady_restore_cost_3"),
  ], "In that case, I am ready to spend {reg12} denars.", "lady_restore_relation_5", [
    (assign, "$temp", 3),
    (assign, "$temp_2", "$lady_restore_cost_3"),
  ]],

  # dlga_lady_restore_relation_4:lady_restore_relation_cant_afford
  [anyone|plyr, "lady_restore_relation_4", [
  ], "I don't think I can afford a gift at the moment.", "lady_restore_relation_cant_afford", [
  ]],

  # dlga_lady_restore_relation_5:lady_restore_relation_6
  [anyone, "lady_restore_relation_5", [
  ], "Excellent. Then I'll choose an appropriate gift for you and send it to {s10} with your compliments. I am sure {reg4?she:he} will appreciate the gesture.", "lady_restore_relation_6", [
    (troop_remove_gold, trp_player, "$temp_2"),
    (call_script, "script_change_player_relation_with_troop", "$troop_to_restore_relations_with", "$temp"),
    (troop_get_type, reg4, "$troop_to_restore_relations_with"),
    (val_mod, reg4, 2),
  ]],

  # dlga_lady_restore_relation_6:lady_pretalk
  [anyone|plyr, "lady_restore_relation_6", [
  ], "Thank you for your help, madame.", "lady_pretalk", [
  ]],

  # dlga_lady_restore_relation_cant_afford:lady_pretalk
  [anyone, "lady_restore_relation_cant_afford", [
  ], "I am afraid, I can't be of much help in that case, {playername}. I am sorry.", "lady_pretalk", [
  ]],

  # dlga_lady_talk:lady_leave
  [anyone|plyr, "lady_talk", [
  ], "I must beg my leave.", "lady_leave", [
  ]],

  # dlga_lady_leave:close_window
  [anyone|auto_proceed, "lady_leave", [
  ], "Farewell, {playername}.", "close_window", [
    (eq, "$talk_context", tc_party_encounter),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_convince_begin:convince_options
  [anyone, "convince_begin", [
  ], "I still don't see why I should accept what you're asking of me.", "convince_options", [
    (quest_get_slot, "$convince_value", "$g_convince_quest", slot_quest_convince_value),
  ]],

  # dlga_convince_options:convince_bribe
  [anyone|plyr, "convince_options", [
    (assign, reg8, "$convince_value"),
  ], "Then I'll make it worth your while. ({reg8} denars)", "convince_bribe", [
  ]],

  # dlga_convince_options:convince_friendship
  [anyone|plyr, "convince_options", [
    (store_div, "$convince_relation_penalty", "$convince_value", 300),
    (val_add, "$convince_relation_penalty", 1),
    (assign, reg9, "$convince_relation_penalty"),
  ], "Please, do it for the sake of our friendship. (-{reg9} to relation)", "convince_friendship", [
  ]],

  # dlga_convince_options:convince_persuade_begin
  [anyone|plyr, "convince_options", [
  ], "Let me try and convince you. (Persuasion)", "convince_persuade_begin", [
  ]],

  # dlga_convince_options:lord_pretalk
  [anyone|plyr, "convince_options", [
  ], "Never mind.", "lord_pretalk", [
  ]],

  # dlga_convince_bribe:convince_bribe_verify
  [anyone, "convince_bribe", [
  ], "Mmm, a generous gift to my coffers would certainly help matters... {reg8} denars should do it. If you agree, then I'll go with your suggestion.", "convince_bribe_verify", [
  ]],

  # dlga_convince_bribe_verify:convince_bribe_cant_afford
  [anyone|plyr, "convince_bribe_verify", [
    (store_troop_gold, ":gold", trp_player),
    (neg|ge, ":gold", "$convince_value"),
  ], "I'm afraid my finances will not allow for such a gift.", "convince_bribe_cant_afford", [
  ]],

  # dlga_convince_bribe_verify:convince_bribe_goon
  [anyone|plyr, "convince_bribe_verify", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$convince_value"),
  ], "Very well, please accept these {reg8} denars as a token of my gratitude.", "convince_bribe_goon", [
  ]],

  # dlga_convince_bribe_verify:convince_begin
  [anyone|plyr, "convince_bribe_verify", [
  ], "Let me think about this some more.", "convince_begin", [
  ]],

  # dlga_convince_bribe_cant_afford:convince_options
  [anyone, "convince_bribe_cant_afford", [
  ], "Ah. In that case, there is little I can do, unless you have some further argument to make.", "convince_options", [
  ]],

  # dlga_convince_bribe_goon:convince_accept
  [anyone, "convince_bribe_goon", [
  ], "My dear {playername}, your generous gift has led me to reconsider what you ask, and I have come to appreciate the wisdom of your proposal.", "convince_accept", [
    (troop_remove_gold, trp_player, "$convince_value"),
  ]],

  # dlga_convince_friendship:convince_friendship_verify
  [anyone, "convince_friendship", [
    (store_add, ":sum_val", 5, "$convince_relation_penalty"),
    (ge, "$g_talk_troop_relation", ":sum_val"),
  ], "You've done well by me in the past, {playername}, and for that I will go along with your request, but know that I do not like you using our relationship this way.", "convince_friendship_verify", [
  ]],

  # dlga_convince_friendship_verify:convince_friendship_go_on
  [anyone|plyr, "convince_friendship_verify", [
  ], "I am sorry, my friend, but I need your help in this.", "convince_friendship_go_on", [
  ]],

  # dlga_convince_friendship_verify:lord_pretalk
  [anyone|plyr, "convince_friendship_verify", [
  ], "If it will not please you, then I'll try something else.", "lord_pretalk", [
  ]],

  # dlga_convince_friendship_go_on:convince_accept
  [anyone, "convince_friendship_go_on", [
  ], "All right then, {playername}, I will accept this for your sake. But remember, you owe me for this.", "convince_accept", [
    (store_sub, ":diff_val", 0, "$convince_relation_penalty"),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", ":diff_val"),
  ]],

  # dlga_convince_friendship:lord_pretalk
  [anyone, "convince_friendship", [
    (ge, "$g_talk_troop_relation", -5),
  ], "I don't think I owe you such a favor {playername}. I see no reason to accept this for you.", "lord_pretalk", [
  ]],

  # dlga_convince_friendship:lord_pretalk.1
  [anyone, "convince_friendship", [
  ], "Is this a joke? You've some nerve asking me for favours, {playername}, and let me assure you you'll get none.", "lord_pretalk", [
  ]],

  # dlga_convince_persuade_begin:convince_persuade_begin_2
  [anyone, "convince_persuade_begin", [
    (troop_get_slot, ":last_persuasion_time", "$g_talk_troop", slot_troop_last_persuasion_time),
    (store_current_hours, ":cur_hours"),
    (store_add, ":valid_time", ":last_persuasion_time", 24),
    (gt, ":cur_hours", ":valid_time"),
  ], "Very well. Make your case.", "convince_persuade_begin_2", [
  ]],

  # dlga_convince_persuade_begin_2:convince_persuade
  [anyone|plyr, "convince_persuade_begin_2", [
  ], "[Attempt to persuade]", "convince_persuade", [
    (try_begin),
      (store_random_in_range, ":rand_val", 0, 100),
      (neg|ge, ":rand_val", 30),
      (store_current_hours, ":cur_hours"),
      (troop_set_slot, "$g_talk_troop", slot_troop_last_persuasion_time, ":cur_hours"),
    (try_end),
    (store_skill_level, ":skill_level", skl_persuasion, trp_player),
    (store_add, ":sum_val", ":skill_level", 5),
    (store_random_in_range, ":rand_val_2", 0, ":sum_val"),
    (store_random_in_range, ":rand_val_3", 0, ":sum_val"),
    (store_add, ":rand_val", ":rand_val_2", ":rand_val_3"),
    (assign, ":convince_value", "$convince_value"),
    (convert_to_fixed_point, ":convince_value"),
    (store_sqrt, ":convince_value", ":convince_value"),
    (convert_from_fixed_point, ":convince_value"),
    (val_div, ":convince_value", 10),
    (val_add, ":convince_value", 4),
    (store_sub, "$persuasion_strength", ":rand_val", ":convince_value"),
    (val_mul, "$persuasion_strength", 20),
    (assign, reg5, "$persuasion_strength"),
    (val_sub, "$convince_value", "$persuasion_strength"),
    (quest_set_slot, "$g_convince_quest", slot_quest_convince_value, "$convince_value"),
    (str_store_troop_name, s50, "$g_talk_troop"),
    (troop_get_type, reg51, "$g_talk_troop"),
    (val_mod, reg51, 2),
    (try_begin),
      (neg|ge, "$persuasion_strength", -30),
      (str_store_string, s5, "str_persuasion_summary_very_bad"),
    (else_try),
      (neg|ge, "$persuasion_strength", -10),
      (str_store_string, s5, "str_persuasion_summary_bad"),
    (else_try),
      (neg|ge, "$persuasion_strength", 10),
      (str_store_string, s5, "str_persuasion_summary_average"),
    (else_try),
      (neg|ge, "$persuasion_strength", 30),
      (str_store_string, s5, "str_persuasion_summary_good"),
    (else_try),
      (str_store_string, s5, "str_persuasion_summary_very_good"),
    (try_end),
    (dialog_box, "@{s5} (Persuasion strength: {reg5})", "@Persuasion Attempt"),
  ]],

  # dlga_convince_persuade_begin_2:convince_begin
  [anyone|plyr, "convince_persuade_begin_2", [
  ], "Wait, perhaps there is another way to convince you.", "convince_begin", [
  ]],

  # dlga_convince_persuade_begin:lord_pretalk
  [anyone, "convince_persuade_begin", [
  ], "By God's grace, {playername}! Haven't we talked enough already? I am tired of listening to you, and I do not want to hear any more of it right now.", "lord_pretalk", [
  ]],

  # dlga_convince_persuade:convince_accept
  [anyone, "convince_persuade", [
    (neg|gt, "$convince_value", 0),
  ], "All right, all right. You have persuaded me to it. I'll go ahead with what you suggest.", "convince_accept", [
  ]],

  # dlga_convince_persuade:convince_options
  [anyone, "convince_persuade", [
    (gt, "$persuasion_strength", 5),
  ], "You've a point, {playername}, I'll admit that much. However I am not yet convinced I should do as you bid.", "convince_options", [
  ]],

  # dlga_convince_persuade:convince_options.1
  [anyone, "convince_persuade", [
    (gt, "$persuasion_strength", -5),
  ], "Enough, {playername}. You've a lot of arguments, but I find none of them truly convincing. I stand by what I said before.", "convince_options", [
  ]],

  # dlga_convince_persuade:convince_options.2
  [anyone, "convince_persuade", [
  ], "Truthfully, {playername}, I fail to see the virtue of your reasoning. What you ask for makes even less sense now than it did before.", "convince_options", [
  ]],

  # dlga_start:siege_won_seneschal_1
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_seneschal),
    (eq, "$talk_context", tc_siege_won_seneschal),
    (str_store_party_name, s1, "$g_encountered_party"),
  ], "I must congratulate you on your victory, my {lord/lady}. Welcome to {s1}. We, the housekeepers of this castle, are at your service.", "siege_won_seneschal_1", [
  ]],

  # dlga_siege_won_seneschal_1:siege_won_seneschal_2
  [anyone|plyr, "siege_won_seneschal_1", [
  ], "Are you the seneschal?", "siege_won_seneschal_2", [
  ]],

  # dlga_siege_won_seneschal_2:siege_won_seneschal_3
  [anyone, "siege_won_seneschal_2", [
  ], "Indeed I am, my {lord/lady}. I have always served the masters of {s1} to the best of my ability, whichever side they might be on. Thus you may count on my utmost loyalty for as long as you are the {lord/lady} of this place. Now, do you intend to keep me on as the seneschal? I promise you will not be disappointed.", "siege_won_seneschal_3", [
  ]],

  # dlga_siege_won_seneschal_3:siege_won_seneschal_4
  [anyone|plyr, "siege_won_seneschal_3", [
  ], "Very well, you may keep your post for the time being.", "siege_won_seneschal_4", [
  ]],

  # dlga_siege_won_seneschal_3:siege_won_seneschal_4.1
  [anyone|plyr, "siege_won_seneschal_3", [
  ], "You can stay, but I shall be keeping a close watch on you.", "siege_won_seneschal_4", [
  ]],

  # dlga_siege_won_seneschal_4:siege_won_seneschal_5
  [anyone, "siege_won_seneschal_4", [
  ], "Thank you, my {lord/lady}. If you do not mind my impudence, may I inquire as to what you wish to do with the castle?", "siege_won_seneschal_5", [
  ]],

  # dlga_siege_won_seneschal_5:siege_won_seneschal_6
  [anyone|plyr, "siege_won_seneschal_5", [
  ], "I will sell it to another lord.", "siege_won_seneschal_6", [
  ]],

  # dlga_siege_won_seneschal_5:siege_won_seneschal_6.1
  [anyone|plyr, "siege_won_seneschal_5", [
  ], "I intend to claim it for myself.", "siege_won_seneschal_6", [
  ]],

  # dlga_siege_won_seneschal_5:siege_won_seneschal_list_options
  [anyone|plyr, "siege_won_seneschal_5", [
  ], "I haven't given it much thought. What are my options?", "siege_won_seneschal_list_options", [
  ]],

  # dlga_siege_won_seneschal_list_options:siege_won_seneschal_list_options_2
  [anyone, "siege_won_seneschal_list_options", [
  ], "According to our laws and traditions, you can do one of several things. First, you could station a garrison here to protect the castle from any immediate counterattacks, then request an audience with some wealthy lord and ask him to make you an offer. It would be worth a tidy sum, believe you me. If you do not wish to sell, then you will have to find yourself a liege lord and protector who would accept homage from you. Without a royal investiture and an army at your back, you would have a difficult time holding on to the castle. Both you and {s1} would become great big targets for any man with a few soldiers and a scrap of ambition. ", "siege_won_seneschal_list_options_2", [
  ]],

  # dlga_siege_won_seneschal_list_options_2:siege_won_seneschal_list_options_3
  [anyone|plyr, "siege_won_seneschal_list_options_2", [
  ], "What do you mean, a liege lord and protector? I won this place by my own hand, I don't need anyone else!", "siege_won_seneschal_list_options_3", [
  ]],

  # dlga_siege_won_seneschal_list_options_3:siege_won_seneschal_list_options_4
  [anyone, "siege_won_seneschal_list_options_3", [
  ], "Of course you don't, my {lord/lady}. However, no lord in the land will recognize your claim to the castle unless it is verified by royal decree. They would call {s1} an outlaw stronghold and take it from you at the earliest opportunity. Surely not even you could stand against a whole army.", "siege_won_seneschal_list_options_4", [
  ]],

  # dlga_siege_won_seneschal_list_options_4:siege_won_seneschal_6
  [anyone|plyr, "siege_won_seneschal_list_options_4", [
  ], "Hmm. I'll give it some thought.", "siege_won_seneschal_6", [
  ]],

  # dlga_siege_won_seneschal_6:close_window
  [anyone, "siege_won_seneschal_6", [
  ], "I am very pleased to hear it, my {lord/lady}. I am only trying to serve you to the best of my ability. Now, if at any time you find you have further need of me, I will be in the great hall arranging a smooth handover of the castle to your forces. ", "close_window", [
  ]],

  # dlga_start:seneschal_intro_1
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_seneschal),
    (eq, "$g_talk_troop_met", 0),
    (str_store_party_name, s1, "$g_encountered_party"),
  ], "Good day, {sir/madam}. I do nott believe I've seen you here before. Let me extend my welcome to you as the seneschal of {s1}.", "seneschal_intro_1", [
  ]],

  # dlga_seneschal_intro_1:seneschal_intro_1a
  [anyone|plyr, "seneschal_intro_1", [
  ], "A pleasure to meet you, {s65}.", "seneschal_intro_1a", [
  ]],

  # dlga_seneschal_intro_1a:seneschal_talk
  [anyone, "seneschal_intro_1a", [
  ], "How can I help you?", "seneschal_talk", [
  ]],

  # dlga_seneschal_intro_1:seneschal_intro_1b
  [anyone|plyr, "seneschal_intro_1", [
  ], "What exactly do you do here?", "seneschal_intro_1b", [
  ]],

  # dlga_seneschal_intro_1b:seneschal_talk
  [anyone, "seneschal_intro_1b", [
  ], "Ah, a seneschal's duties are many, good {sire/woman}. For example, I collect the rents from my lord's estates, I manage the castle's storerooms, I deal with the local peasantry, I take care of castle staff, I arrange supplies for the garrison... All mundane matters on this fief are my responsibility, on behalf of my lord. Everything except commanding the soldiers themselves.", "seneschal_talk", [
  ]],

  # dlga_start:seneschal_talk
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_seneschal),
  ], "Good day, {sir/madam}.", "seneschal_talk", [
  ]],

  # dlga_seneschal_pretalk:seneschal_talk
  [anyone, "seneschal_pretalk", [
  ], "Anything else?", "seneschal_talk", [
  ]],

  # dlga_seneschal_talk:seneschal_ask_something
  [anyone|plyr, "seneschal_talk", [
    (store_relation, ":relation", "fac_player_supporters_faction", "$g_encountered_party_faction"),
    (ge, ":relation", 0),
  ], "I would like to ask you a question...", "seneschal_ask_something", [
  ]],

  # dlga_seneschal_talk:seneschal_ask_about_someone
  [anyone|plyr, "seneschal_talk", [
    (store_relation, ":relation", "fac_player_supporters_faction", "$g_encountered_party_faction"),
    (ge, ":relation", 0),
  ], "I wish to know more about someone...", "seneschal_ask_about_someone", [
  ]],

  # dlga_seneschal_ask_about_someone:seneschal_ask_about_someone_2
  [anyone, "seneschal_ask_about_someone", [
  ], "Perhaps I may be able to help. Whom did you have in mind?", "seneschal_ask_about_someone_2", [
  ]],

  # dlga_seneschal_ask_about_someone_2:seneschal_ask_about_someone_3
  [anyone|plyr|repeat_for_troops, "seneschal_ask_about_someone_2", [
    (store_repeat_object, ":troop_no"),
    (is_between, ":troop_no", heroes_begin, heroes_end),
    (store_troop_faction, ":faction_no", ":troop_no"),
    (eq, "$g_encountered_party_faction", ":faction_no"),
    (str_store_troop_name, s1, ":troop_no"),
  ], "{s1}", "seneschal_ask_about_someone_3", [
    (store_repeat_object, "$hero_requested_to_learn_relations"),
  ]],

  # dlga_seneschal_ask_about_someone_2:seneschal_pretalk
  [anyone|plyr, "seneschal_ask_about_someone_2", [
  ], "Never mind.", "seneschal_pretalk", [
  ]],

  # dlga_seneschal_ask_about_someone_3:seneschal_ask_about_someone_4
  [anyone, "seneschal_ask_about_someone_3", [
    (call_script, "script_troop_write_family_relations_to_s1", "$hero_requested_to_learn_relations"),
    (call_script, "script_troop_write_owned_centers_to_s2", "$hero_requested_to_learn_relations"),
  ], "{s2}{s1}", "seneschal_ask_about_someone_4", [
    (add_troop_note_from_dialog, "$hero_requested_to_learn_relations", 2),
  ]],

  # dlga_seneschal_ask_about_someone_relation:seneschal_ask_about_someone_4
  [anyone, "seneschal_ask_about_someone_relation", [
    (call_script, "script_troop_count_number_of_enemy_troops", "$hero_requested_to_learn_relations"),
    (assign, ":no_enemies", reg0),
    (try_begin),
      (gt, ":no_enemies", 1),
      (try_for_range, ":i_enemy", 1, ":no_enemies"),
        (store_add, ":slot_no", slot_troop_enemies_begin, ":i_enemy"),
        (troop_get_slot, ":cur_enemy", "$hero_requested_to_learn_relations", ":slot_no"),
        (str_store_troop_name_link, s50, ":cur_enemy"),
        (try_begin),
          (eq, ":i_enemy", 1),
          (troop_get_slot, ":cur_enemy", "$hero_requested_to_learn_relations", slot_troop_enemy_1),
          (str_store_troop_name_link, s51, ":cur_enemy"),
          (str_store_string, s51, "str_s50_and_s51"),
        (else_try),
          (str_store_string, s51, "str_s50_comma_s51"),
        (try_end),
      (try_end),
    (else_try),
      (eq, ":no_enemies", 1),
      (troop_get_slot, ":cur_enemy", "$hero_requested_to_learn_relations", slot_troop_enemy_1),
      (str_store_troop_name_link, s51, ":cur_enemy"),
    (else_try),
      (str_store_string, s51, "str_noone"),
    (try_end),
    (troop_get_type, reg1, "$hero_requested_to_learn_relations"),
    (val_mod, reg1, 2),
  ], "{reg1?She:He} hates {s51}.", "seneschal_ask_about_someone_4", [
    (add_troop_note_from_dialog, "$hero_requested_to_learn_relations", 3),
  ]],

  # dlga_seneschal_ask_about_someone_4:seneschal_ask_about_someone_relation
  [anyone|plyr, "seneschal_ask_about_someone_4", [
  ], "Where does {s1} stand with others?.", "seneschal_ask_about_someone_relation", [
  ]],

  # dlga_seneschal_ask_about_someone_4:seneschal_pretalk
  [anyone|plyr, "seneschal_ask_about_someone_4", [
  ], "My thanks, that was helpful.", "seneschal_pretalk", [
  ]],

  # dlga_seneschal_talk:close_window
  [anyone|plyr, "seneschal_talk", [
  ], "I must take my leave of you now. Farewell.", "close_window", [
  ]],

  # dlga_seneschal_ask_something:seneschal_ask_something_2
  [anyone, "seneschal_ask_something", [
  ], "I'll do what I can to help, of course. What did you wish to ask?", "seneschal_ask_something_2", [
  ]],

  # dlga_seneschal_ask_something_2:seneschal_ask_location
  [anyone|plyr, "seneschal_ask_something_2", [
  ], "Perhaps you know where to find someone...", "seneschal_ask_location", [
  ]],

  # dlga_seneschal_ask_location:seneschal_ask_location_2
  [anyone, "seneschal_ask_location", [
  ], "Well, a man in my position does hear a lot of things. Of whom were you thinking?", "seneschal_ask_location_2", [
  ]],

  # dlga_seneschal_ask_location_2:seneschal_ask_location_3
  [anyone|plyr|repeat_for_troops, "seneschal_ask_location_2", [
    (store_repeat_object, ":troop_no"),
    (is_between, ":troop_no", heroes_begin, heroes_end),
    (store_troop_faction, ":faction_no", ":troop_no"),
    (eq, "$g_encountered_party_faction", ":faction_no"),
    (str_store_troop_name, s1, ":troop_no"),
  ], "{s1}", "seneschal_ask_location_3", [
    (store_repeat_object, "$hero_requested_to_learn_location"),
  ]],

  # dlga_seneschal_ask_location_2:seneschal_pretalk
  [anyone|plyr, "seneschal_ask_location_2", [
  ], "Never mind.", "seneschal_pretalk", [
  ]],

  # dlga_seneschal_ask_location_3:seneschal_pretalk
  [anyone, "seneschal_ask_location_3", [
    (call_script, "script_get_information_about_troops_position", "$hero_requested_to_learn_location", 0),
  ], "{s1}", "seneschal_pretalk", [
  ]],

  # dlga_start:close_window.69
  [anyone, "start", [
    (eq, "$caravan_escort_state", 1),
    (eq, "$g_encountered_party", "$caravan_escort_party_id"),
    (neg|gt, "$talk_context", 2),
    (store_distance_to_party_from_party, reg0, "$caravan_escort_destination_town", "$caravan_escort_party_id"),
    (neg|ge, reg0, 5),
    (str_store_party_name, s3, "$caravan_escort_destination_town"),
    (assign, reg3, "$caravan_escort_agreed_reward"),
  ], "There! I can see the walls of {s3} in the distance. We've made it safely. Here, take this purse of {reg3} denars, as I promised. I hope we can travel together again someday.", "close_window", [
    (assign, "$caravan_escort_state", 0),
    (call_script, "script_troop_add_gold", 0, "$caravan_escort_agreed_reward"),
    (assign, reg4, "$caravan_escort_agreed_reward"),
    (val_mul, reg4, 1),
    (add_xp_as_reward, reg4),
    (try_begin),
      (this_or_next|eq, "$background_answer_3", cb3_eunuch),
      (eq, "$background_answer_3", cb3_courtesan),
      (call_script, "script_troop_add_gold", 0, "$caravan_escort_agreed_reward"),
      (assign, reg4, "$caravan_escort_agreed_reward"),
      (val_mul, reg4, 1),
      (add_xp_as_reward, reg4),
    (try_end),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:talk_caravan_escort
  [anyone, "start", [
    (eq, "$caravan_escort_state", 1),
    (eq, "$g_encountered_party", "$caravan_escort_party_id"),
    (eq, "$talk_context", tc_party_encounter),
  ], "We've made it this far... Is everything clear up ahead?", "talk_caravan_escort", [
  ]],

  # dlga_talk_caravan_escort:talk_caravan_escort_2a
  [anyone|plyr, "talk_caravan_escort", [
  ], "There might be bandits nearby. Stay close.", "talk_caravan_escort_2a", [
  ]],

  # dlga_talk_caravan_escort_2a:close_window
  [anyone, "talk_caravan_escort_2a", [
  ], "Trust me, {playername}, we're already staying as close to you as we can. Lead the way.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_talk_caravan_escort:talk_caravan_escort_2b
  [anyone|plyr, "talk_caravan_escort", [
  ], "No sign of trouble, we can breathe easy.", "talk_caravan_escort_2b", [
  ]],

  # dlga_talk_caravan_escort_2b:close_window
  [anyone, "talk_caravan_escort_2b", [
  ], "I'll breathe easy when we reach {s1} and not a moment sooner. Let's keep moving.", "close_window", [
    (str_store_party_name, s1, "$caravan_escort_destination_town"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:merchant_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_encountered_party_type", 11),
    (party_slot_ge, "$g_encountered_party", slot_party_last_toll_paid_hours, "$g_current_hours"),
  ], "What do you want? We paid our toll to you less than three days ago.", "merchant_talk", [
  ]],

  # dlga_start:merchant_talk.1
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_encountered_party_type", 11),
    (ge, "$g_encountered_party_relation", 0),
  ], "Hail, friend.", "merchant_talk", [
  ]],

  # dlga_start:merchant_talk.2
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_encountered_party_type", 11),
    (neg|ge, "$g_encountered_party_relation", 0),
    (eq, "$g_encountered_party_faction", fac_merchants),
  ], "What do you want? We are but simple merchants, we've no quarrel with you, so leave us alone.", "merchant_talk", [
  ]],

  # dlga_start:merchant_talk.3
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_encountered_party_type", 11),
    (neg|ge, "$g_encountered_party_relation", 0),
    (faction_get_slot, ":leader", "$g_encountered_party_faction", slot_faction_leader),
    (str_store_troop_name, s9, ":leader"),
  ], "Be warned, knave! This caravan is under the protection of {s9}. Step out of our way or you will face his fury!", "merchant_talk", [
  ]],

  # dlga_start:merchant_talk.4
  [anyone, "start", [
    (party_slot_eq, "$g_encountered_party", slot_party_type, spt_kingdom_caravan),
    (this_or_next|eq, "$talk_context", tc_party_encounter),
    (eq, "$talk_context", tc_town_talk),
  ], "Yes? What do you want?", "merchant_talk", [
  ]],

  # dlga_merchant_pretalk:merchant_talk
  [anyone, "merchant_pretalk", [
  ], "Anything else?", "merchant_talk", [
  ]],

  # dlga_merchant_talk:caravan_start_war_quest_1
  [anyone|plyr, "merchant_talk", [
    (neg|gt, "$talk_context", 2),
    (check_quest_active, "qst_raid_caravan_to_start_war"),
    (neg|check_quest_concluded, qst_raid_caravan_to_start_war),
    (quest_slot_eq, qst_raid_caravan_to_start_war, slot_quest_target_faction, "$g_encountered_party_faction"),
    (str_store_faction_name, s17, "$players_kingdom"),
  ], "You are trespassing in {s17} territory. I am confiscating this caravan and all its goods!", "caravan_start_war_quest_1", [
  ]],

  # dlga_caravan_start_war_quest_1:caravan_start_war_quest_2
  [anyone, "caravan_start_war_quest_1", [
    (str_store_faction_name, s17, "$players_kingdom"),
  ], "What? What nonsense is this? We are nowhere near your territory, {mate/wench}, and moreover we have a peace treaty with {s17}!", "caravan_start_war_quest_2", [
  ]],

  # dlga_caravan_start_war_quest_2:merchant_attack
  [anyone|plyr, "caravan_start_war_quest_2", [
  ], "We'll see about that! Defend yourselves!", "merchant_attack", [
  ]],

  # dlga_caravan_start_war_quest_2:close_window
  [anyone|plyr, "caravan_start_war_quest_2", [
  ], "Never mind, 'twas but a joke. Farewell.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_merchant_talk:merchant_talk_offer
  [anyone|plyr, "merchant_talk", [
    (neg|gt, "$talk_context", 2),
    (eq, "$g_encountered_party_faction", "$players_kingdom"),
  ], "I have an offer for you.", "merchant_talk_offer", [
  ]],

  # dlga_merchant_talk_offer:merchant_talk_offer_2
  [anyone, "merchant_talk_offer", [
  ], "What is it?", "merchant_talk_offer_2", [
  ]],

  # dlga_merchant_talk_offer_2:caravan_offer_protection
  [anyone|plyr, "merchant_talk_offer_2", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$g_encountered_party_faction", "$players_kingdom"),
  ], "I can escort you to your destination for a price.", "caravan_offer_protection", [
  ]],

  # dlga_merchant_talk_offer_2:merchant_pretalk
  [anyone|plyr, "merchant_talk_offer_2", [
  ], "Nothing. Forget it", "merchant_pretalk", [
  ]],

  # dlga_merchant_talk:merchant_demand
  [anyone|plyr, "merchant_talk", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|party_slot_ge, "$g_encountered_party", slot_party_last_toll_paid_hours, "$g_current_hours"),
  ], "I demand something from you!", "merchant_demand", [
  ]],

  # dlga_merchant_demand:merchant_demand_2
  [anyone, "merchant_demand", [
    (eq, "$talk_context", tc_party_encounter),
  ], "What do you want?", "merchant_demand_2", [
  ]],

  # dlga_merchant_demand_2:merchant_demand_toll
  [anyone|plyr, "merchant_demand_2", [
    (neg|eq, "$g_encountered_party_faction", "$players_kingdom"),
  ], "There is a toll for free passage here!", "merchant_demand_toll", [
  ]],

  # dlga_merchant_demand_toll:merchant_demand_toll_2
  [anyone, "merchant_demand_toll", [
    (gt, "$g_strength_ratio", 70),
    (store_div, reg6, "$g_ally_strength", 2),
    (val_add, reg6, 40),
    (assign, "$temp", reg6),
  ], "Please, I don't want any trouble. I can give you {reg6} denars, just let us go.", "merchant_demand_toll_2", [
  ]],

  # dlga_merchant_demand_toll:merchant_demand_toll_2.1
  [anyone, "merchant_demand_toll", [
    (store_div, reg6, "$g_ally_strength", 4),
    (val_add, reg6, 10),
    (assign, "$temp", reg6),
  ], "I don't want any trouble. I can give you {reg6} denars if you'll let us go.", "merchant_demand_toll_2", [
  ]],

  # dlga_merchant_demand_toll_2:merchant_demand_toll_accept
  [anyone|plyr, "merchant_demand_toll_2", [
  ], "Agreed, hand it over and you may go in peace.", "merchant_demand_toll_accept", [
  ]],

  # dlga_merchant_demand_toll_accept:close_window
  [anyone, "merchant_demand_toll_accept", [
    (assign, reg6, "$temp"),
  ], "Very well then. Here's {reg6} denars. ", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_troop_add_gold", 0, "$temp"),
    (store_add, ":toll_finish_time", "$g_current_hours", merchant_toll_duration),
    (party_set_slot, "$g_encountered_party", slot_party_last_toll_paid_hours, ":toll_finish_time"),
    (try_begin),
      (ge, "$g_encountered_party_relation", -5),
      (store_relation, ":rel", "$g_encountered_party_faction", "fac_player_supporters_faction"),
      (try_begin),
        (gt, ":rel", 0),
        (val_sub, ":rel", 1),
      (try_end),
      (val_sub, ":rel", 1),
      (call_script, "script_set_player_relation_with_faction", "$g_encountered_party_faction", ":rel"),
    (try_end),
    (call_script, "script_add_log_entry", logent_caravan_accosted, 0, -1, -1, "$g_encountered_party_faction"),
    (assign, reg6, "$temp"),
  ]],

  # dlga_merchant_demand_toll_2:merchant_pretalk
  [anyone|plyr, "merchant_demand_toll_2", [
  ], "I changed my mind, I can't take your money.", "merchant_pretalk", [
  ]],

  # dlga_merchant_demand_toll_2:merchant_attack
  [anyone|plyr, "merchant_demand_toll_2", [
  ], "No, I want everything you have! [Attack]", "merchant_attack", [
  ]],

  # dlga_merchant_demand_2:merchant_attack_begin
  [anyone|plyr, "merchant_demand_2", [
    (neg|eq, "$g_encountered_party_faction", "$players_kingdom"),
  ], "Hand over your gold and valuables now!", "merchant_attack_begin", [
  ]],

  # dlga_merchant_demand_2:merchant_pretalk
  [anyone|plyr, "merchant_demand_2", [
  ], "Nothing. Forget it.", "merchant_pretalk", [
  ]],

  # dlga_merchant_attack_begin:merchant_attack_verify
  [anyone, "merchant_attack_begin", [
  ], "Are you robbing us?", "merchant_attack_verify", [
  ]],

  # dlga_merchant_attack_verify:merchant_attack_verify_norob
  [anyone|plyr, "merchant_attack_verify", [
  ], "Robbing you? No, no! It was a joke.", "merchant_attack_verify_norob", [
  ]],

  # dlga_merchant_attack_verify_norob:close_window
  [anyone, "merchant_attack_verify_norob", [
  ], "God, don't joke about that, {lad/lass}. For a moment I thought we were in real trouble.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_merchant_attack_verify:merchant_attack
  [anyone|plyr, "merchant_attack_verify", [
  ], "Of course I'm robbing you. Now hand over your goods.", "merchant_attack", [
  ]],

  # dlga_merchant_attack:close_window
  [anyone, "merchant_attack", [
  ], "Damn you, you won't get anything from us without a fight!", "close_window", [
    (store_relation, ":rel", "$g_encountered_party_faction", "fac_player_supporters_faction"),
    (try_begin),
      (gt, ":rel", 0),
      (val_sub, ":rel", 10),
    (try_end),
    (val_sub, ":rel", 5),
    (call_script, "script_set_player_relation_with_faction", "$g_encountered_party_faction", ":rel"),
    (call_script, "script_add_log_entry", logent_caravan_accosted, 0, -1, -1, "$g_encountered_party_faction"),
  ]],

  # dlga_caravan_offer_protection:caravan_offer_protection_2
  [anyone, "caravan_offer_protection", [
  ], "These roads are dangerous indeed. One can never have enough protection.", "caravan_offer_protection_2", [
    (get_party_ai_object, ":caravan_destination", "$g_encountered_party"),
    (store_distance_to_party_from_party, "$caravan_distance_to_target", ":caravan_destination", "$g_encountered_party"),
    (assign, "$caravan_escort_offer", "$caravan_distance_to_target"),
    (val_sub, "$caravan_escort_offer", 10),
    (call_script, "script_party_calculate_strength", 0, 0),
    (assign, ":player_strength", reg0),
    (val_min, ":player_strength", 200),
    (val_add, ":player_strength", 20),
    (val_mul, "$caravan_escort_offer", ":player_strength"),
    (val_div, "$caravan_escort_offer", 50),
    (val_max, "$caravan_escort_offer", 5),
  ]],

  # dlga_caravan_offer_protection_2:close_window
  [anyone, "caravan_offer_protection_2", [
    (neg|ge, "$caravan_distance_to_target", 10),
  ], "An escort? We're almost there already! Thank you for the offer, though.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_caravan_offer_protection_2:caravan_offer_protection_3
  [anyone, "caravan_offer_protection_2", [
    (get_party_ai_object, ":party_no", "$g_encountered_party"),
    (str_store_party_name, s1, ":party_no"),
    (assign, reg2, "$caravan_escort_offer"),
  ], "We are heading to {s1}. I will pay you {reg2} denars if you escort us there.", "caravan_offer_protection_3", [
  ]],

  # dlga_caravan_offer_protection_3:caravan_offer_protection_4
  [anyone|plyr, "caravan_offer_protection_3", [
  ], "Agreed.", "caravan_offer_protection_4", [
  ]],

  # dlga_caravan_offer_protection_4:caravan_offer_protection_5
  [anyone, "caravan_offer_protection_4", [
  ], "I want you to stay close to us along the way. We'll need your help if we get ambushed by bandits.", "caravan_offer_protection_5", [
  ]],

  # dlga_caravan_offer_protection_5:caravan_offer_protection_6
  [anyone|plyr, "caravan_offer_protection_5", [
  ], "Don't worry, you can trust me.", "caravan_offer_protection_6", [
  ]],

  # dlga_caravan_offer_protection_6:close_window
  [anyone, "caravan_offer_protection_6", [
    (get_party_ai_object, ":party_no", "$g_encountered_party"),
    (str_store_party_name, s1, ":party_no"),
  ], "Good. Come and collect your money when we're within sight of {s1}. For now, let's just get underway.", "close_window", [
    (get_party_ai_object, ":caravan_destination", "$g_encountered_party"),
    (assign, "$caravan_escort_destination_town", ":caravan_destination"),
    (assign, "$caravan_escort_party_id", "$g_encountered_party"),
    (assign, "$caravan_escort_agreed_reward", "$caravan_escort_offer"),
    (assign, "$caravan_escort_state", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_caravan_offer_protection_3:caravan_offer_protection_4b
  [anyone|plyr, "caravan_offer_protection_3", [
  ], "Forget it.", "caravan_offer_protection_4b", [
  ]],

  # dlga_caravan_offer_protection_4b:close_window
  [anyone, "caravan_offer_protection_4b", [
  ], "Perhaps another time, then.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_merchant_talk:talk_caravan_enemy_2
  [anyone|plyr, "merchant_talk", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|ge, "$g_talk_troop_faction_relation", 0),
  ], "Not so fast. First, hand over all your goods and money.", "talk_caravan_enemy_2", [
  ]],

  # dlga_talk_caravan_enemy_2:close_window
  [anyone, "talk_caravan_enemy_2", [
  ], "Never. It is our duty to protect these goods. You shall have to fight us, brigand!", "close_window", [
    (store_relation, ":rel", "$g_encountered_party_faction", "fac_player_supporters_faction"),
    (val_min, ":rel", 0),
    (val_sub, ":rel", 4),
    (call_script, "script_set_player_relation_with_faction", "$g_encountered_party_faction", ":rel"),
    (call_script, "script_add_log_entry", logent_caravan_accosted, 0, -1, -1, "$g_encountered_party_faction"),
  ]],

  # dlga_merchant_talk:close_window
  [anyone|plyr, "merchant_talk", [
  ], "[Leave]", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:prison_guard_players
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_prison_guard_troop, "$g_talk_troop"),
    (this_or_next|eq, "$g_encountered_party_faction", fac_player_supporters_faction),
    (party_slot_eq, "$g_encountered_party", slot_town_lord, 0),
  ], "Good day, my {lord/lady}. Will you be visiting the prison?", "prison_guard_players", [
  ]],

  # dlga_prison_guard_players:close_window
  [anyone|plyr, "prison_guard_players", [
  ], "Yes. Unlock the door.", "close_window", [
    (call_script, "script_enter_dungeon", "$current_town", mst_visit_town_castle),
  ]],

  # dlga_prison_guard_players:close_window.1
  [anyone|plyr, "prison_guard_players", [
  ], "No, not now.", "close_window", [
  ]],

  # dlga_start:prison_guard_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_prison_guard_troop, "$g_talk_troop"),
  ], "Yes? What do you want?", "prison_guard_talk", [
  ]],

  # dlga_prison_guard_talk:prison_guard_ask_prisoners
  [anyone|plyr, "prison_guard_talk", [
  ], "Who is imprisoned here?", "prison_guard_ask_prisoners", [
  ]],

  # dlga_prison_guard_talk:prison_guard_visit_prison
  [anyone|plyr, "prison_guard_talk", [
  ], "I want to speak with a prisoner.", "prison_guard_visit_prison", [
  ]],

  # dlga_prison_guard_ask_prisoners:prison_guard_talk
  [anyone, "prison_guard_ask_prisoners", [
  ], "Currently, {s51} {reg1?are:is} imprisoned here.", "prison_guard_talk", [
    (party_clear, p_temp_party),
    (assign, ":num_heroes", 0),
    (party_get_num_prisoner_stacks, ":num_stacks", "$g_encountered_party"),
    (try_for_range, ":i_stack", 0, ":num_stacks"),
      (party_prisoner_stack_get_troop_id, ":stack_troop", "$g_encountered_party", ":i_stack"),
      (troop_is_hero, ":stack_troop"),
      (party_add_members, "p_temp_party", ":stack_troop", 1),
      (val_add, ":num_heroes", 1),
    (try_end),
    (call_script, "script_print_party_members", p_temp_party),
    (try_begin),
      (gt, ":num_heroes", 1),
      (assign, reg1, 1),
    (else_try),
      (assign, reg1, 0),
    (try_end),
  ]],

  # dlga_prison_guard_visit_prison:close_window
  [anyone, "prison_guard_visit_prison", [
    (this_or_next|faction_slot_eq, "$g_encountered_party_faction", slot_faction_marshall, 0),
    (this_or_next|party_slot_eq, "$g_encountered_party", slot_town_lord, 0),
    (eq, "$g_encountered_party_faction", "$players_kingdom"),
  ], "Of course, {sir/madam}. Go in.", "close_window", [
    (call_script, "script_enter_dungeon", "$current_town", mst_visit_town_castle),
  ]],

  # dlga_prison_guard_visit_prison:prison_guard_visit_prison_2
  [anyone, "prison_guard_visit_prison", [
  ], "You need to get permission from the lord to talk to prisoners.", "prison_guard_visit_prison_2", [
  ]],

  # dlga_prison_guard_visit_prison_2:close_window
  [anyone|plyr, "prison_guard_visit_prison_2", [
  ], "All right then. I'll try that.", "close_window", [
  ]],

  # dlga_prison_guard_visit_prison_2:prison_guard_visit_prison_3
  [anyone|plyr, "prison_guard_visit_prison_2", [
  ], "Come on now. I thought you were the boss here.", "prison_guard_visit_prison_3", [
  ]],

  # dlga_prison_guard_visit_prison_3:prison_guard_visit_prison_4
  [anyone, "prison_guard_visit_prison_3", [
  ], "He-heh. You got that right. Still, I can't let you into the prison.", "prison_guard_visit_prison_4", [
  ]],

  # dlga_prison_guard_visit_prison_4:close_window
  [anyone|plyr, "prison_guard_visit_prison_4", [
  ], "All right then. I'll leave now.", "close_window", [
  ]],

  # dlga_prison_guard_visit_prison_4:prison_guard_visit_prison_5
  [anyone|plyr, "prison_guard_visit_prison_4", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 100),
  ], "I found a purse with 100 denars a few paces away. I reckon it belongs to you.", "prison_guard_visit_prison_5", [
  ]],

  # dlga_prison_guard_visit_prison_5:close_window
  [anyone, "prison_guard_visit_prison_5", [
  ], "Ah! I was looking for this all day. How good of you to bring it back {sir/madam}. Well, now that I know what an honest {man/lady} you are, there can be no harm in letting you inside. Go in.", "close_window", [
    (troop_remove_gold, trp_player, 100),
    (call_script, "script_enter_dungeon", "$current_town", mst_visit_town_castle),
  ]],

  # dlga_prison_guard_talk:close_window
  [anyone|plyr, "prison_guard_talk", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_start:castle_guard_players
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_castle_guard_troop, "$g_talk_troop"),
    (this_or_next|eq, "$g_encountered_party_faction", fac_player_supporters_faction),
    (party_slot_eq, "$g_encountered_party", slot_town_lord, 0),
  ], "Your orders, {Lord/Lady}?", "castle_guard_players", [
  ]],

  # dlga_castle_guard_players:close_window
  [anyone|plyr, "castle_guard_players", [
  ], "Open the door. I'll go in.", "close_window", [
    (call_script, "script_enter_court", "$current_town"),
  ]],

  # dlga_castle_guard_players:close_window.1
  [anyone|plyr, "castle_guard_players", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_start:castle_guard_sneaked_intro_1
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_castle_guard_troop, "$g_talk_troop"),
    (eq, "$sneaked_into_town", 1),
    (gt, "$g_time_since_last_talk", 0),
  ], "Get out of my sight, beggar! You stink!", "castle_guard_sneaked_intro_1", [
  ]],

  # dlga_start:close_window.70
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_castle_guard_troop, "$g_talk_troop"),
    (eq, "$sneaked_into_town", 1),
  ], "Get lost before I lose my temper you vile beggar!", "close_window", [
  ]],

  # dlga_castle_guard_sneaked_intro_1:castle_guard_sneaked_intro_2
  [anyone|plyr, "castle_guard_sneaked_intro_1", [
  ], "I want to enter the hall and speak to the lord.", "castle_guard_sneaked_intro_2", [
  ]],

  # dlga_castle_guard_sneaked_intro_1:close_window
  [anyone|plyr, "castle_guard_sneaked_intro_1", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_castle_guard_sneaked_intro_2:close_window
  [anyone, "castle_guard_sneaked_intro_2", [
  ], "Are you out of your mind, {man/woman}? Beggars are not allowed into the hall. Now get lost or I'll beat you bloody.", "close_window", [
  ]],

  # dlga_start:castle_guard_intro_1
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (faction_slot_eq, "$g_encountered_party_faction", slot_faction_castle_guard_troop, "$g_talk_troop"),
  ], "What do you want?", "castle_guard_intro_1", [
  ]],

  # dlga_castle_guard_intro_1:castle_guard_intro_2
  [anyone|plyr, "castle_guard_intro_1", [
  ], "I want to enter the hall and speak to the lord.", "castle_guard_intro_2", [
  ]],

  # dlga_castle_guard_intro_1:close_window
  [anyone|plyr, "castle_guard_intro_1", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_castle_guard_intro_2:castle_guard_intro_2
  [anyone, "castle_guard_intro_2", [
  ], "You can go in after leaving your weapons with me. No one is allowed to carry arms into the lord's hall.", "castle_guard_intro_2", [
  ]],

  # dlga_castle_guard_intro_2:close_window
  [anyone|plyr, "castle_guard_intro_2", [
  ], "Here, take my arms. I'll go in.", "close_window", [
    (call_script, "script_enter_court", "$current_town"),
  ]],

  # dlga_castle_guard_intro_2:castle_guard_intro_2b
  [anyone|plyr, "castle_guard_intro_2", [
  ], "No, I give my arms to no one.", "castle_guard_intro_2b", [
  ]],

  # dlga_castle_guard_intro_2b:close_window
  [anyone, "castle_guard_intro_2b", [
  ], "Then you can't go in.", "close_window", [
  ]],

  # dlga_start:castle_gate_guard_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_castle_gate),
  ], "What do you want?", "castle_gate_guard_talk", [
  ]],

  # dlga_castle_gate_guard_pretalk:castle_gate_guard_talk
  [anyone, "castle_gate_guard_pretalk", [
  ], "Yes?", "castle_gate_guard_talk", [
  ]],

  # dlga_castle_gate_guard_talk:castle_gate_open
  [anyone|plyr, "castle_gate_guard_talk", [
    (ge, "$g_encountered_party_relation", 0),
  ], "We need shelter for the night. Will you let us in?", "castle_gate_open", [
  ]],

  # dlga_castle_gate_guard_talk:request_meeting_castle_lord
  [anyone|plyr, "castle_gate_guard_talk", [
    (party_slot_ge, "$g_encountered_party", slot_town_lord, 1),
  ], "I want to speak with the lord of the castle.", "request_meeting_castle_lord", [
  ]],

  # dlga_castle_gate_guard_talk:request_meeting_other
  [anyone|plyr, "castle_gate_guard_talk", [
  ], "I want to speak with someone in the castle.", "request_meeting_other", [
  ]],

  # dlga_castle_gate_guard_talk:close_window
  [anyone|plyr, "castle_gate_guard_talk", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_request_meeting_castle_lord:close_window
  [anyone, "request_meeting_castle_lord", [
    (party_get_slot, ":castle_lord", "$g_encountered_party", slot_town_lord),
    (call_script, "script_get_troop_attached_party", ":castle_lord"),
    (eq, "$g_encountered_party", reg0),
    (str_store_troop_name, s2, ":castle_lord"),
    (assign, "$lord_requested_to_talk_to", ":castle_lord"),
  ], "Wait here. {s2} will see you.", "close_window", [
  ]],

  # dlga_request_meeting_castle_lord:castle_gate_guard_pretalk
  [anyone, "request_meeting_castle_lord", [
  ], "My lord is not here now.", "castle_gate_guard_pretalk", [
  ]],

  # dlga_request_meeting_other:request_meeting_3
  [anyone, "request_meeting_other", [
  ], "Who is that?", "request_meeting_3", [
  ]],

  # dlga_request_meeting_3:request_meeting_4
  [anyone|plyr|repeat_for_troops, "request_meeting_3", [
    (store_repeat_object, ":troop_no"),
    (troop_is_hero, ":troop_no"),
    (troop_slot_eq, ":troop_no", slot_troop_occupation, slto_kingdom_hero),
    (call_script, "script_get_troop_attached_party", ":troop_no"),
    (eq, "$g_encountered_party", reg0),
    (str_store_troop_name, s3, ":troop_no"),
  ], "{s3}", "request_meeting_4", [
    (store_repeat_object, "$lord_requested_to_talk_to"),
  ]],

  # dlga_request_meeting_3:close_window
  [anyone|plyr, "request_meeting_3", [
  ], "Never mind.", "close_window", [
    (assign, "$lord_requested_to_talk_to", 0),
  ]],

  # dlga_request_meeting_4:request_meeting_5
  [anyone, "request_meeting_4", [
  ], "Wait there. I'll send him your request.", "request_meeting_5", [
  ]],

  # dlga_request_meeting_5:request_meeting_6
  [anyone|plyr, "request_meeting_5", [
  ], "I'm waiting...", "request_meeting_6", [
  ]],

  # dlga_request_meeting_6:close_window
  [anyone, "request_meeting_6", [
    (call_script, "script_troop_get_player_relation", "$lord_requested_to_talk_to"),
    (assign, ":reg0_val", reg0),
    (gt, ":reg0_val", -20),
  ], "All right. {s2} will talk to you now.", "close_window", [
    (str_store_troop_name, s2, "$lord_requested_to_talk_to"),
  ]],

  # dlga_request_meeting_6:close_window.1
  [anyone, "request_meeting_6", [
    (str_store_troop_name, s2, "$lord_requested_to_talk_to"),
  ], "{s2} says he will not see you. Begone now.", "close_window", [
  ]],

  # dlga_castle_gate_open:close_window
  [anyone, "castle_gate_open", [
    (party_get_slot, ":castle_lord", "$g_encountered_party", slot_town_lord),
    (call_script, "script_get_troop_attached_party", ":castle_lord"),
    (eq, "$g_encountered_party", reg0),
    (ge, "$g_encountered_party_relation", 0),
    (call_script, "script_troop_get_player_relation", ":castle_lord"),
    (assign, ":castle_lord_relation", reg0),
    (ge, ":castle_lord_relation", 5),
    (str_store_troop_name, s2, ":castle_lord"),
  ], "My lord {s2} will be happy to see you {sir/madam}. Come on in. I am opening the gates for you.", "close_window", [
    (assign, "$g_permitted_to_center", 1),
  ]],

  # dlga_castle_gate_open:close_window.1
  [anyone, "castle_gate_open", [
    (party_get_slot, ":lord", "$g_encountered_party", slot_town_lord),
    (call_script, "script_get_troop_attached_party", ":lord"),
    (neg|eq, "$g_encountered_party", reg0),
    (ge, "$g_encountered_party_relation", 0),
    (call_script, "script_troop_get_player_relation", ":lord"),
    (assign, ":reg0_val", reg0),
    (ge, ":reg0_val", 5),
    (str_store_troop_name, s2, ":lord"),
  ], "My lord {s2} is not in the castle now. But I think he would approve of you taking shelter here. Come on in. I am opening the gates for you.", "close_window", [
    (assign, "$g_permitted_to_center", 1),
  ]],

  # dlga_castle_gate_open:close_window.2
  [anyone, "castle_gate_open", [
    (party_get_slot, ":castle_lord", "$g_encountered_party", slot_town_lord),
    (call_script, "script_troop_get_player_relation", ":castle_lord"),
    (assign, ":castle_lord_relation", reg0),
    (ge, ":castle_lord_relation", -2),
  ], "Come on in. I am opening the gates for you.", "close_window", [
    (assign, "$g_permitted_to_center", 1),
  ]],

  # dlga_castle_gate_open:close_window.3
  [anyone, "castle_gate_open", [
    (party_get_slot, ":castle_lord", "$g_encountered_party", slot_town_lord),
    (call_script, "script_troop_get_player_relation", ":castle_lord"),
    (assign, ":castle_lord_relation", reg0),
    (ge, ":castle_lord_relation", -19),
    (str_store_troop_name, s2, ":castle_lord"),
  ], "Come on in. But make sure your men behave sensibly within the walls. My lord {s2} does not want trouble here.", "close_window", [
    (assign, "$g_permitted_to_center", 1),
  ]],

  # dlga_castle_gate_open:close_window.4
  [anyone, "castle_gate_open", [
    (party_get_slot, ":lord", "$g_encountered_party", slot_town_lord),
    (str_store_troop_name, s2, ":lord"),
  ], "My lord {s2} does not want you here. Begone now.", "close_window", [
  ]],

  # dlga_start:close_window.71
  [anyone, "start", [
    (eq, "$talk_context", tc_join_battle_ally),
  ], "You have come just in time. Let us join our forces now and teach our enemy a lesson.", "close_window", [
  ]],

  # dlga_start:close_window.72
  [anyone, "start", [
    (eq, "$talk_context", tc_join_battle_enemy),
  ], "You are making a big mistake by fighting against us.", "close_window", [
  ]],

  # dlga_start:ally_thanks_meet
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (eq, "$g_talk_troop_met", 0),
    (ge, "$g_talk_troop_relation", 17),
  ], "I don't think we have met properly my friend. You just saved my life out there, and I still don't know your name...", "ally_thanks_meet", [
  ]],

  # dlga_start:ally_thanks_meet.1
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (eq, "$g_talk_troop_met", 0),
    (ge, "$g_talk_troop_relation", 5),
  ], "Your help was most welcome stranger. My name is {s1}. Can I learn yours?", "ally_thanks_meet", [
  ]],

  # dlga_start:ally_thanks_meet.2
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (eq, "$g_talk_troop_met", 0),
    (ge, "$g_talk_troop_relation", 0),
    (str_store_troop_name, s1, "$g_talk_troop"),
  ], "Thanks for your help, stranger. We haven't met properly yet, have we? What is your name?", "ally_thanks_meet", [
  ]],

  # dlga_ally_thanks_meet:ally_thanks_meet_2
  [anyone|plyr, "ally_thanks_meet", [
  ], "My name is {playername}.", "ally_thanks_meet_2", [
  ]],

  # dlga_ally_thanks_meet_2:close_window
  [anyone, "ally_thanks_meet_2", [
    (ge, "$g_talk_troop_relation", 15),
    (str_store_troop_name, s1, "$g_talk_troop"),
  ], "Well met indeed {playername}. My name is {s1} and I am forever in your debt. If there is ever anything I can help you with, just let me know...", "close_window", [
  ]],

  # dlga_ally_thanks_meet_2:close_window.1
  [anyone, "ally_thanks_meet_2", [
    (ge, "$g_talk_troop_relation", 5),
  ], "Well met {playername}. I am in your debt for what you just did. I hope one day I will find a way to repay it.", "close_window", [
  ]],

  # dlga_ally_thanks_meet_2:close_window.2
  [anyone, "ally_thanks_meet_2", [
  ], "Well met {playername}. I am {s1}. Thanks for your help and I hope we meet again.", "close_window", [
  ]],

  # dlga_start:close_window.73
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (ge, "$g_talk_troop_relation", 30),
    (ge, "$g_relation_boost", 10),
  ], "Again you save our necks, {playername}! Truly, you are the best of friends. {s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_default"),
    (try_begin),
      (party_stack_get_troop_id, ":enemy_party_leader", p_encountered_party_backup, 0),
      (is_between, ":enemy_party_leader", trp_kingdom_1_lord, trp_knight_1_1_wife),
      (call_script, "script_add_log_entry", logent_lord_helped_by_player, 0, -1, ":enemy_party_leader", -1),
    (try_end),
  ]],

  # dlga_start:close_window.74
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (ge, "$g_talk_troop_relation", 20),
    (ge, "$g_relation_boost", 5),
  ], "You arrived just in the nick of time! {playername}. You have my deepest thanks! {s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_default"),
    (try_begin),
      (party_stack_get_troop_id, ":enemy_party_leader", p_encountered_party_backup, 0),
      (is_between, ":enemy_party_leader", trp_kingdom_1_lord, trp_knight_1_1_wife),
      (call_script, "script_add_log_entry", logent_lord_helped_by_player, 0, -1, ":enemy_party_leader", -1),
    (try_end),
  ]],

  # dlga_start:close_window.75
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (ge, "$g_talk_troop_relation", 0),
    (ge, "$g_relation_boost", 3),
  ], "You turned up just in time, {playername}. I will not forget your help. {s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_default"),
    (try_begin),
      (party_stack_get_troop_id, ":enemy_party_leader", p_encountered_party_backup, 0),
      (is_between, ":enemy_party_leader", trp_kingdom_1_lord, trp_knight_1_1_wife),
      (call_script, "script_add_log_entry", logent_lord_helped_by_player, 0, -1, ":enemy_party_leader", -1),
    (try_end),
  ]],

  # dlga_start:close_window.76
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (ge, "$g_talk_troop_relation", -5),
  ], "Good to see you here, {playername}. {s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_default"),
  ]],

  # dlga_start:close_window.77
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
    (ge, "$g_relation_boost", 4),
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_grudging_default"),
  ]],

  # dlga_start:close_window.78
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (troop_is_hero, "$g_talk_troop"),
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_battle_won_unfriendly_default"),
  ]],

  # dlga_start:close_window.79
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (ge, "$g_relation_boost", 10),
    (party_get_num_companions, reg1, "$g_encountered_party"),
    (val_sub, reg1, 1),
  ], "Thank you for your help {sir/madam}. You saved {reg1?our lives:my life} out there.", "close_window", [
  ]],

  # dlga_start:close_window.80
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
    (ge, "$g_relation_boost", 5),
  ], "Thank you for your help {sir/madam}. Things didn't look very well for us but then you came up and everything changed.", "close_window", [
  ]],

  # dlga_start:close_window.81
  [anyone, "start", [
    (eq, "$talk_context", tc_ally_thanks),
  ], "Thank you for your help, {sir/madam}. It was fortunate to have you nearby.", "close_window", [
  ]],

  # dlga_start:kidnapped_girl_liberated_battle
  [anyone, "start", [
    (eq, "$talk_context", tc_hero_freed),
    (store_conversation_troop, ":talk_troop"),
    (eq, ":talk_troop", trp_kidnapped_girl),
  ], "Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?", "kidnapped_girl_liberated_battle", [
  ]],

  # dlga_start:freed_hero_answer
  [anyone, "start", [
    (eq, "$talk_context", tc_hero_freed),
  ], "I am in your debt for freeing me friend.", "freed_hero_answer", [
  ]],

  # dlga_freed_hero_answer:freed_hero_answer_1
  [anyone|plyr, "freed_hero_answer", [
  ], "You're not going anywhere. You'll be my prisoner now!", "freed_hero_answer_1", [
    (store_conversation_troop, ":talk_troop"),
    (party_add_prisoners, p_main_party, ":talk_troop", 1),
  ]],

  # dlga_freed_hero_answer_1:close_window
  [anyone, "freed_hero_answer_1", [
  ], "Alas. Will my luck never change?", "close_window", [
  ]],

  # dlga_freed_hero_answer:freed_hero_answer_2
  [anyone|plyr, "freed_hero_answer", [
  ], "You're free to go, {s65}.", "freed_hero_answer_2", [
  ]],

  # dlga_freed_hero_answer_2:close_window
  [anyone, "freed_hero_answer_2", [
  ], "Thank you, good {sire/lady}. I never forget someone who's done me a good turn.", "close_window", [
  ]],

  # dlga_freed_hero_answer:freed_hero_answer_3
  [anyone|plyr, "freed_hero_answer", [
  ], "Would you like to join me?", "freed_hero_answer_3", [
  ]],

  # dlga_freed_hero_answer_3:close_window
  [anyone, "freed_hero_answer_3", [
    (store_random_in_range, ":rand_val", 0, 2),
    (eq, ":rand_val", 0),
  ], "All right I will join you.", "close_window", [
    (store_conversation_troop, ":talk_troop"),
    (party_add_members, "p_main_party", ":talk_troop", 1),
  ]],

  # dlga_freed_hero_answer_3:close_window.1
  [anyone, "freed_hero_answer_3", [
  ], "No, I want to go on my own.", "close_window", [
  ]],

  # dlga_start:defeat_hero_answer
  [anyone, "start", [
    (eq, "$talk_context", tc_hero_defeated),
  ], "You'll not live long to enjoy your victory. My kinsmen will soon wipe out the stain of this defeat.", "defeat_hero_answer", [
  ]],

  # dlga_defeat_hero_answer:defeat_hero_answer_1
  [anyone|plyr, "defeat_hero_answer", [
  ], "You are my prisoner now.", "defeat_hero_answer_1", [
    (party_add_prisoners, p_main_party, "$g_talk_troop", 1),
    (troop_set_slot, "$g_talk_troop", slot_troop_prisoner_of_party, 0),
    (call_script, "script_event_hero_taken_prisoner_by_player", "$g_talk_troop"),
  ]],

  # dlga_defeat_hero_answer_1:close_window
  [anyone, "defeat_hero_answer_1", [
  ], "Damn you. You will regret this.", "close_window", [
  ]],

  # dlga_defeat_hero_answer:defeat_hero_answer_2
  [anyone|plyr, "defeat_hero_answer", [
  ], "You're free to go this time, but don't cross my path again.", "defeat_hero_answer_2", [
  ]],

  # dlga_defeat_hero_answer_2:close_window
  [anyone, "defeat_hero_answer_2", [
  ], "We will meet again.", "close_window", [
  ]],

  # dlga_start:local_merchant_mercy
  [trp_local_merchant, "start", [
  ], "Mercy! Please don't kill me!", "local_merchant_mercy", [
  ]],

  # dlga_local_merchant_mercy:local_merchant_mercy_no
  [anyone|plyr, "local_merchant_mercy", [
    (quest_get_slot, ":giver_troop", qst_kill_local_merchant, slot_quest_giver_troop),
    (str_store_troop_name, s2, ":giver_troop"),
  ], "I have nothing against you man. But {s2} wants you dead. Sorry.", "local_merchant_mercy_no", [
  ]],

  # dlga_local_merchant_mercy_no:close_window
  [anyone, "local_merchant_mercy_no", [
  ], "Damn you! May you burn in Hell!", "close_window", [
  ]],

  # dlga_local_merchant_mercy:local_merchant_mercy_yes
  [anyone|plyr, "local_merchant_mercy", [
  ], "I'll let you live, if you promise me...", "local_merchant_mercy_yes", [
  ]],

  # dlga_local_merchant_mercy_yes:local_merchant_mercy_yes_2
  [anyone, "local_merchant_mercy_yes", [
  ], "Of course, I promise, I'll do anything. Just spare my life... ", "local_merchant_mercy_yes_2", [
  ]],

  # dlga_local_merchant_mercy_yes_2:local_merchant_mercy_yes_3
  [anyone|plyr, "local_merchant_mercy_yes_2", [
  ], "You are going to forget about {s2}'s debt to you. And you will sign a paper stating that he owes you nothing.", "local_merchant_mercy_yes_3", [
  ]],

  # dlga_local_merchant_mercy_yes_3:local_merchant_mercy_yes_4
  [anyone, "local_merchant_mercy_yes_3", [
  ], "Yes, of course. I'll do as you say.", "local_merchant_mercy_yes_4", [
  ]],

  # dlga_local_merchant_mercy_yes_4:local_merchant_mercy_yes_5
  [anyone|plyr, "local_merchant_mercy_yes_4", [
  ], "And if my lord hears so much of a hint of a complaint about this issue, then I'll come back for you, and it won't matter how much you scream for mercy then. Do you understand me?", "local_merchant_mercy_yes_5", [
  ]],

  # dlga_local_merchant_mercy_yes_5:local_merchant_mercy_yes_6
  [anyone, "local_merchant_mercy_yes_5", [
  ], "Yes {sir/madam}. Don't worry. I won't make any complaint.", "local_merchant_mercy_yes_6", [
  ]],

  # dlga_local_merchant_mercy_yes_6:close_window
  [anyone|plyr, "local_merchant_mercy_yes_6", [
  ], "Good. Go now, before I change my mind.", "close_window", [
    (quest_set_slot, qst_kill_local_merchant, slot_quest_current_state, 2),
    (call_script, "script_succeed_quest", qst_kill_local_merchant),
    (finish_mission),
  ]],

  # dlga_start:fugitive_1
  [trp_fugitive, "start", [
  ], "Yes, what do you want?", "fugitive_1", [
  ]],

  # dlga_fugitive_1:fugitive_2
  [trp_fugitive|plyr, "fugitive_1", [
    (quest_get_slot, ":target_dna", qst_hunt_down_fugitive, slot_quest_target_dna),
    (call_script, "script_get_name_from_dna_to_s50", ":target_dna"),
    (str_store_string, s4, s50),
  ], "I am looking for a murderer by the name of {s4}. You fit his description.", "fugitive_2", [
  ]],

  # dlga_fugitive_1:close_window
  [trp_fugitive|plyr, "fugitive_1", [
  ], "Nothing. Sorry to trouble you.", "close_window", [
  ]],

  # dlga_fugitive_2:fugitive_3
  [trp_fugitive, "fugitive_2", [
  ], "I do not know what you are talking about {sir/madam}. I assure you, I am just one of the dwellers here.", "fugitive_3", [
  ]],

  # dlga_fugitive_3:fugitive_4
  [trp_fugitive|plyr, "fugitive_3", [
  ], "Then drop your sword. If you are innocent, you have nothing to fear. We'll go now and talk to your neighbours, and if they verify your story, I'll go my way.", "fugitive_4", [
  ]],

  # dlga_fugitive_4:close_window
  [anyone, "fugitive_4", [
  ], "Damn you! You will not be going anywhere!", "close_window", [
    (set_party_battle_mode),
    (try_for_agents, ":cur_agent"),
      (agent_get_troop_id, ":cur_agent_troop", ":cur_agent"),
      (eq, ":cur_agent_troop", trp_fugitive),
      (agent_set_team, ":cur_agent", 1),
    (try_end),
    (quest_set_slot, qst_hunt_down_fugitive, slot_quest_current_state, 1),
  ]],

  # dlga_member_chat:sacrificed_messenger_1
  [anyone, "member_chat", [
    (check_quest_active, "qst_incriminate_loyal_commander"),
    (quest_slot_eq, qst_incriminate_loyal_commander, slot_quest_current_state, 0),
    (store_conversation_troop, "$g_talk_troop"),
    (eq, "$g_talk_troop", "$incriminate_quest_sacrificed_troop"),
    (quest_get_slot, ":target_center", qst_incriminate_loyal_commander, slot_quest_target_center),
    (store_distance_to_party_from_party, ":distance", p_main_party, ":target_center"),
    (neg|ge, ":distance", 10),
  ], "Yes {sir/madam}?", "sacrificed_messenger_1", [
  ]],

  # dlga_sacrificed_messenger_1:sacrificed_messenger_2
  [anyone|plyr, "sacrificed_messenger_1", [
    (quest_get_slot, ":quest_target_center", qst_incriminate_loyal_commander, slot_quest_target_center),
    (str_store_party_name, s1, ":quest_target_center"),
    (quest_get_slot, ":quest_object_troop", qst_incriminate_loyal_commander, slot_quest_object_troop),
    (str_store_troop_name, s2, ":quest_object_troop"),
  ], "Take this letter to {s1} and give it to {s2}.", "sacrificed_messenger_2", [
  ]],

  # dlga_sacrificed_messenger_1:close_window
  [anyone|plyr, "sacrificed_messenger_1", [
  ], "Nothing. Nothing at all.", "close_window", [
  ]],

  # dlga_sacrificed_messenger_2:sacrificed_messenger_3
  [anyone, "sacrificed_messenger_2", [
  ], "Yes {sir/madam}. You can trust me. I will not fail you.", "sacrificed_messenger_3", [
  ]],

  # dlga_sacrificed_messenger_3:close_window
  [anyone|plyr, "sacrificed_messenger_3", [
  ], "Good. I will not forget your service. You will be rewarded when you return.", "close_window", [
    (party_remove_members, 0, "$g_talk_troop", 1),
    (set_spawn_radius, 0),
    (spawn_around_party, "p_main_party", "pt_sacrificed_messenger"),
    (assign, ":new_party", reg0),
    (party_add_members, ":new_party", "$g_talk_troop", 1),
    (party_set_ai_behavior, ":new_party", ai_bhvr_travel_to_party),
    (quest_get_slot, ":quest_target_center", qst_incriminate_loyal_commander, slot_quest_target_center),
    (party_set_ai_object, ":new_party", ":quest_target_center"),
    (party_set_flags, ":new_party", pf_default_behavior, 0),
    (quest_set_slot, qst_incriminate_loyal_commander, slot_quest_current_state, 2),
    (quest_set_slot, qst_incriminate_loyal_commander, slot_quest_target_party, ":new_party"),
  ]],

  # dlga_sacrificed_messenger_3:sacrificed_messenger_cancel
  [anyone|plyr, "sacrificed_messenger_3", [
  ], "Arggh! I can't do this. I can't send you to your own death!", "sacrificed_messenger_cancel", [
  ]],

  # dlga_sacrificed_messenger_cancel:sacrificed_messenger_cancel_2
  [anyone, "sacrificed_messenger_cancel", [
  ], "What do you mean {sir/madam}", "sacrificed_messenger_cancel_2", [
  ]],

  # dlga_sacrificed_messenger_cancel_2:sacrificed_messenger_cancel_3
  [anyone|plyr, "sacrificed_messenger_cancel_2", [
    (quest_get_slot, ":giver_troop", qst_incriminate_loyal_commander, slot_quest_giver_troop),
    (str_store_troop_name, s3, ":giver_troop"),
  ], "There's a trap set up for you in the town. {s3} ordered me to sacrifice one of my chosen warriors to fool the enemy, but he will just need to find another way.", "sacrificed_messenger_cancel_3", [
    (quest_get_slot, ":quest_giver", qst_incriminate_loyal_commander, slot_quest_giver_troop),
    (quest_set_slot, qst_incriminate_loyal_commander, slot_quest_current_state, 1),
    (call_script, "script_change_player_relation_with_troop", ":quest_giver", -5),
    (call_script, "script_change_player_honor", 3),
    (call_script, "script_fail_quest", qst_incriminate_loyal_commander),
  ]],

  # dlga_sacrificed_messenger_cancel_3:close_window
  [anyone, "sacrificed_messenger_cancel_3", [
  ], "Thank you, {sir/madam}. I will follow you to the gates of hell. But this would not be a good death.", "close_window", [
  ]],

  # dlga_start:close_window.82
  [pt_sacrificed_messenger|party_tpl, "start", [
  ], "Don't worry, {sir/madam}, I'm on my way.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:follow_spy_talk
  [pt_spy|party_tpl, "start", [
  ], "Good day {sir/madam}. Such fine weather don't you think? If you'll excuse me now I must go on my way.", "follow_spy_talk", [
  ]],

  # dlga_follow_spy_talk:follow_spy_talk_2
  [anyone|plyr, "follow_spy_talk", [
    (quest_get_slot, ":giver_troop", qst_follow_spy, slot_quest_giver_troop),
    (str_store_troop_name, s1, ":giver_troop"),
  ], "In the name of {s1}, you are under arrest!", "follow_spy_talk_2", [
  ]],

  # dlga_follow_spy_talk_2:close_window
  [anyone, "follow_spy_talk_2", [
  ], "You won't get me alive!", "close_window", [
  ]],

  # dlga_follow_spy_talk:close_window
  [anyone|plyr, "follow_spy_talk", [
  ], "Never mind me. I was just passing by.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:spy_partners_talk
  [pt_spy_partners|party_tpl, "start", [
  ], "Greetings.", "spy_partners_talk", [
  ]],

  # dlga_spy_partners_talk:spy_partners_talk_2
  [anyone|plyr, "spy_partners_talk", [
    (quest_get_slot, ":giver_troop", qst_follow_spy, slot_quest_giver_troop),
    (str_store_troop_name, s1, ":giver_troop"),
  ], "In the name of {s1} You are under arrest!", "spy_partners_talk_2", [
  ]],

  # dlga_spy_partners_talk_2:close_window
  [anyone, "spy_partners_talk_2", [
  ], "You will have to fight us first!", "close_window", [
  ]],

  # dlga_spy_partners_talk:close_window
  [anyone|plyr, "spy_partners_talk", [
  ], "Never mind me. I was just passing by.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:runaway_serf_intro_1
  [pt_runaway_serfs|party_tpl, "start", [
    (party_slot_eq, "$g_encountered_party", slot_town_center, 0),
  ], "Good day {sir/madam}.", "runaway_serf_intro_1", [
    (party_set_slot, "$g_encountered_party", slot_town_center, scn_conversation_scene),
  ]],

  # dlga_runaway_serf_intro_1:runaway_serf_intro_2
  [anyone|plyr, "runaway_serf_intro_1", [
    (quest_get_slot, ":giver_troop", qst_bring_back_runaway_serfs, slot_quest_giver_troop),
    (str_store_troop_name, s4, ":giver_troop"),
  ], "I have been sent by your {s4} whom you are running from. He will not punish you if you return now.", "runaway_serf_intro_2", [
  ]],

  # dlga_runaway_serf_intro_2:runaway_serf_intro_3
  [anyone, "runaway_serf_intro_2", [
    (quest_get_slot, ":target_center", qst_bring_back_runaway_serfs, slot_quest_target_center),
    (str_store_party_name, s6, ":target_center"),
    (quest_get_slot, ":quest_object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (str_store_party_name, s1, ":quest_object_center"),
  ], "My good {sir/madam}. Our lives at our village {s1} was unbearable. We worked all day long and still went to bed hungry. We are going to {s6} to start a new life, where we will be treated like humans.", "runaway_serf_intro_3", [
  ]],

  # dlga_runaway_serf_intro_3:runaway_serf_go_back
  [anyone|plyr, "runaway_serf_intro_3", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (str_store_party_name, s1, ":object_center"),
  ], "You have gone against our laws by running from your bondage. You will go back to {s1} now!", "runaway_serf_go_back", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (call_script, "script_change_player_relation_with_center", ":object_center", -1),
  ]],

  # dlga_runaway_serf_intro_3:runaway_serf_let_go
  [anyone|plyr, "runaway_serf_intro_3", [
  ], "Well, maybe you are right. All right then. If anyone asks, I haven't seen you.", "runaway_serf_let_go", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (call_script, "script_change_player_relation_with_center", ":object_center", 1),
  ]],

  # dlga_runaway_serf_go_back:close_window
  [pt_runaway_serfs|party_tpl, "runaway_serf_go_back", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (str_store_party_name, s5, ":object_center"),
  ], "All right {sir/madam}. As you wish. We'll head back to {s5} now.", "close_window", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (party_set_ai_object, "$g_encountered_party", ":object_center"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_runaway_serf_let_go:close_window
  [anyone, "runaway_serf_let_go", [
  ], "God bless you, {sir/madam}. We will not forget your help.", "close_window", [
    (party_set_slot, "$g_encountered_party", slot_town_castle, scn_conversation_scene),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:runaway_serf_reconsider
  [pt_runaway_serfs|party_tpl, "start", [
    (party_slot_eq, "$g_encountered_party", slot_town_castle, scn_conversation_scene),
  ], "Good day {sir/madam}. Don't worry. If anyone asks, we haven't seen you.", "runaway_serf_reconsider", [
  ]],

  # dlga_runaway_serf_reconsider:runaway_serf_go_back
  [anyone|plyr, "runaway_serf_reconsider", [
  ], "I have changed my mind. You must back to your village!", "runaway_serf_go_back", [
    (party_set_slot, "$g_encountered_party", slot_town_castle, 0),
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (call_script, "script_change_player_relation_with_center", ":object_center", -2),
  ]],

  # dlga_runaway_serf_reconsider:runaway_serf_let_go
  [anyone|plyr, "runaway_serf_reconsider", [
  ], "Good. Go quickly now before I change my mind.", "runaway_serf_let_go", [
  ]],

  # dlga_start:runaway_serf_talk_caught
  [pt_runaway_serfs|party_tpl, "start", [
    (party_slot_eq, "$g_encountered_party", slot_town_castle, 0),
    (get_party_ai_object, ":dest_val"),
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (neg|eq, ":object_center", ":dest_val"),
  ], "Good day {sir/madam}. We were heading back to {s5}, but I am afraid we lost our way.", "runaway_serf_talk_caught", [
  ]],

  # dlga_runaway_serf_talk_caught:runaway_serf_go_back
  [anyone|plyr, "runaway_serf_talk_caught", [
  ], "Do not test my patience. You are going back now!", "runaway_serf_go_back", [
  ]],

  # dlga_runaway_serf_talk_caught:runaway_serf_let_go
  [anyone|plyr, "runaway_serf_talk_caught", [
  ], "Well, if you are that eager to go, then go.", "runaway_serf_let_go", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (call_script, "script_change_player_relation_with_center", ":object_center", 1),
  ]],

  # dlga_start:runaway_serf_talk_again_return
  [pt_runaway_serfs|party_tpl, "start", [
    (quest_get_slot, ":object_center", qst_bring_back_runaway_serfs, slot_quest_object_center),
    (str_store_party_name, s5, ":object_center"),
  ], "We are on our way back to {s5} {sir/madam}.", "runaway_serf_talk_again_return", [
  ]],

  # dlga_runaway_serf_talk_again_return:runaway_serf_talk_again_return_2
  [anyone|plyr, "runaway_serf_talk_again_return", [
  ], "Make haste now. The sooner you return the better.", "runaway_serf_talk_again_return_2", [
  ]],

  # dlga_runaway_serf_talk_again_return:runaway_serf_talk_again_return_2.1
  [anyone|plyr, "runaway_serf_talk_again_return", [
  ], "Good. Keep going.", "runaway_serf_talk_again_return_2", [
  ]],

  # dlga_runaway_serf_talk_again_return_2:close_window
  [anyone|plyr, "runaway_serf_talk_again_return_2", [
  ], "Yes {sir/madam}. As you wish.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:deserter_paid_talk
  [pt_deserters|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (party_get_slot, ":protected_until_hours", "$g_encountered_party", slot_party_ignore_player_until),
    (store_current_hours, ":cur_hours"),
    (store_sub, ":protection_remaining", ":protected_until_hours", ":cur_hours"),
    (gt, ":protection_remaining", 0),
  ], "What do you want? You want to pay us some more money?", "deserter_paid_talk", [
  ]],

  # dlga_deserter_paid_talk:deserter_paid_talk_2a
  [anyone|plyr, "deserter_paid_talk", [
  ], "Sorry to trouble you. I'll be on my way now.", "deserter_paid_talk_2a", [
  ]],

  # dlga_deserter_paid_talk_2a:close_window
  [anyone, "deserter_paid_talk_2a", [
  ], "Yeah. Stop fooling around and go make some money. I want to see that purse full next time I see you.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_deserter_paid_talk:deserter_paid_talk_2b
  [anyone|plyr, "deserter_paid_talk", [
  ], "No. It's your turn to pay me this time.", "deserter_paid_talk_2b", [
  ]],

  # dlga_deserter_paid_talk_2b:close_window
  [anyone, "deserter_paid_talk_2b", [
  ], "What nonsense are you talking about? You want trouble? You got it.", "close_window", [
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, 0),
    (party_ignore_player, "$g_encountered_party", 0),
  ]],

  # dlga_start:deserter_talk
  [pt_deserters|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
  ], "We are the free brothers. We will fight only for ourselves from now on. Now give us your gold or taste our steel.", "deserter_talk", [
  ]],

  # dlga_deserter_talk:close_window
  [anyone|plyr, "deserter_talk", [
  ], "When I'm done with you, you'll regret ever leaving your army.", "close_window", [
  ]],

  # dlga_deserter_talk:deserter_barter
  [anyone|plyr, "deserter_talk", [
  ], "There's no need to fight. I am ready to pay for free passage.", "deserter_barter", [
  ]],

  # dlga_deserter_barter:deserter_barter_2
  [anyone, "deserter_barter", [
  ], "Good. You are clever. You pay us {reg5} denars. Then you can go.", "deserter_barter_2", [
    (assign, "$deserter_tribute", 150),
    (assign, reg5, "$deserter_tribute"),
  ]],

  # dlga_deserter_barter_2:deserter_barter_3a
  [anyone|plyr, "deserter_barter_2", [
    (store_troop_gold, reg2),
    (ge, reg2, "$deserter_tribute"),
    (assign, reg5, "$deserter_tribute"),
  ], "All right here's your {reg5} denars.", "deserter_barter_3a", [
    (troop_remove_gold, trp_player, "$deserter_tribute"),
  ]],

  # dlga_deserter_barter_2:deserter_barter_3b
  [anyone|plyr, "deserter_barter_2", [
  ], "I don't have that much money with me", "deserter_barter_3b", [
  ]],

  # dlga_deserter_barter_3b:close_window
  [anyone, "deserter_barter_3b", [
  ], "Too bad. Then we'll have to sell you to the slavers.", "close_window", [
  ]],

  # dlga_deserter_barter_3a:close_window
  [anyone, "deserter_barter_3a", [
  ], "Heh. That wasn't difficult now was it? All right. Go now.", "close_window", [
    (store_current_hours, ":protected_until"),
    (val_add, ":protected_until", 72),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, ":protected_until"),
    (party_ignore_player, "$g_encountered_party", 72),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:tavernkeeper_talk
  [anyone, "start", [
    (store_conversation_troop, reg1),
    (ge, reg1, 629),
    (neg|ge, reg1, 648),
  ], "Good day dear {sir/madam}. How can I help you?", "tavernkeeper_talk", [
  ]],

  # dlga_tavernkeeper_pretalk:tavernkeeper_talk
  [anyone, "tavernkeeper_pretalk", [
  ], "Anything else?", "tavernkeeper_talk", [
  ]],

  # dlga_tavernkeeper_talk:tavernkeeper_deliver_wine
  [anyone|plyr, "tavernkeeper_talk", [
    (check_quest_active, "qst_deliver_wine"),
    (quest_slot_eq, qst_deliver_wine, slot_quest_target_center, "$g_encountered_party"),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_target_amount", qst_deliver_wine, slot_quest_target_amount),
    (store_item_kind_count, ":item_count", ":quest_target_item"),
    (ge, ":item_count", ":quest_target_amount"),
    (assign, reg9, ":quest_target_amount"),
    (str_store_item_name, s4, ":quest_target_item"),
  ], "I was told to deliver you {reg9} units of {s4}.", "tavernkeeper_deliver_wine", [
  ]],

  # dlga_tavernkeeper_deliver_wine:tavernkeeper_pretalk
  [anyone, "tavernkeeper_deliver_wine", [
  ], "At last! My stock was almost depleted. I had paid the cost of the {s4} in advance. Here, take these {reg5} denars. That should cover your pay. And give {s9} my regards. I'll put in a good word for you next time I deal with him.", "tavernkeeper_pretalk", [
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_target_amount", qst_deliver_wine, slot_quest_target_amount),
    (quest_get_slot, ":quest_gold_reward", qst_deliver_wine, slot_quest_gold_reward),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_wine, slot_quest_giver_troop),
    (troop_remove_items, 0, ":quest_target_item", ":quest_target_amount"),
    (call_script, "script_troop_add_gold", 0, ":quest_gold_reward"),
    (assign, ":xp_reward", ":quest_gold_reward"),
    (val_mul, ":xp_reward", 4),
    (add_xp_as_reward, ":xp_reward"),
    (assign, reg5, ":quest_gold_reward"),
    (str_store_item_name, s4, ":quest_target_item"),
    (str_store_troop_name, s9, ":quest_giver_troop"),
    (quest_get_slot, ":giver_town", qst_deliver_wine, slot_quest_giver_center),
    (call_script, "script_change_player_relation_with_center", ":giver_town", 2),
    (call_script, "script_change_player_relation_with_center", "$current_town", 1),
    (call_script, "script_end_quest", qst_deliver_wine),
  ]],

  # dlga_tavernkeeper_talk:tavernkeeper_deliver_wine_incomplete
  [anyone|plyr, "tavernkeeper_talk", [
    (check_quest_active, "qst_deliver_wine"),
    (quest_slot_eq, qst_deliver_wine, slot_quest_target_center, "$g_encountered_party"),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_target_amount", qst_deliver_wine, slot_quest_target_amount),
    (store_item_kind_count, ":item_count", ":quest_target_item"),
    (neg|ge, ":item_count", ":quest_target_amount"),
    (gt, ":item_count", 0),
    (assign, reg9, ":quest_target_amount"),
    (str_store_item_name, s4, ":quest_target_item"),
  ], "I was told to deliver you {reg9} units of {s4}, but I lost some of the cargo on the way.", "tavernkeeper_deliver_wine_incomplete", [
  ]],

  # dlga_tavernkeeper_deliver_wine_incomplete:tavernkeeper_pretalk
  [anyone, "tavernkeeper_deliver_wine_incomplete", [
  ], "Attacked by bandits eh? You are lucky they left you alive. Anyway, I can pay you no more than {reg5} denars for this. And I will let {s1} know that my order was delivered less than completely, so you will probably be charged for this loss.", "tavernkeeper_pretalk", [
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_target_amount", qst_deliver_wine, slot_quest_target_amount),
    (quest_get_slot, ":quest_gold_reward", qst_deliver_wine, slot_quest_gold_reward),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_wine, slot_quest_giver_troop),
    (store_item_kind_count, ":item_count", ":quest_target_item"),
    (troop_remove_items, 0, ":quest_target_item", ":item_count"),
    (val_mul, ":quest_gold_reward", ":item_count"),
    (val_div, ":quest_gold_reward", ":quest_target_amount"),
    (call_script, "script_troop_add_gold", 0, ":quest_gold_reward"),
    (assign, reg5, ":quest_gold_reward"),
    (assign, ":xp_reward", ":quest_gold_reward"),
    (val_mul, ":xp_reward", 4),
    (add_xp_as_reward, ":xp_reward"),
    (str_store_troop_name, s1, ":quest_giver_troop"),
    (assign, ":debt", "$qst_deliver_wine_debt"),
    (store_sub, ":item_left", ":quest_target_amount", ":item_count"),
    (val_mul, ":debt", ":item_left"),
    (val_div, ":debt", ":quest_target_amount"),
    (val_add, "$debt_to_merchants_guild", ":debt"),
    (quest_get_slot, ":giver_town", qst_deliver_wine, slot_quest_giver_center),
    (call_script, "script_change_player_relation_with_center", ":giver_town", 1),
    (call_script, "script_end_quest", qst_deliver_wine),
  ]],

  # dlga_tavernkeeper_talk:tavernkeeper_deliver_wine_lost
  [anyone|plyr, "tavernkeeper_talk", [
    (check_quest_active, "qst_deliver_wine"),
    (quest_slot_eq, qst_deliver_wine, slot_quest_target_center, "$g_encountered_party"),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (store_item_kind_count, ":item_count", ":quest_target_item"),
    (eq, ":item_count", 0),
    (quest_get_slot, reg9, qst_deliver_wine, slot_quest_target_amount),
    (str_store_item_name, s4, ":quest_target_item"),
  ], "I was told to deliver you {reg9} units of {s4}, but I lost the cargo on the way.", "tavernkeeper_deliver_wine_lost", [
  ]],

  # dlga_tavernkeeper_deliver_wine_lost:tavernkeeper_pretalk
  [anyone, "tavernkeeper_deliver_wine_lost", [
  ], "What? I was waiting for that {s4} for weeks! And now you are telling me that you lost it? You may rest assured that I will let {s1} know about this.", "tavernkeeper_pretalk", [
    (add_xp_as_reward, 40),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_giver_troop", qst_deliver_wine, slot_quest_giver_troop),
    (str_store_item_name, s4, ":quest_target_item"),
    (str_store_troop_name, s1, ":quest_giver_troop"),
    (val_add, "$debt_to_merchants_guild", "$qst_deliver_wine_debt"),
    (call_script, "script_end_quest", qst_deliver_wine),
  ]],

  # dlga_tavernkeeper_talk:tavernkeeper_buy_drinks
  [anyone|plyr, "tavernkeeper_talk", [
    (store_current_hours, ":cur_hours"),
    (val_sub, ":cur_hours", 24),
    (gt, ":cur_hours", "$buy_drinks_last_time"),
  ], "I'd like to buy every man who comes in here tonight a jar of your best wine.", "tavernkeeper_buy_drinks", [
  ]],

  # dlga_tavernkeeper_buy_drinks:tavernkeeper_buy_drinks_2
  [anyone, "tavernkeeper_buy_drinks", [
  ], "Of course, {my lord/my lady}. I reckon {reg5} denars should be enough for that. What should I tell the lads?", "tavernkeeper_buy_drinks_2", [
    (assign, "$temp", 1000),
    (assign, reg5, "$temp"),
  ]],

  # dlga_tavernkeeper_buy_drinks_2:tavernkeeper_buy_drinks_end
  [anyone|plyr, "tavernkeeper_buy_drinks_2", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$temp"),
    (str_store_party_name, s10, "$current_town"),
  ], "Let everyone know of the generosity of {playername} to the people of {s10}.", "tavernkeeper_buy_drinks_end", [
  ]],

  # dlga_tavernkeeper_buy_drinks_end:tavernkeeper_pretalk
  [anyone, "tavernkeeper_buy_drinks_end", [
  ], "Don't worry {sir/madam}. Your name will be cheered and toasted here all night.", "tavernkeeper_pretalk", [
    (troop_remove_gold, trp_player, "$temp"),
    (call_script, "script_change_player_relation_with_center", "$current_town", 1),
    (store_current_hours, ":cur_hours"),
    (assign, "$buy_drinks_last_time", ":cur_hours"),
  ]],

  # dlga_tavernkeeper_buy_drinks_2:tavernkeeper_pretalk
  [anyone|plyr, "tavernkeeper_buy_drinks_2", [
  ], "Actually, cancel that order.", "tavernkeeper_pretalk", [
  ]],

  # dlga_tavernkeeper_talk:dicegame2
  [anyone|plyr, "tavernkeeper_talk", [
    (store_troop_gold, "$enoughgold", trp_player),
    (ge, "$enoughgold", 10),
  ], "Fancy a wager?", "dicegame2", [
  ]],

  # dlga_dicegame2:dicegame3
  [anyone, "dicegame2", [
  ], "The game is Thirteen. You may wager 13 or 130 denars. You bet on a number between 14 and 18. You roll one die over and over, adding up each roll until the total is 13 or greater. If you roll 13 you lose. If you roll your number, you win the same amount as your bet. If any other number is rolled you get your bet back. Simple right? Place your bet!", "dicegame3", [
  ]],

  # dlga_dicegame3:dicegame4
  [anyone|plyr, "dicegame3", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 13),
  ], "Yes! 13 denars...", "dicegame4", [
    (assign, "$betamount", 13),
  ]],

  # dlga_dicegame3:dicegame4.1
  [anyone|plyr, "dicegame3", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 130),
  ], "Yes! 130 denars...", "dicegame4", [
    (assign, "$betamount", 130),
  ]],

  # dlga_dicegame3:close_window
  [anyone|plyr, "dicegame3", [
  ], "No, not right now", "close_window", [
  ]],

  # dlga_dicegame4:dicegame5
  [anyone, "dicegame4", [
  ], "And which number will you place your bet on?", "dicegame5", [
  ]],

  # dlga_dicegame5:dicegame6
  [anyone|plyr, "dicegame5", [
  ], "14.", "dicegame6", [
    (assign, "$betnumber", 14),
  ]],

  # dlga_dicegame5:dicegame6.1
  [anyone|plyr, "dicegame5", [
  ], "15.", "dicegame6", [
    (assign, "$betnumber", 15),
  ]],

  # dlga_dicegame5:dicegame6.2
  [anyone|plyr, "dicegame5", [
  ], "16.", "dicegame6", [
    (assign, "$betnumber", 16),
  ]],

  # dlga_dicegame5:dicegame6.3
  [anyone|plyr, "dicegame5", [
  ], "17.", "dicegame6", [
    (assign, "$betnumber", 17),
  ]],

  # dlga_dicegame5:dicegame6.4
  [anyone|plyr, "dicegame5", [
  ], "18.", "dicegame6", [
    (assign, "$betnumber", 18),
  ]],

  # dlga_dicegame5:dicegame2
  [anyone|plyr, "dicegame5", [
  ], "Let me rethink...", "dicegame2", [
  ]],

  # dlga_dicegame6:close_window
  [anyone, "dicegame6", [
  ], "Alright, here is the die, now roll it!", "close_window", [
    (assign, "$rolltotal", 0),
    (jump_to_menu, "mnu_thirteen_start"),
    (finish_mission),
  ]],

  # dlga_start:cardgame3
  [trp_mephistopheles, "start", [
  ], "Fancy a wager? The game is Muckraker. It is a standard deck, with two jokers, and the Eight through King of Spades have been removed. You will be dealt one card at a time. The White Joker costs 10 Denars. The Black Joker costs 5 Denars. All other cards except Spades cost 1 Denar. The Two of Clubs will also Double current Joker card totals. The Twos of Hearts and Diamonds will also Double current Suit card totals. A Spade ends the game, and Joker and Suit card totals are collected by the house, as losses. The Two of Spades Doubles losses. The Seven of Spades Triples losses. The Ace of Spades Quadruples losses! At any point before being dealt a Spade you may end the game yourself, and Joker and Suit card totals are paid by the house, as gains. Simple right? Place your bet! Ante starts at 13 denars!", "cardgame3", [
    (assign, "$ratmanrm", 1),
  ]],

  # dlga_cardgame3:cardgame4
  [anyone|plyr, "cardgame3", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 13),
  ], "Deal! I feel lucky! (13 Denars; x1 gains/losses)", "cardgame4", [
    (assign, "$betmultiple", 1),
    (troop_remove_gold, trp_player, 13),
  ]],

  # dlga_cardgame3:cardgame4.1
  [anyone|plyr, "cardgame3", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 130),
  ], "Deal! Up the ante a bit! (130 Denars; x10 gains/losses)", "cardgame4", [
    (assign, "$betmultiple", 10),
    (troop_remove_gold, trp_player, 130),
  ]],

  # dlga_cardgame3:cardgamesoul1
  [anyone|plyr, "cardgame3", [
    (eq, "$background_answer_3", cb3_troubadour),
    (eq, "$soulcontest", 0),
    (eq, "$fiddletold", 1),
  ], "Deal! My soul against your instruments of torture!", "cardgamesoul1", [
    (assign, "$betmultiple", 1),
  ]],

  # dlga_cardgame3:cardgamestone1
  [anyone|plyr, "cardgame3", [
    (eq, "$background_answer_4", cb4_futurist),
    (eq, "$stonecontest", 0),
    (eq, "$tesla", 5),
  ], "Deal! My soul against The Infinity Stone!", "cardgamestone1", [
    (assign, "$betmultiple", 1),
  ]],

  # dlga_cardgame3:close_window
  [anyone|plyr, "cardgame3", [
  ], "No, not right now", "close_window", [
  ]],

  # dlga_cardgamesoul1:cardgamesoul2
  [anyone, "cardgamesoul1", [
  ], "Such flattery! And did you think I'd give up my little dungeon here too? Hmm? Do you want everything I own too? Well I had everything once, before I became... this. Therefore, I will make you a unique offer. I was previously a man of numbers, you see, and I am yet a philosopher. The one who lost everything to make these instruments was either sacrificed by the gods, or by her own ill fortune. So consider this a contest of the favor of the gods, or a lesson in the disfavor of numbers - take your pick! But I don't want your soul... assuming you even have one...", "cardgamesoul2", [
  ]],

  # dlga_cardgamesoul2:cardgamesoul3
  [anyone|plyr, "cardgamesoul2", [
  ], "Spit it out...", "cardgamesoul3", [
  ]],

  # dlga_cardgamesoul3:cardgamesoul4
  [anyone, "cardgamesoul3", [
  ], "Fine! If you can turn over six cards before finding a Spade, I will give you not only my fiddle and bow, but my mask as well. And then you really will have everything, just like you want, right? That's only a 63.3591361846853 percent chance you'll lose! I am really being generous here... and if you do lose, I'll never speak of it again, and you can wonder exactly why for the rest of your existence. I might just have to write a song about it, though! Haha! You in?", "cardgamesoul4", [
  ]],

  # dlga_cardgamesoul4:cardgame4
  [anyone|plyr, "cardgamesoul4", [
  ], "Agreed.", "cardgame4", [
    (assign, "$soulcontest", 1),
  ]],

  # dlga_cardgamesoul4:close_window
  [anyone|plyr, "cardgamesoul4", [
  ], "Not yet...", "close_window", [
  ]],

  # dlga_cardgamestone1:cardgamestone2
  [anyone, "cardgamestone1", [
  ], "Jakfraust squealed? That little... but not as loud as he will when I get a hold of him! But maybe he will be luckier than you - lets get down to business - aren't you sick of cards? Sick of dice? Maybe just a little bit sick of it all? How about we play with marbles then - roulette? I like those odds! Haha! But lets make it interesting - I have a new kind of firearm here, called a Revolver... and two bullets. I consider myself a lucky person. Luckier than you, considering. But am I? Let's let fate decide...", "cardgamestone2", [
  ]],

  # dlga_cardgamestone2:cardgamestone3
  [anyone|plyr, "cardgamestone2", [
  ], "Get on with it...", "cardgamestone3", [
  ]],

  # dlga_cardgamestone3:cardgamestone4
  [anyone, "cardgamestone3", [
  ], "Listen! I load one bullet into the six-round cylinder - I give it a spin, and snap it closed - then I put the gun to my head, and I pull the trigger! If I live, then you do the same... one bullet, one spin, and one trigger pull, each. Don't look so glum - we both have roughly an 83.333333333% chance of living - those are the best odds in the house! Haha! And if we do both live, you'll find out where that precious Infinity Stone got off to. Otherwise, you'll either have to guess... or none of this will matter anyway. For you. Maybe for me too. Game on?", "cardgamestone4", [
  ]],

  # dlga_cardgamestone4:cardgamestone5
  [anyone|plyr, "cardgamestone4", [
  ], "Agreed.", "cardgamestone5", [
    (assign, "$stonecontest", 1),
  ]],

  # dlga_cardgamestone4:close_window
  [anyone|plyr, "cardgamestone4", [
  ], "Not yet...", "close_window", [
  ]],

  # dlga_cardgamestone5:close_window
  [anyone, "cardgamestone5", [
  ], "Alright, here we go!", "close_window", [
    (jump_to_menu, "mnu_bulletchooser"),
    (finish_mission),
  ]],

  # dlga_cardgame4:close_window
  [anyone, "cardgame4", [
  ], "Alright, here we go!", "close_window", [
    (assign, "$AceOfClubs", 0),
    (assign, "$TwoOfClubs", 0),
    (assign, "$ThreeOfClubs", 0),
    (assign, "$FourOfClubs", 0),
    (assign, "$FiveOfClubs", 0),
    (assign, "$SixOfClubs", 0),
    (assign, "$SevenOfClubs", 0),
    (assign, "$EightOfClubs", 0),
    (assign, "$NineOfClubs", 0),
    (assign, "$TenOfClubs", 0),
    (assign, "$JackOfClubs", 0),
    (assign, "$QueenOfClubs", 0),
    (assign, "$KingOfClubs", 0),
    (assign, "$AceOfHearts", 0),
    (assign, "$TwoOfHearts", 0),
    (assign, "$ThreeOfHearts", 0),
    (assign, "$FourOfHearts", 0),
    (assign, "$FiveOfHearts", 0),
    (assign, "$SixOfHearts", 0),
    (assign, "$SevenOfHearts", 0),
    (assign, "$EightOfHearts", 0),
    (assign, "$NineOfHearts", 0),
    (assign, "$TenOfHearts", 0),
    (assign, "$JackOfHearts", 0),
    (assign, "$QueenOfHearts", 0),
    (assign, "$KingOfHearts", 0),
    (assign, "$AceOfDiamonds", 0),
    (assign, "$TwoOfDiamonds", 0),
    (assign, "$ThreeOfDiamonds", 0),
    (assign, "$FourOfDiamonds", 0),
    (assign, "$FiveOfDiamonds", 0),
    (assign, "$SixOfDiamonds", 0),
    (assign, "$SevenOfDiamonds", 0),
    (assign, "$EightOfDiamonds", 0),
    (assign, "$NineOfDiamonds", 0),
    (assign, "$TenOfDiamonds", 0),
    (assign, "$JackOfDiamonds", 0),
    (assign, "$QueenOfDiamonds", 0),
    (assign, "$KingOfDiamonds", 0),
    (assign, "$AceOfSpades", 0),
    (assign, "$TwoOfSpades", 0),
    (assign, "$ThreeOfSpades", 0),
    (assign, "$FourOfSpades", 0),
    (assign, "$FiveOfSpades", 0),
    (assign, "$SixOfSpades", 0),
    (assign, "$SevenOfSpades", 0),
    (assign, "$WhiteJoker", 0),
    (assign, "$BlackJoker", 0),
    (assign, "$cardtotal", 0),
    (assign, "$jokertotal", 0),
    (jump_to_menu, "mnu_cardchooser"),
    (finish_mission),
  ]],

  # dlga_tavernkeeper_talk:close_window
  [anyone|plyr, "tavernkeeper_talk", [
  ], "I guess I should leave now.", "close_window", [
  ]],

  # dlga_start:ransom_broker_intro
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_ransom_broker_1, trp_tavern_traveler_1),
    (eq, "$g_talk_troop_met", 0),
  ], "Greetings to you, {sir/madam}. You look like someone who should get to know me.", "ransom_broker_intro", [
  ]],

  # dlga_ransom_broker_intro:ransom_broker_intro_2
  [anyone|plyr, "ransom_broker_intro", [
  ], "Why is that?", "ransom_broker_intro_2", [
  ]],

  # dlga_ransom_broker_intro_2:ransom_broker_info_talk
  [anyone, "ransom_broker_intro_2", [
  ], "I broker ransoms for the poor wretches who are captured in these endless wars. Normally I travel between the salt mines and the slave markets on the coast, on commission from those whose relatives have gone missing. But if I'm out on my errands of mercy, and I come across a fellow dragging around a captive or two, well, there's no harm in a little speculative investment, is there? And you look like the type who might have a prisoner to sell.", "ransom_broker_info_talk", [
    (assign, "$ransom_broker_families_told", 0),
    (assign, "$ransom_broker_prices_told", 0),
    (assign, "$ransom_broker_ransom_me_told", 0),
  ]],

  # dlga_ransom_broker_info_talk:ransom_broker_families
  [anyone|plyr, "ransom_broker_info_talk", [
    (eq, "$ransom_broker_families_told", 0),
  ], "What if their families can't pay?", "ransom_broker_families", [
  ]],

  # dlga_ransom_broker_families:ransom_broker_info_talk
  [anyone, "ransom_broker_families", [
  ], "Oh, then I spin them a few heartwarming tales of life on the galleys. You'd be surprised what sorts of treasures a peasant can dig out of his cowshed or wheedle out of his cousins, assuming he's got the proper motivation! And if in the end they cannot come up with the silver, then there are always slave merchants who are looking for galley slaves. One cannot do Heaven's work with an empty purse, you see.", "ransom_broker_info_talk", [
    (assign, "$ransom_broker_families_told", 1),
  ]],

  # dlga_ransom_broker_info_talk:ransom_broker_prices
  [anyone|plyr, "ransom_broker_info_talk", [
    (eq, "$ransom_broker_prices_told", 0),
  ], "What can I get for a prisoner?", "ransom_broker_prices", [
  ]],

  # dlga_ransom_broker_prices:ransom_broker_info_talk
  [anyone, "ransom_broker_prices", [
  ], "It varies. I fancy that I have a fine eye for assessing a ransom. There are a dozen little things about a man that will tell you whether he goes to bed hungry, or dines each night on soft dumplings and goose. The real money of course is in the gentry, and if you ever want to do my job you'll want to learn about every landowning family in Calradia, their estates, their heraldry, their offspring both lawful and bastard, and, of course, their credit with the merchants.", "ransom_broker_info_talk", [
    (assign, "$ransom_broker_prices_told", 1),
  ]],

  # dlga_ransom_broker_info_talk:ransom_broker_ransom_me
  [anyone|plyr, "ransom_broker_info_talk", [
    (eq, "$ransom_broker_ransom_me_told", 0),
  ], "Would you be able to ransom me if I were taken?", "ransom_broker_ransom_me", [
  ]],

  # dlga_ransom_broker_ransom_me:ransom_broker_info_talk
  [anyone, "ransom_broker_ransom_me", [
  ], "Of course. I'm welcome in every court in Calradia. There's not many who can say that! So always be sure to keep a pot of denars buried somewhere, and a loyal servant who can find it in a hurry.", "ransom_broker_info_talk", [
    (assign, "$ransom_broker_ransom_me_told", 1),
  ]],

  # dlga_ransom_broker_info_talk:ransom_broker_pretalk
  [anyone|plyr, "ransom_broker_info_talk", [
  ], "That's all I need to know. Thanks.", "ransom_broker_pretalk", [
  ]],

  # dlga_start:ransom_broker_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_ransom_broker_1, trp_tavern_traveler_1),
  ], "Greetings. If you have any prisoners, I will be happy to buy them from you.", "ransom_broker_talk", [
  ]],

  # dlga_ransom_broker_pretalk:ransom_broker_talk
  [anyone, "ransom_broker_pretalk", [
  ], "Anyway, if you have any prisoners, I will be happy to buy them from you.", "ransom_broker_talk", [
  ]],

  # dlga_ransom_broker_talk:ransom_broker_sell_prisoners
  [anyone|plyr, "ransom_broker_talk", [
    (store_num_regular_prisoners, reg0),
    (ge, reg0, 1),
  ], "Then you'd better bring your purse. I have got prisoners to sell.", "ransom_broker_sell_prisoners", [
  ]],

  # dlga_ransom_broker_talk:ransom_broker_intro_2
  [anyone|plyr, "ransom_broker_talk", [
  ], "Tell me about what you do again.", "ransom_broker_intro_2", [
  ]],

  # dlga_ransom_broker_talk:close_window
  [anyone|plyr, "ransom_broker_talk", [
  ], "Not this time. Good-bye.", "close_window", [
  ]],

  # dlga_ransom_broker_sell_prisoners:ransom_broker_sell_prisoners_2
  [anyone, "ransom_broker_sell_prisoners", [
  ], "Let me see what you have...", "ransom_broker_sell_prisoners_2", [
    (change_screen_trade_prisoners),
  ]],

  # dlga_ransom_broker_sell_prisoners_2:close_window
  [anyone, "ransom_broker_sell_prisoners_2", [
  ], "I will be staying here for a few days. Let me know if you need my services.", "close_window", [
  ]],

  # dlga_start:tavern_traveler_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_traveler_1, trp_tavern_bookseller_1),
    (str_store_troop_name, s10, "$g_talk_troop"),
    (eq, "$g_talk_troop_met", 0),
  ], "Greetings, friend. You look like the kind of {man/person} who'd do well to know me. I travel a lot all across Calradia and keep an open ear. I can provide you information that you might find useful. For a meager price of course.", "tavern_traveler_talk", [
    (assign, "$traveler_land_asked", 0),
  ]],

  # dlga_start:tavern_traveler_lost_companion_thanks
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_traveler_1, trp_tavern_bookseller_1),
    (gt, "$last_lost_companion", 0),
    (assign, ":companion_found_town", -1),
    (troop_get_slot, ":companion_found_town", "$last_lost_companion", slot_troop_cur_center),
    (is_between, ":companion_found_town", p_town_1, p_castle_1),
    (str_store_troop_name, s10, "$last_lost_companion"),
    (str_store_party_name, s11, ":companion_found_town"),
  ], "Greetings, {playername}. I saw your companion {s10} at a tavern in {s11} some days ago. I thought you might like to know.", "tavern_traveler_lost_companion_thanks", [
    (assign, "$last_lost_companion", 0),
  ]],

  # dlga_tavern_traveler_lost_companion_thanks:tavern_traveler_pretalk
  [anyone|plyr, "tavern_traveler_lost_companion_thanks", [
    (troop_get_type, reg3, "$last_lost_companion"),
    (val_mod, reg3, 2),
  ], "Thanks. I'll go and find {reg3?her:him} there.", "tavern_traveler_pretalk", [
  ]],

  # dlga_tavern_traveler_lost_companion_thanks:tavern_traveler_pretalk.1
  [anyone|plyr, "tavern_traveler_lost_companion_thanks", [
  ], "Thanks, but I don't really care.", "tavern_traveler_pretalk", [
  ]],

  # dlga_start:tavern_traveler_talk.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_traveler_1, trp_tavern_bookseller_1),
  ], "Greetings, {playername}.", "tavern_traveler_talk", [
    (assign, "$traveler_land_asked", 0),
  ]],

  # dlga_tavern_traveler_pretalk:tavern_traveler_talk
  [anyone, "tavern_traveler_pretalk", [
  ], "Yes?", "tavern_traveler_talk", [
  ]],

  # dlga_tavern_traveler_talk:tavern_traveler_tell_kingdoms_0000
  [anyone|plyr, "tavern_traveler_talk", [
    (eq, "$changelingtold", 1),
  ], "What can you tell me about the fair folk?", "tavern_traveler_tell_kingdoms_0000", [
    (str_store_party_name, s33, "$changelingvillage"),
  ]],

  # dlga_tavern_traveler_talk:tavern_traveler_tell_kingdoms_000
  [anyone|plyr, "tavern_traveler_talk", [
    (eq, "$traveler_land_asked", 0),
  ], "What can you tell me about this land?", "tavern_traveler_tell_kingdoms_000", [
    (assign, "$traveler_land_asked", 1),
  ]],

  # dlga_tavern_traveler_tell_kingdoms_0000:tavern_traveler_tell_kingdoms_changeling
  [anyone, "tavern_traveler_tell_kingdoms_0000", [
  ], "Shhh. 'Tis taboo to speak of such a thing! But I tell you, there is one town where you might find your answers... {s33}.", "tavern_traveler_tell_kingdoms_changeling", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_changeling:close_window
  [anyone|plyr, "tavern_traveler_tell_kingdoms_changeling", [
  ], "Thank you...", "close_window", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_000:tavern_traveler_tell_kingdoms_00
  [anyone, "tavern_traveler_tell_kingdoms_000", [
  ], "Once, long ago, there was a town that claimed no allegience to any of the warring factions, and sustained itself with salt; the only salt mine in Calradia. Life was good for the people of Zendar. Yet, all good things must come to an end. The salt began to dwindle. What once seemed like a neverending vein became, at long last, a small pocket. And then it was gone. Desperate, watching the town's books and his own purse slip into the red, Constable Hareck instructed Ramun, the town's slaver and an unscrupulous man, to push the slaves harder to delve deeper and find more salt at any cost. Many of the slaves died, and Hareck - ever more desperate - forced even the townspeople and their families into the tunnels below. But there was no salt to find.", "tavern_traveler_tell_kingdoms_00", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_00:tavern_traveler_tell_kingdoms0
  [anyone|plyr, "tavern_traveler_tell_kingdoms_00", [
  ], "Interesting. What happened next?", "tavern_traveler_tell_kingdoms0", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_00:close_window
  [anyone|plyr, "tavern_traveler_tell_kingdoms_00", [
  ], "I hate to interrupt, but I have to go...", "close_window", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms0:tavern_traveler_tell_kingdoms_1
  [anyone, "tavern_traveler_tell_kingdoms0", [
  ], "The tunnels grew deeper, and the food ran out, and the slaves kept digging. It is said they found something... evil, down there. The slaves were already dead. Their corpses were being compelled to unearth whatever it was, and when they did, all hell broke loose. Ramun alone is said to have escaped with his life - he knows the true location of Old Zendar, though I doubt he will speak of it. Nobody else will. You can find him in the tavern at Tihr, however I can't imagine why someone would seek such a dreadful place. Just the thought of it makes me shiver...", "tavern_traveler_tell_kingdoms_1", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_1:tavern_traveler_tell_kingdoms
  [anyone|plyr, "tavern_traveler_tell_kingdoms_1", [
  ], "Indeed. What else do you know about Calradia?", "tavern_traveler_tell_kingdoms", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_1:close_window
  [anyone|plyr, "tavern_traveler_tell_kingdoms_1", [
  ], "A thrilling tale well told. Thank you.", "close_window", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms:tavern_traveler_tell_kingdoms_2
  [anyone, "tavern_traveler_tell_kingdoms", [
  ], "Calradia is divided between rival kingdoms, which can neither manage to live in peace with their neighbours, nor completely eliminate them. As a result, there's seldom a break to the bitter wars which plague this land and drain its life blood. Well, at least this must be a good place to be for an adventurer such as yourself. With some luck and skill, you can make a name for yourself here, amass a fortune perhaps, or gain great power. Opportunities are endless and so are the rewards, if you are willing to risk your life for them.", "tavern_traveler_tell_kingdoms_2", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_2:tavern_traveler_tell_kingdoms_3
  [anyone|plyr, "tavern_traveler_tell_kingdoms_2", [
  ], "Tell me more about these opportunities.", "tavern_traveler_tell_kingdoms_3", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_2:close_window
  [anyone|plyr, "tavern_traveler_tell_kingdoms_2", [
  ], "Thank you. That was all I needed to know", "close_window", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_3:tavern_traveler_tell_kingdoms_4
  [anyone, "tavern_traveler_tell_kingdoms_3", [
    (gt, "$player_has_homage", 0),
  ], "Well, you probably know everything I could tell you already. You seem to be doing pretty well.", "tavern_traveler_tell_kingdoms_4", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_3:tavern_traveler_tell_kingdoms_4.1
  [anyone, "tavern_traveler_tell_kingdoms_3", [
  ], "The kingdoms will pay good money for mercenaries if they are engaged in a war. If you have done a bit of fighting, speaking with one of their lords will probably result in being offered a mercenary contract. However the real rewards come if you can manage to become a vassal to a king. A vassal can own villages, castles and towns and get rich with the taxes and revenues of these estates. Normally, only nobles of the realm own land in this way, but in time of war, a king will not hesitate to accept someone who distinugishes {himself/herself} on the battlefield as a vassal, and grant {him/her} the right to own land.", "tavern_traveler_tell_kingdoms_4", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_4:tavern_traveler_tell_kingdoms_5
  [anyone, "tavern_traveler_tell_kingdoms_4", [
  ], "The only path closed to a an adventurer such as you would be becoming the {king/queen} of a kingdom. The people and nobles of these lands would never accept an upstart adventurer as their ruler. But don't think that kings can sit on their thrones too comfortably, either. They have their own rivals, those who are born to the right family, who could go around and stir up trouble saying they have a better claim to the throne than the current king. If those claim holders could find supporters, they could easily start civil wars and perhaps even replace the king one day.", "tavern_traveler_tell_kingdoms_5", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_5:tavern_traveler_tell_kingdoms_6
  [anyone|plyr, "tavern_traveler_tell_kingdoms_5", [
  ], "Interesting. Where can I find these claim holders?", "tavern_traveler_tell_kingdoms_6", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_5:close_window
  [anyone|plyr, "tavern_traveler_tell_kingdoms_5", [
  ], "I guess I heard enough already. Thank you.", "close_window", [
  ]],

  # dlga_tavern_traveler_tell_kingdoms_6:tavern_traveler_pretalk
  [anyone, "tavern_traveler_tell_kingdoms_6", [
  ], "A claim holder's life would be in danger in his own country of course. Therefore, they usually stay at rival courts, raising support and hoping to find someone willing to champion their cause. I usually hear news about some of them, and may be able to tell you their location with some precision. But of course, I would ask for a little something for such a service.", "tavern_traveler_pretalk", [
    (assign, "$traveller_claimants_mentioned", 1),
  ]],

  # dlga_tavern_traveler_talk:tavern_traveler_pretender_location
  [anyone|plyr, "tavern_traveler_talk", [
    (eq, "$traveller_claimants_mentioned", 1),
  ], "I want to know the location of a claimant.", "tavern_traveler_pretender_location", [
  ]],

  # dlga_tavern_traveler_pretender_location:tavern_traveler_pretender_location_ask
  [anyone, "tavern_traveler_pretender_location", [
  ], "Whose location do you want to know?", "tavern_traveler_pretender_location_ask", [
  ]],

  # dlga_tavern_traveler_pretender_location_ask:tavern_traveler_pretender_location_ask_2
  [anyone|plyr|repeat_for_troops, "tavern_traveler_pretender_location_ask", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", pretenders_begin, pretenders_end),
    (neg|troop_slot_eq, ":repeat_object", slot_troop_occupation, slto_kingdom_hero),
    (troop_slot_ge, ":repeat_object", slot_troop_cur_center, 1),
    (str_store_troop_name, s11, ":repeat_object"),
    (neg|eq, ":repeat_object", "$supported_pretender"),
  ], "{s11}", "tavern_traveler_pretender_location_ask_2", [
    (store_repeat_object, "$temp"),
  ]],

  # dlga_tavern_traveler_pretender_location_ask:tavern_traveler_pretalk
  [anyone|plyr, "tavern_traveler_pretender_location_ask", [
  ], "Never mind.", "tavern_traveler_pretalk", [
  ]],

  # dlga_tavern_traveler_pretender_location_ask_2:tavern_traveler_pretender_location_ask_money
  [anyone, "tavern_traveler_pretender_location_ask_2", [
  ], "I can reveal this information to you for a small price, let's say 30 denars.", "tavern_traveler_pretender_location_ask_money", [
  ]],

  # dlga_tavern_traveler_pretender_location_ask_money:tavern_traveler_pretender_location_tell
  [anyone|plyr, "tavern_traveler_pretender_location_ask_money", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 30),
  ], "All right. Here is 30 denars.", "tavern_traveler_pretender_location_tell", [
    (troop_remove_gold, trp_player, 30),
  ]],

  # dlga_tavern_traveler_pretender_location_ask_money:tavern_traveler_pretalk
  [anyone|plyr, "tavern_traveler_pretender_location_ask_money", [
  ], "Never mind.", "tavern_traveler_pretalk", [
  ]],

  # dlga_tavern_traveler_pretender_location_tell:tavern_traveler_pretalk
  [anyone, "tavern_traveler_pretender_location_tell", [
  ], "{s15} is currently at {s11}.", "tavern_traveler_pretalk", [
    (str_store_troop_name, s15, "$temp"),
    (troop_get_slot, ":cur_center", "$temp", slot_troop_cur_center),
    (str_store_party_name, s11, ":cur_center"),
  ]],

  # dlga_tavern_traveler_talk:tavern_traveler_companion_location
  [anyone|plyr, "tavern_traveler_talk", [
  ], "I am looking for one of my companions...", "tavern_traveler_companion_location", [
  ]],

  # dlga_tavern_traveler_companion_location:tavern_traveler_companion_location_ask
  [anyone, "tavern_traveler_companion_location", [
  ], "Maybe I can help you. Who are you looking for?", "tavern_traveler_companion_location_ask", [
  ]],

  # dlga_tavern_traveler_companion_location_ask:tavern_traveler_companion_location_ask_2
  [anyone|plyr|repeat_for_troops, "tavern_traveler_companion_location_ask", [
    (store_repeat_object, ":troop_no"),
    (is_between, ":troop_no", companions_begin, companions_end),
    (troop_slot_ge, ":troop_no", slot_troop_cur_center, 1),
    (troop_slot_ge, ":troop_no", slot_troop_playerparty_history, 1),
    (str_store_troop_name, s11, ":troop_no"),
  ], "{s11}", "tavern_traveler_companion_location_ask_2", [
    (store_repeat_object, "$temp"),
  ]],

  # dlga_tavern_traveler_companion_location_ask:tavern_traveler_pretalk
  [anyone|plyr, "tavern_traveler_companion_location_ask", [
  ], "Never mind.", "tavern_traveler_pretalk", [
  ]],

  # dlga_tavern_traveler_companion_location_ask_2:tavern_traveler_companion_location_ask_money
  [anyone, "tavern_traveler_companion_location_ask_2", [
    (str_store_troop_name, s15, "$temp"),
  ], "I guess I know where {s15} is. For 30 denars, I'll tell you.", "tavern_traveler_companion_location_ask_money", [
  ]],

  # dlga_tavern_traveler_companion_location_ask_money:tavern_traveler_companion_location_tell
  [anyone|plyr, "tavern_traveler_companion_location_ask_money", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 30),
  ], "All right. Here is 30 denars.", "tavern_traveler_companion_location_tell", [
    (troop_remove_gold, trp_player, 30),
  ]],

  # dlga_tavern_traveler_companion_location_ask_money:tavern_traveler_pretalk
  [anyone|plyr, "tavern_traveler_companion_location_ask_money", [
  ], "Never mind.", "tavern_traveler_pretalk", [
  ]],

  # dlga_tavern_traveler_companion_location_tell:tavern_traveler_pretalk
  [anyone, "tavern_traveler_companion_location_tell", [
  ], "{s15} is currently at {s11}.", "tavern_traveler_pretalk", [
    (str_store_troop_name, s15, "$temp"),
    (troop_get_slot, ":cur_center", "$temp", slot_troop_cur_center),
    (str_store_party_name, s11, ":cur_center"),
  ]],

  # dlga_tavern_traveler_talk:close_window
  [anyone|plyr, "tavern_traveler_talk", [
  ], "Farewell.", "close_window", [
  ]],

  # dlga_start:tavern_traveler_answer
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_traveler_1, trp_tavern_bookseller_1),
    (party_get_slot, ":traveler_info_faction", "$g_encountered_party", slot_center_traveler_info_faction),
    (str_store_faction_name, s17, ":traveler_info_faction"),
  ], "Greetings. They say you're the kind of {man/woman} who'd be interested to hear that I travel frequently to {s17}. I'll tell you all I know for a mere 100 denars.", "tavern_traveler_answer", [
  ]],

  # dlga_tavern_traveler_answer:tavern_traveler_continue
  [anyone|plyr, "tavern_traveler_answer", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 100),
  ], "Here's 100 denars. Tell me what you know.", "tavern_traveler_continue", [
    (party_get_slot, ":traveler_info_faction", "$g_encountered_party", slot_center_traveler_info_faction),
    (call_script, "script_update_faction_traveler_notes", ":traveler_info_faction"),
    (change_screen_notes, 2, ":traveler_info_faction"),
  ]],

  # dlga_tavern_traveler_answer:close_window
  [anyone|plyr, "tavern_traveler_answer", [
  ], "Sorry friend. I am not interested.", "close_window", [
  ]],

  # dlga_tavern_traveler_continue:close_window
  [anyone, "tavern_traveler_continue", [
  ], "Well, that's all I can tell you. Good bye.", "close_window", [
    (troop_remove_gold, trp_player, 100),
  ]],

  # dlga_start:bookseller_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_bookseller_1, trp_tavern_minstrel_1),
  ], "Good day {sir/madam}, will you be looking at my books?", "bookseller_talk", [
  ]],

  # dlga_bookseller_talk:bookseller_buy
  [anyone|plyr, "bookseller_talk", [
  ], "Yes. Show me what you have for sale.", "bookseller_buy", [
  ]],

  # dlga_bookseller_buy:book_trade_completed
  [anyone, "bookseller_buy", [
  ], "Of course {sir/madam}.", "book_trade_completed", [
    (change_screen_trade),
  ]],

  # dlga_book_trade_completed:bookseller_talk
  [anyone, "book_trade_completed", [
  ], "Anything else?", "bookseller_talk", [
  ]],

  # dlga_bookseller_talk:close_window
  [anyone|plyr, "bookseller_talk", [
  ], "Nothing. Thanks.", "close_window", [
  ]],

  # dlga_start:close_window.83
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_tavern_minstrel_1, trp_npc1),
  ], "TODO: Hello. I am a minstrel. (Not implemeted yet)", "close_window", [
  ]],

  # dlga_start:farmer_from_bandit_village_1
  [anyone, "start", [
    (eq, "$talk_context", tc_tavern_talk),
    (eq, "$g_talk_troop", trp_farmer_from_bandit_village),
    (neg|check_quest_active, "qst_eliminate_bandits_infesting_village"),
    (neg|check_quest_active, "qst_deal_with_bandits_at_lords_village"),
    (assign, ":end_cond", 168),
    (try_for_range, ":cur_village", 78, ":end_cond"),
      (party_slot_eq, ":cur_village", slot_village_bound_center, "$g_encountered_party"),
      (party_slot_ge, ":cur_village", slot_village_infested_by_bandits, 1),
      (str_store_party_name, s1, ":cur_village"),
      (quest_set_slot, qst_eliminate_bandits_infesting_village, slot_quest_target_center, ":cur_village"),
      (quest_set_slot, qst_eliminate_bandits_infesting_village, slot_quest_current_state, 0),
      (party_get_slot, ":village_elder", ":cur_village", slot_town_elder),
      (quest_set_slot, qst_eliminate_bandits_infesting_village, slot_quest_giver_troop, ":village_elder"),
      (quest_set_slot, qst_eliminate_bandits_infesting_village, slot_quest_giver_center, ":cur_village"),
      (assign, ":end_cond", 0),
    (try_end),
  ], "{My lord/Madam}, you look like a {man/lady} of the sword and someone who could help us. Will you hear my plea?", "farmer_from_bandit_village_1", [
  ]],

  # dlga_farmer_from_bandit_village_1:farmer_from_bandit_village_2
  [anyone|plyr, "farmer_from_bandit_village_1", [
  ], "What is the matter, my good man?", "farmer_from_bandit_village_2", [
  ]],

  # dlga_farmer_from_bandit_village_1:farmer_from_bandit_village_2.1
  [anyone|plyr, "farmer_from_bandit_village_1", [
  ], "What are you blurbing about peasant? Speak out.", "farmer_from_bandit_village_2", [
  ]],

  # dlga_farmer_from_bandit_village_2:farmer_from_bandit_village_3
  [anyone, "farmer_from_bandit_village_2", [
  ], "A band of brigands have taken refuge in our village. They take everything we have, force us to serve them, and do us much evil. If one of us so much as breathes a word of protest, they kill the poor soul on the spot right away. Our lives have become unbearable. I risked my skin and ran away to find someone who can help us.", "farmer_from_bandit_village_3", [
  ]],

  # dlga_farmer_from_bandit_village_3:farmer_from_bandit_village_4
  [anyone|plyr, "farmer_from_bandit_village_3", [
  ], "Why don't you go to the lord of your village? He should take care of the vermin.", "farmer_from_bandit_village_4", [
  ]],

  # dlga_farmer_from_bandit_village_4:farmer_from_bandit_village_5
  [anyone, "farmer_from_bandit_village_4", [
  ], "I did, {sir/madam}, but our lord's men did not let me see him and said he was occupied with more important matters and that we should deal with our own problem ourselves. Please {sir/madam}, you look like a {man/lady} of valor and a fearsome warrior, and you have no doubt many friends and soldiers at your service. If there is anyone who can help us, it's you.", "farmer_from_bandit_village_5", [
    (assign, "$temp", 0),
  ]],

  # dlga_farmer_from_bandit_village_5:farmer_from_bandit_village_accepted
  [anyone|plyr, "farmer_from_bandit_village_5", [
  ], "Very well, I'll help you. Where is this village?", "farmer_from_bandit_village_accepted", [
  ]],

  # dlga_farmer_from_bandit_village_5:farmer_from_bandit_village_denied
  [anyone|plyr, "farmer_from_bandit_village_5", [
  ], "I can't be bothered with this right now.", "farmer_from_bandit_village_denied", [
  ]],

  # dlga_farmer_from_bandit_village_5:farmer_from_bandit_village_barter
  [anyone|plyr, "farmer_from_bandit_village_5", [
    (eq, "$temp", 0),
  ], "Why would I fight these bandits? What's in it for me?", "farmer_from_bandit_village_barter", [
  ]],

  # dlga_farmer_from_bandit_village_accepted:close_window
  [anyone, "farmer_from_bandit_village_accepted", [
  ], "God bless you, {sir/madam}. Our village is {s7}. It is not too far from here.", "close_window", [
    (quest_get_slot, ":target_center", qst_eliminate_bandits_infesting_village, slot_quest_target_center),
    (str_store_party_name_link, s7, ":target_center"),
    (setup_quest_text, qst_eliminate_bandits_infesting_village),
    (str_store_string, s2, "@A villager from {s7} begged you to save their village from the bandits that took refuge there."),
    (call_script, "script_start_quest", qst_eliminate_bandits_infesting_village, "$g_talk_troop"),
  ]],

  # dlga_farmer_from_bandit_village_denied:close_window
  [anyone, "farmer_from_bandit_village_denied", [
  ], "As you say {sir/madam}. Forgive me for bothering you.", "close_window", [
  ]],

  # dlga_farmer_from_bandit_village_barter:farmer_from_bandit_village_5
  [anyone, "farmer_from_bandit_village_barter", [
  ], "We are but poor farmers {sir/madam}, and the bandits have already got most of what we have on this world. but we'll be glad to share with you whatever we have got. And we'll always be in your gratitude if you help us.", "farmer_from_bandit_village_5", [
    (assign, "$temp", 1),
  ]],

  # dlga_start:close_window.84
  [anyone, "start", [
    (eq, "$talk_context", tc_tavern_talk),
    (eq, "$g_talk_troop", trp_farmer_from_bandit_village),
    (check_quest_active, "qst_eliminate_bandits_infesting_village"),
  ], "Thank you for helping us {sir/madam}. Crush those bandits!", "close_window", [
  ]],

  # dlga_start:mercenary_tavern_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_tavern_talk),
    (party_get_slot, ":mercenary_troop", "$g_encountered_party", slot_center_mercenary_troop_type),
    (party_get_slot, ":mercenary_amount", "$g_encountered_party", slot_center_mercenary_troop_amount),
    (gt, ":mercenary_amount", 0),
    (store_sub, reg3, ":mercenary_amount", 1),
    (store_sub, reg4, reg3, 1),
    (call_script, "script_game_get_join_cost", ":mercenary_troop"),
    (assign, ":join_cost", reg0),
    (store_mul, reg5, ":mercenary_amount", reg0),
    (party_get_free_companions_capacity, ":free_capacity", p_main_party),
    (val_min, ":mercenary_amount", ":free_capacity"),
    (store_troop_gold, ":cur_gold", trp_player),
    (try_begin),
      (gt, ":join_cost", 0),
      (val_div, ":cur_gold", ":join_cost"),
      (val_min, ":mercenary_amount", ":cur_gold"),
    (try_end),
    (assign, "$temp", ":mercenary_amount"),
  ], "Do you have a need for mercenaries, {sir/madam}? {reg3?Me and {reg4?{reg3} of my mates:one of my mates} are:I am} looking for a master. We'll join you for {reg5} denars.", "mercenary_tavern_talk", [
  ]],

  # dlga_start:mercenary_after_recruited
  [anyone, "start", [
    (eq, "$talk_context", tc_tavern_talk),
  ], "Any orders, {sir/madam}?", "mercenary_after_recruited", [
  ]],

  # dlga_mercenary_after_recruited:mercenary_after_recruited_2
  [anyone|plyr, "mercenary_after_recruited", [
  ], "Make your preparations. We'll be moving at dawn.", "mercenary_after_recruited_2", [
  ]],

  # dlga_mercenary_after_recruited:mercenary_after_recruited_2.1
  [anyone|plyr, "mercenary_after_recruited", [
  ], "Take your time. We'll be staying in this town for a while.", "mercenary_after_recruited_2", [
  ]],

  # dlga_mercenary_after_recruited_2:close_window
  [anyone, "mercenary_after_recruited_2", [
  ], "Yes {sir/madam}. We'll be ready when you tell us to leave.", "close_window", [
  ]],

  # dlga_mercenary_tavern_talk:mercenary_tavern_talk_hire
  [anyone|plyr, "mercenary_tavern_talk", [
    (party_get_slot, ":mercenary_amount", "$g_encountered_party", slot_center_mercenary_troop_amount),
    (eq, ":mercenary_amount", "$temp"),
    (party_get_slot, ":mercenary_troop", "$g_encountered_party", slot_center_mercenary_troop_type),
    (call_script, "script_game_get_join_cost", ":mercenary_troop"),
    (store_mul, reg5, "$temp", reg0),
  ], "All right. I will hire all of you. Here is {reg5} denars.", "mercenary_tavern_talk_hire", [
  ]],

  # dlga_mercenary_tavern_talk:mercenary_tavern_talk_hire.1
  [anyone|plyr, "mercenary_tavern_talk", [
    (party_get_slot, ":npc_volunteer_troop_amount", "$g_encountered_party", slot_center_npc_volunteer_troop_amount),
    (neg|ge, "$temp", ":npc_volunteer_troop_amount"),
    (gt, "$temp", 0),
    (assign, reg6, "$temp"),
    (party_get_slot, ":npc_volunteer_troop_type", "$g_encountered_party", slot_center_npc_volunteer_troop_type),
    (call_script, "script_game_get_join_cost", ":npc_volunteer_troop_type"),
    (store_mul, reg5, "$temp", reg0),
  ], "All right. But I can only hire {reg6} of you. Here is {reg5} denars.", "mercenary_tavern_talk_hire", [
  ]],

  # dlga_mercenary_tavern_talk_hire:close_window
  [anyone, "mercenary_tavern_talk_hire", [
    (store_random_in_range, ":rand", 0, 4),
    (try_begin),
      (eq, ":rand", 0),
      (gt, "$temp", 1),
      (str_store_string, s17, "@You chose well, {sir/madam}. My lads know how to keep their word and earn their pay."),
    (else_try),
      (eq, ":rand", 1),
      (str_store_string, s17, "@Well done, {sir/madam}. Keep the money and wine coming our way, and there's no foe in Calradia you need fear."),
    (else_try),
      (eq, ":rand", 2),
      (str_store_string, s17, "@We are at your service, {sir/madam}. Point us in the direction of those who need hurting, and we'll do the rest."),
    (else_try),
      (str_store_string, s17, "@You will not be dissapointed {sir/madam}. You will not find better warriors in all Calradia."),
    (try_end),
  ], "{s17}", "close_window", [
    (party_get_slot, ":mercenary_troop", "$g_encountered_party", slot_center_mercenary_troop_type),
    (call_script, "script_game_get_join_cost", ":mercenary_troop"),
    (store_mul, ":total_cost", "$temp", reg0),
    (troop_remove_gold, trp_player, ":total_cost"),
    (party_add_members, "p_main_party", ":mercenary_troop", "$temp"),
    (party_set_slot, "$g_encountered_party", slot_center_mercenary_troop_amount, 0),
  ]],

  # dlga_mercenary_tavern_talk:tavern_mercenary_cant_lead
  [anyone|plyr, "mercenary_tavern_talk", [
    (eq, "$temp", 0),
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
  ], "That sounds good. But I can't afford to hire any more men right now.", "tavern_mercenary_cant_lead", [
  ]],

  # dlga_tavern_mercenary_cant_lead:close_window
  [anyone, "tavern_mercenary_cant_lead", [
  ], "That's a pity. Well, {reg3?we will:I will} be lingering around here for a while, if you need to hire anyone.", "close_window", [
  ]],

  # dlga_mercenary_tavern_talk:tavern_mercenary_cant_lead.1
  [anyone|plyr, "mercenary_tavern_talk", [
    (eq, "$temp", 0),
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (eq, ":dest_val", 0),
  ], "That sounds good. But I can't lead any more men right now.", "tavern_mercenary_cant_lead", [
  ]],

  # dlga_mercenary_tavern_talk:close_window
  [anyone|plyr, "mercenary_tavern_talk", [
  ], "Sorry. I don't need any other men right now.", "close_window", [
  ]],

  # dlga_start:thieves_talk
  [anyone, "start", [
    (store_current_scene, ":current_scene"),
    (eq, ":current_scene", scn_sherwood2),
  ], "Arrr! Welcome to the den of thieves, ya miscreant! Some of me boys be hiding in the woods nearby - but they'll join your party for 500 Denars each!", "thieves_talk", [
  ]],

  # dlga_thieves_pre_talk:thieves_talk
  [anyone, "thieves_pre_talk", [
  ], "Anything else?", "thieves_talk", [
  ]],

  # dlga_thieves_talk:thieves_pre_talk
  [anyone|plyr, "thieves_talk", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 1),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 500),
  ], "I need to hire an outlaw. (500 Denars)", "thieves_pre_talk", [
    (display_message, "@Party full!"),
  ]],

  # dlga_thieves_talk:thieves_pre_talk
  [anyone|plyr, "thieves_talk", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 500),
  ], "I need to hire an outlaw. (500 Denars)", "thieves_pre_talk", [
    (troop_join, "$convictmerc", 0),
    (troop_remove_gold, trp_player, 500),
  ]],

  # dlga_thieves_talk:close_window
  [anyone|plyr, "thieves_talk", [
  ], "I need to take refuge here.", "close_window", [
    (assign, "$madnessnightmare", 1),
    (rest_for_hours_interactive, 168, 5, 0),
    (finish_mission),
  ]],

  # dlga_thieves_talk:close_window.1
  [anyone|plyr, "thieves_talk", [
  ], "That will be all.", "close_window", [
  ]],

  # dlga_start:mayor_begin
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_mayor, trp_village_1_elder),
    (eq, "$theguardian", 2),
    (neg|eq, "$g_talk_troop", trp_town_3_mayor),
  ], "A distant Guild Master awaits you...", "mayor_begin", [
  ]],

  # dlga_start:mayor_begin.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_mayor, trp_village_1_elder),
    (eq, "$theguardian", 2),
    (eq, "$g_talk_troop", trp_town_3_mayor),
  ], "Welcome to our secret society! The Guardians of the Sphere are devoted to keeping the Locnar - a source of immense and pure evil - out of the wrong hands. We need your help! Return to the museum and complete the Guardian exhibit. Then begin the Test exhibit. Once you have found the Locnar, retrieve it - place it, and the item you used to locate it, into the oubliette in the Catacombs at the bottom of the dungeon in Praven. Then return to the museum and tell the caretaker it was already taken - do NOT return the green meteorite to the museum! Only if the Locnar is locked away in this place and entirely forgotten... can its powers be stopped! Good luck!", "mayor_begin", [
    (assign, "$theguardian", 3),
  ]],

  # dlga_start:mayor_begin.2
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_mayor, trp_village_1_elder),
    (eq, "$g_talk_troop_met", 0),
    (this_or_next|eq, "$players_kingdom", "$g_encountered_party_faction"),
    (eq, "$g_encountered_party_faction", fac_player_supporters_faction),
  ], "Good day, my lord.", "mayor_begin", [
  ]],

  # dlga_start:mayor_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_mayor, trp_village_1_elder),
    (eq, "$g_talk_troop_met", 0),
    (str_store_party_name, s9, "$current_town"),
  ], "Hello stranger, you seem to be new to {s9}. I am the guild master of the town.", "mayor_talk", [
  ]],

  # dlga_start:mayor_begin.3
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_mayor, trp_village_1_elder),
  ], "Good day, {playername}.", "mayor_begin", [
    (try_begin),
      (eq, "$merchant_offered_quest", qst_persuade_lords_to_make_peace),
      (party_get_slot, ":target_faction", "p_town_13", slot_quest_target_faction),
      (party_get_slot, ":object_faction", "p_town_13", slot_quest_object_faction),
      (store_relation, ":reln", ":target_faction", ":object_faction"),
      (ge, ":reln", 0),
      (assign, "$merchant_quest_last_offerer", -1),
      (assign, "$merchant_offered_quest", -1),
    (try_end),
  ]],

  # dlga_mayor_begin:lord_persuade_lords_to_make_peace_completed
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_persuade_lords_to_make_peace"),
    (quest_slot_eq, qst_persuade_lords_to_make_peace, slot_quest_giver_troop, "$g_talk_troop"),
    (check_quest_succeeded, qst_persuade_lords_to_make_peace),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (val_mul, ":quest_target_troop", -1),
    (val_mul, ":quest_object_troop", -1),
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_faction", qst_persuade_lords_to_make_peace, slot_quest_object_faction),
    (str_store_troop_name, s12, ":quest_target_troop"),
    (str_store_troop_name, s13, ":quest_object_troop"),
    (str_store_faction_name, s14, ":quest_target_faction"),
    (str_store_faction_name, s15, ":quest_object_faction"),
    (str_store_party_name, s19, "$current_town"),
  ], "{playername}, it was an incredible feat to get {s14} and {s15} make peace, and you made it happen. Your involvement has not only saved our town from disaster, but it has also saved thousands of lives, and put an end to all the grief this bitter war has caused. As the townspeople of {s19}, know that we'll be good on our word, and we are ready to pay the {reg12} denars we promised.", "lord_persuade_lords_to_make_peace_completed", [
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_faction", qst_persuade_lords_to_make_peace, slot_quest_object_faction),
    (assign, "$g_force_peace_faction_1", ":quest_target_faction"),
    (assign, "$g_force_peace_faction_2", ":quest_object_faction"),
    (quest_get_slot, ":quest_reward", qst_persuade_lords_to_make_peace, slot_quest_gold_reward),
    (assign, reg12, ":quest_reward"),
    (add_xp_as_reward, 4000),
  ]],

  # dlga_lord_persuade_lords_to_make_peace_completed:lord_persuade_lords_to_make_peace_pay
  [anyone|plyr, "lord_persuade_lords_to_make_peace_completed", [
  ], "Thank you. Let me have the money.", "lord_persuade_lords_to_make_peace_pay", [
  ]],

  # dlga_lord_persuade_lords_to_make_peace_completed:lord_persuade_lords_to_make_peace_no_pay
  [anyone|plyr, "lord_persuade_lords_to_make_peace_completed", [
  ], "No need for a payment. I only did what was right.", "lord_persuade_lords_to_make_peace_no_pay", [
  ]],

  # dlga_lord_persuade_lords_to_make_peace_pay:close_window
  [anyone, "lord_persuade_lords_to_make_peace_pay", [
  ], "Oh, yes, of course. We had already got the money for you. Here, please accept these {reg12} denars together with our most sincere thanks. Me and the people of our town will not forget your help.", "close_window", [
    (quest_get_slot, ":quest_reward", qst_persuade_lords_to_make_peace, slot_quest_gold_reward),
    (call_script, "script_troop_add_gold", 0, ":quest_reward"),
    (call_script, "script_change_player_relation_with_center", "$current_town", 5),
    (call_script, "script_end_quest", qst_persuade_lords_to_make_peace),
    (quest_get_slot, ":quest_reward", qst_persuade_lords_to_make_peace, slot_quest_gold_reward),
    (assign, reg12, ":quest_reward"),
  ]],

  # dlga_lord_persuade_lords_to_make_peace_no_pay:close_window
  [anyone, "lord_persuade_lords_to_make_peace_no_pay", [
  ], "You are indeed an extraordinary person, {sir/madame}, and it is an honour for me to have known you. You not only did what was impossible and put an end to this terrible war, but you won't even accept a reward for it. Very well, I will not insist on the matter, but please know that you will have our eternal respect and gratitude.", "close_window", [
    (call_script, "script_change_player_honor", 3),
    (call_script, "script_change_player_relation_with_center", "$current_town", 8),
    (call_script, "script_end_quest", qst_persuade_lords_to_make_peace),
  ]],

  # dlga_mayor_begin:lord_deal_with_night_bandits_completed
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_deal_with_night_bandits"),
    (quest_slot_eq, qst_deal_with_night_bandits, slot_quest_giver_troop, "$g_talk_troop"),
    (check_quest_succeeded, qst_deal_with_night_bandits),
  ], "Very nice work, {playername}, you made short work of those lawless curs. Thank you kindly for all your help, and please accept this bounty of 150 denars.", "lord_deal_with_night_bandits_completed", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (add_xp_as_reward, 400),
      (call_script, "script_troop_add_gold", 0, 300),
      (call_script, "script_change_player_relation_with_center", "$current_town", 2),
      (call_script, "script_end_quest", qst_deal_with_night_bandits),
    (else_try),
      (add_xp_as_reward, 200),
      (call_script, "script_troop_add_gold", 0, 150),
      (call_script, "script_change_player_relation_with_center", "$current_town", 1),
      (call_script, "script_end_quest", qst_deal_with_night_bandits),
    (try_end),
  ]],

  # dlga_lord_deal_with_night_bandits_completed:close_window
  [anyone|plyr, "lord_deal_with_night_bandits_completed", [
  ], "It was my pleasure, {s65}.", "close_window", [
  ]],

  # dlga_mayor_begin:mayor_looters_quest_response
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_deal_with_looters"),
    (quest_slot_eq, qst_deal_with_looters, slot_quest_giver_troop, "$g_talk_troop"),
  ], "Ah, {playername}. Have you any progress to report?", "mayor_looters_quest_response", [
  ]],

  # dlga_mayor_looters_quest_response:mayor_looters_quest_destroyed
  [anyone|plyr, "mayor_looters_quest_response", [
    (store_num_parties_destroyed_by_player, ":num_parties_destroyed_by_player", pt_looters),
    (party_template_get_slot, ":template_num_killed", pt_looters, slot_party_template_num_killed),
    (val_sub, ":num_parties_destroyed_by_player", ":template_num_killed"),
    (quest_get_slot, ":current_state", qst_deal_with_looters, slot_quest_current_state),
    (neg|ge, ":current_state", ":num_parties_destroyed_by_player"),
  ], "I've killed some looters.", "mayor_looters_quest_destroyed", [
  ]],

  # dlga_mayor_looters_quest_response:mayor_looters_quest_goods
  [anyone|plyr, "mayor_looters_quest_response", [
    (eq, 1, 0),
  ], "I've brought you some goods.", "mayor_looters_quest_goods", [
  ]],

  # dlga_mayor_looters_quest_response:close_window
  [anyone|plyr, "mayor_looters_quest_response", [
  ], "Not yet, sir. Farewell.", "close_window", [
  ]],

  # dlga_mayor_looters_quest_destroyed:mayor_looters_quest_destroyed_2
  [anyone, "mayor_looters_quest_destroyed", [
  ], "Aye, my scouts saw the whole thing. That should make anyone else think twice before turning outlaw! The bounty is 40 denars for every band, so that makes {reg1} in total. Here is your money, as promised.", "mayor_looters_quest_destroyed_2", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (store_num_parties_destroyed_by_player, ":num_parties_destroyed_by_player", pt_looters),
      (party_template_get_slot, ":template_num_killed", pt_looters, slot_party_template_num_killed),
      (val_sub, ":num_parties_destroyed_by_player", ":template_num_killed"),
      (quest_get_slot, ":current_state", qst_deal_with_looters, slot_quest_current_state),
      (store_sub, ":diff_val", ":num_parties_destroyed_by_player", ":current_state"),
      (val_mul, ":diff_val", 80),
      (assign, reg1, ":diff_val"),
      (call_script, "script_troop_add_gold", 0, ":diff_val"),
      (assign, ":current_state", ":num_parties_destroyed_by_player"),
      (quest_set_slot, qst_deal_with_looters, slot_quest_current_state, ":current_state"),
    (else_try),
      (store_num_parties_destroyed_by_player, ":num_parties_destroyed_by_player", pt_looters),
      (party_template_get_slot, ":template_num_killed", pt_looters, slot_party_template_num_killed),
      (val_sub, ":num_parties_destroyed_by_player", ":template_num_killed"),
      (quest_get_slot, ":current_state", qst_deal_with_looters, slot_quest_current_state),
      (store_sub, ":diff_val", ":num_parties_destroyed_by_player", ":current_state"),
      (val_mul, ":diff_val", 40),
      (assign, reg1, ":diff_val"),
      (call_script, "script_troop_add_gold", 0, ":diff_val"),
      (assign, ":current_state", ":num_parties_destroyed_by_player"),
      (quest_set_slot, qst_deal_with_looters, slot_quest_current_state, ":current_state"),
    (try_end),
  ]],

  # dlga_mayor_looters_quest_destroyed_2:close_window
  [anyone, "mayor_looters_quest_destroyed_2", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (quest_get_slot, ":target_amount", qst_deal_with_looters, slot_quest_target_amount),
      (quest_slot_ge, qst_deal_with_looters, slot_quest_current_state, ":target_amount"),
      (quest_get_slot, ":xp_reward", qst_deal_with_looters, slot_quest_xp_reward),
      (quest_get_slot, ":gold_reward", qst_deal_with_looters, slot_quest_gold_reward),
      (add_xp_as_reward, ":xp_reward"),
      (call_script, "script_troop_add_gold", 0, ":gold_reward"),
      (call_script, "script_change_troop_renown", 0, 2),
      (call_script, "script_change_player_relation_with_center", "$current_town", 10),
      (call_script, "script_end_quest", qst_deal_with_looters),
      (try_for_parties, ":cur_party"),
        (party_get_template_id, ":template_id", ":cur_party"),
        (eq, ":template_id", pt_looters),
        (party_set_flags, ":cur_party", pf_quest_party, 0),
      (try_end),
    (else_try),
      (quest_get_slot, ":target_amount", qst_deal_with_looters, slot_quest_target_amount),
      (quest_slot_ge, qst_deal_with_looters, slot_quest_current_state, ":target_amount"),
      (quest_get_slot, ":xp_reward", qst_deal_with_looters, slot_quest_xp_reward),
      (quest_get_slot, ":gold_reward", qst_deal_with_looters, slot_quest_gold_reward),
      (add_xp_as_reward, ":xp_reward"),
      (call_script, "script_troop_add_gold", 0, ":gold_reward"),
      (call_script, "script_change_troop_renown", 0, 1),
      (call_script, "script_change_player_relation_with_center", "$current_town", 5),
      (call_script, "script_end_quest", qst_deal_with_looters),
      (try_for_parties, ":cur_party"),
        (party_get_template_id, ":template_id", ":cur_party"),
        (eq, ":template_id", pt_looters),
        (party_set_flags, ":cur_party", pf_quest_party, 0),
      (try_end),
    (try_end),
  ], "And that's not the only good news! Thanks to you, the looters have ceased to be a threat. We've not had a single attack reported for some time now.   If there are any of them left, they've either run off or gone deep into hiding. That's good for business,   and what's good for business is good for the town!   I think that concludes our arrangement, {playername}. Please accept this silver as a token of my gratitude. Thank you, and farewell.", "close_window", [
  ]],

  # dlga_mayor_looters_quest_destroyed_2:mayor_looters_quest_response
  [anyone, "mayor_looters_quest_destroyed_2", [
  ], "Anything else you need?", "mayor_looters_quest_response", [
  ]],

  # dlga_mayor_looters_quest_goods:mayor_looters_quest_goods_response
  [anyone, "mayor_looters_quest_goods", [
    (quest_get_slot, reg1, qst_deal_with_looters, slot_quest_target_item),
  ], "Hah, I knew I could count on you! Just tell me which item to take from your baggage, and I'll send some men to collect it. I still need {reg1} denars' worth of goods.", "mayor_looters_quest_goods_response", [
  ]],

  # dlga_mayor_looters_quest_goods_response:mayor_looters_quest_goods_2
  [anyone|plyr|repeat_for_100, "mayor_looters_quest_goods_response", [
    (store_repeat_object, ":goods"),
    (val_add, ":goods", 102),
    (is_between, ":goods", trade_goods_begin, trade_goods_end),
    (player_has_item, ":goods"),
    (str_store_item_name, s5, ":goods"),
  ], "{s5}.", "mayor_looters_quest_goods_2", [
    (store_repeat_object, ":goods"),
    (val_add, ":goods", 102),
    (troop_remove_items, 0, ":goods", 1),
    (assign, ":value", reg0),
    (call_script, "script_troop_add_gold", 0, ":value"),
    (quest_get_slot, ":gold_num", qst_deal_with_looters, slot_quest_target_item),
    (val_sub, ":gold_num", ":value"),
    (quest_set_slot, qst_deal_with_looters, slot_quest_target_item, ":gold_num"),
    (str_store_item_name, s6, ":goods"),
  ]],

  # dlga_mayor_looters_quest_goods_response:mayor_looters_quest_goods_3
  [anyone|plyr, "mayor_looters_quest_goods_response", [
  ], "Nothing at the moment, sir.", "mayor_looters_quest_goods_3", [
  ]],

  # dlga_mayor_looters_quest_goods_3:mayor_looters_quest_response
  [anyone, "mayor_looters_quest_goods_3", [
  ], "Anything else you need?", "mayor_looters_quest_response", [
  ]],

  # dlga_mayor_looters_quest_goods_2:mayor_looters_quest_goods_response
  [anyone, "mayor_looters_quest_goods_2", [
    (quest_slot_ge, qst_deal_with_looters, slot_quest_target_item, 1),
    (quest_get_slot, reg1, qst_deal_with_looters, slot_quest_target_item),
  ], "Excellent, here is the money for your {s6}. Do you have any more goods to give me? I still need {reg1} denars' worth of goods.", "mayor_looters_quest_goods_response", [
  ]],

  # dlga_mayor_looters_quest_goods_2:close_window
  [anyone, "mayor_looters_quest_goods_2", [
    (neg|quest_slot_ge, qst_deal_with_looters, slot_quest_target_item, 1),
    (quest_get_slot, ":xp_reward", qst_deal_with_looters, slot_quest_xp_reward),
    (quest_get_slot, ":gold_reward", qst_deal_with_looters, slot_quest_gold_reward),
    (add_xp_as_reward, ":xp_reward"),
    (call_script, "script_troop_add_gold", 0, ":gold_reward"),
    (call_script, "script_change_player_relation_with_center", "$current_town", 3),
    (call_script, "script_end_quest", qst_deal_with_looters),
    (try_for_parties, ":cur_party_no"),
      (party_get_template_id, ":cur_party_template", ":cur_party_no"),
      (eq, ":cur_party_template", pt_looters),
      (party_set_flags, ":cur_party_no", pf_quest_party, 0),
    (try_end),
  ], "Well done, {playername}, that's the last of the goods I need. Here is the money for your {s6}, and a small bonus for helping me out. I'm afraid I won't be paying for any more goods, nor bounties on looters, but you're welcome to keep hunting the bastards if any remain. Thank you for your help, I won't forget it.", "close_window", [
  ]],

  # dlga_mayor_begin:close_window
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_move_cattle_herd"),
    (quest_slot_eq, qst_move_cattle_herd, slot_quest_giver_troop, "$g_talk_troop"),
    (check_quest_succeeded, qst_move_cattle_herd),
  ], "Good to see you again {playername}. I have heard that you have delivered the cattle successfully. I will tell the merchants how reliable you are. And here is your pay, {reg8} denars.", "close_window", [
    (quest_get_slot, ":quest_gold_reward", qst_move_cattle_herd, slot_quest_gold_reward),
    (call_script, "script_troop_add_gold", 0, ":quest_gold_reward"),
    (store_div, ":xp_reward", ":quest_gold_reward", 3),
    (add_xp_as_reward, ":xp_reward"),
    (call_script, "script_change_troop_renown", 0, 1),
    (call_script, "script_change_player_relation_with_center", "$current_town", 3),
    (call_script, "script_end_quest", qst_move_cattle_herd),
    (assign, reg8, ":quest_gold_reward"),
  ]],

  # dlga_mayor_begin:move_cattle_herd_failed
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_move_cattle_herd"),
    (quest_slot_eq, qst_move_cattle_herd, slot_quest_giver_troop, "$g_talk_troop"),
    (check_quest_failed, qst_move_cattle_herd),
  ], "I heard that you have lost the cattle herd on your way to {s9}. I had a very difficult time explaining your failure to the owner of that herd, {sir/madam}. Do you have anything to say?", "move_cattle_herd_failed", [
  ]],

  # dlga_move_cattle_herd_failed:move_cattle_herd_failed_2
  [anyone|plyr, "move_cattle_herd_failed", [
  ], "I am sorry. But I was attacked on the way.", "move_cattle_herd_failed_2", [
  ]],

  # dlga_move_cattle_herd_failed:move_cattle_herd_failed_2.1
  [anyone|plyr, "move_cattle_herd_failed", [
  ], "I am sorry. The stupid animals wandered off during the night.", "move_cattle_herd_failed_2", [
  ]],

  # dlga_move_cattle_herd_failed_2:merchant_ask_for_debts
  [anyone, "move_cattle_herd_failed_2", [
  ], "Well, it was your responsibility to deliver that herd safely, no matter what. You should know that the owner of the herd demanded to be compensated for his loss, and I had to pay him 1000 denars. So you now owe me that money.", "merchant_ask_for_debts", [
    (assign, "$debt_to_merchants_guild", 1000),
    (call_script, "script_end_quest", qst_move_cattle_herd),
  ]],

  # dlga_mayor_begin:close_window.1
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_kidnapped_girl"),
    (quest_slot_eq, qst_kidnapped_girl, slot_quest_current_state, 4),
    (quest_slot_eq, qst_kidnapped_girl, slot_quest_giver_troop, "$g_talk_troop"),
  ], "Dear {playername}. I am in your debt for bringing back my friend's daughter.  Please take these {reg8} denars that I promised you.  My friend wished he could give more but paying that ransom brought him to his knees.", "close_window", [
    (quest_get_slot, ":quest_gold_reward", qst_kidnapped_girl, slot_quest_gold_reward),
    (call_script, "script_troop_add_gold", 0, ":quest_gold_reward"),
    (assign, reg8, ":quest_gold_reward"),
    (assign, ":xp_reward", ":quest_gold_reward"),
    (val_mul, ":xp_reward", 2),
    (val_add, ":xp_reward", 100),
    (add_xp_as_reward, ":xp_reward"),
    (call_script, "script_change_troop_renown", 0, 3),
    (call_script, "script_change_player_relation_with_center", "$current_town", 2),
    (call_script, "script_end_quest", qst_kidnapped_girl),
  ]],

  # dlga_mayor_begin:mayor_friendly_pretalk
  [anyone, "mayor_begin", [
    (check_quest_active, "qst_troublesome_bandits"),
    (check_quest_succeeded, qst_troublesome_bandits),
    (quest_slot_eq, qst_troublesome_bandits, slot_quest_giver_troop, "$g_talk_troop"),
  ], "I have heard about your deeds. You have given those bandits the punishment they deserved. You are really as good as they say. Here is your reward: {reg5} denars. I would like to give more but those bandits almost brought me to bankruptcy.", "mayor_friendly_pretalk", [
    (try_begin),
      (eq, "$background_answer_3", cb3_assassin),
      (quest_get_slot, ":gold_reward", qst_troublesome_bandits, slot_quest_gold_reward),
      (call_script, "script_troop_add_gold", 0, ":gold_reward"),
      (assign, ":tmp_val", ":gold_reward"),
      (val_mul, ":tmp_val", 14),
      (add_xp_as_reward, ":tmp_val"),
      (call_script, "script_change_player_relation_with_center", "$current_town", 4),
      (call_script, "script_change_troop_renown", 0, 6),
      (call_script, "script_end_quest", qst_troublesome_bandits),
      (assign, reg5, ":gold_reward"),
    (else_try),
      (quest_get_slot, ":gold_reward", qst_troublesome_bandits, slot_quest_gold_reward),
      (call_script, "script_troop_add_gold", 0, ":gold_reward"),
      (assign, ":tmp_val", ":gold_reward"),
      (val_mul, ":tmp_val", 7),
      (add_xp_as_reward, ":tmp_val"),
      (call_script, "script_change_player_relation_with_center", "$current_town", 2),
      (call_script, "script_change_troop_renown", 0, 3),
      (call_script, "script_end_quest", qst_troublesome_bandits),
      (assign, reg5, ":gold_reward"),
    (try_end),
  ]],

  # dlga_mayor_begin:merchant_ask_for_debts
  [anyone, "mayor_begin", [
    (ge, "$debt_to_merchants_guild", 50),
  ], "According to my accounts, you owe the merchants guild {reg1} denars. I'd better collect that now.", "merchant_ask_for_debts", [
    (assign, reg1, "$debt_to_merchants_guild"),
  ]],

  # dlga_merchant_ask_for_debts:merchant_debts_paid
  [anyone|plyr, "merchant_ask_for_debts", [
    (store_troop_gold, reg5, trp_player),
    (ge, reg5, "$debt_to_merchants_guild"),
  ], "Alright. I'll pay my debt to you.", "merchant_debts_paid", [
    (troop_remove_gold, trp_player, "$debt_to_merchants_guild"),
    (assign, "$debt_to_merchants_guild", 0),
  ]],

  # dlga_merchant_debts_paid:mayor_pretalk
  [anyone, "merchant_debts_paid", [
  ], "Excellent. I'll let my fellow merchants know that you are clear of any debts.", "mayor_pretalk", [
  ]],

  # dlga_merchant_ask_for_debts:merchant_debts_not_paid
  [anyone|plyr, "merchant_ask_for_debts", [
  ], "I'm afraid I can't pay that sum now.", "merchant_debts_not_paid", [
  ]],

  # dlga_merchant_debts_not_paid:close_window
  [anyone, "merchant_debts_not_paid", [
    (assign, reg1, "$debt_to_merchants_guild"),
  ], "In that case, I am afraid, I can't deal with you. Guild rules... Come back when you can pay the {reg1} denars. And know that we'll be charging an interest to your debt. So the sooner you pay it, the better.", "close_window", [
  ]],

  # dlga_mayor_begin:mayor_talk
  [anyone, "mayor_begin", [
  ], "What can I do for you?", "mayor_talk", [
  ]],

  # dlga_mayor_friendly_pretalk:mayor_talk
  [anyone, "mayor_friendly_pretalk", [
  ], "Now... What else may I do for you?", "mayor_talk", [
  ]],

  # dlga_mayor_pretalk:mayor_talk
  [anyone, "mayor_pretalk", [
  ], "Yes?", "mayor_talk", [
  ]],

  # dlga_mayor_talk:mayor_info_begin
  [anyone|plyr, "mayor_talk", [
  ], "Can you tell me about what you do?", "mayor_info_begin", [
  ]],

  # dlga_mayor_talk:merchant_quest_requested
  [anyone|plyr, "mayor_talk", [
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
    (neg|eq, "$merchant_quest_last_offerer", "$g_talk_troop"),
  ], "Do you happen to have a job for me?", "merchant_quest_requested", [
    (assign, "$merchant_quest_last_offerer", "$g_talk_troop"),
    (call_script, "script_get_random_quest", "$g_talk_troop"),
    (assign, "$random_merchant_quest_no", reg0),
    (assign, "$merchant_offered_quest", "$random_merchant_quest_no"),
  ]],

  # dlga_mayor_talk:merchant_quest_last_offered_job
  [anyone|plyr, "mayor_talk", [
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
    (eq, "$merchant_quest_last_offerer", "$g_talk_troop"),
    (ge, "$merchant_offered_quest", 0),
  ], "About that job you offered me...", "merchant_quest_last_offered_job", [
  ]],

  # dlga_mayor_talk:merchant_quest_about_job
  [anyone|plyr, "mayor_talk", [
    (store_partner_quest, reg2),
    (ge, reg2, 0),
  ], "About the job you gave me...", "merchant_quest_about_job", [
  ]],

  # dlga_mayor_talk:close_window
  [anyone|plyr, "mayor_talk", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_mayor_info_begin:mayor_info_talk
  [anyone, "mayor_info_begin", [
    (str_store_party_name, s9, "$current_town"),
  ], "I am the guildmaster of {s9}. You can say I am the leader of the good people of {s9}. I can help you find a job if you are looking for some honest work.", "mayor_info_talk", [
    (assign, "$mayor_info_lord_told", 0),
  ]],

  # dlga_mayor_info_talk:mayor_info_lord
  [anyone|plyr, "mayor_info_talk", [
    (eq, "$mayor_info_lord_told", 0),
  ], "Who rules this town?", "mayor_info_lord", [
  ]],

  # dlga_mayor_info_lord:mayor_info_talk
  [anyone, "mayor_info_lord", [
    (party_get_slot, ":lord", "$current_town", slot_town_lord),
    (str_store_troop_name, s10, ":lord"),
  ], "Our town's lord and protector is {s10}. He owns the castle and sometimes resides there, and collects taxes from the town. However we regulate ourselves in most of the matters that concern ourselves. As the town's guildmaster I have the authority to decide those things.", "mayor_info_talk", [
    (assign, "$mayor_info_lord_told", 1),
  ]],

  # dlga_mayor_info_talk:mayor_pretalk
  [anyone|plyr, "mayor_info_talk", [
  ], "That's all I need to know. Thanks.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_about_job:merchant_quest_about_job_2
  [anyone, "merchant_quest_about_job", [
  ], "What about it?", "merchant_quest_about_job_2", [
  ]],

  # dlga_merchant_quest_about_job_2:merchant_quest_what_if_fail
  [anyone|plyr, "merchant_quest_about_job_2", [
  ], "What if I can't finish it?", "merchant_quest_what_if_fail", [
  ]],

  # dlga_merchant_quest_about_job_2:merchant_quest_about_job_working
  [anyone|plyr, "merchant_quest_about_job_2", [
  ], "Well, I'm still working on it.", "merchant_quest_about_job_working", [
  ]],

  # dlga_merchant_quest_about_job_working:mayor_pretalk
  [anyone, "merchant_quest_about_job_working", [
  ], "Good. I'm sure you will handle it.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_last_offered_job:merchant_quest_brief
  [anyone, "merchant_quest_last_offered_job", [
  ], "Eh, you want to reconsider that. Good...", "merchant_quest_brief", [
    (assign, "$random_merchant_quest_no", "$merchant_offered_quest"),
  ]],

  # dlga_merchant_quest_what_if_fail:mayor_pretalk
  [anyone, "merchant_quest_what_if_fail", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 28),
  ], "I hope you don't fail. In that case, I'll have to ask for the price of the cargo you were carrying.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_what_if_fail:mayor_pretalk.1
  [anyone, "merchant_quest_what_if_fail", [
  ], "Well, just do your best to finish it.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_taken:mayor_pretalk
  [anyone, "merchant_quest_taken", [
  ], "Excellent. I am counting on you then. Good luck.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_stall:mayor_pretalk
  [anyone, "merchant_quest_stall", [
  ], "Well, the job will be available for a few more days I guess. Tell me if you decide to take it.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 32),
  ], "Well, you look able enough. I think I might have something you could do.", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_brief:merchant_quest_looters_choice
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 32),
    (try_begin),
      (party_slot_eq, "$g_encountered_party", slot_party_type, spt_town),
      (str_store_string, s5, "@town"),
    (else_try),
      (party_slot_eq, "$g_encountered_party", slot_party_type, spt_village),
      (str_store_string, s5, "@village"),
    (try_end),
  ], "We've had some fighting near the {s5} lately, with all the chaos that comes with it, and that's led some of our less upstanding locals to try and make their fortune out of looting the shops and farms during the confusion. A lot of valuable goods were taken. I need somebody to teach those bastards a lesson. Sound like your kind of work?", "merchant_quest_looters_choice", [
  ]],

  # dlga_merchant_quest_looters_choice:merchant_quest_looters_brief
  [anyone|plyr, "merchant_quest_looters_choice", [
  ], "Aye, I'll do it.", "merchant_quest_looters_brief", [
  ]],

  # dlga_merchant_quest_looters_choice:merchant_quest_stall
  [anyone|plyr, "merchant_quest_looters_choice", [
  ], "I'm afraid I can't take the job at the moment.", "merchant_quest_stall", [
  ]],

  # dlga_merchant_quest_looters_brief:close_window
  [anyone, "merchant_quest_looters_brief", [
    (try_begin),
      (party_slot_eq, "$g_encountered_party", slot_party_type, spt_town),
      (str_store_string, s5, "@town"),
    (else_try),
      (party_slot_eq, "$g_encountered_party", slot_party_type, spt_village),
      (str_store_string, s5, "@village"),
    (try_end),
    (store_random_in_range, ":random_num_looters", 3, 7),
    (quest_set_slot, qst_deal_with_looters, slot_quest_target_amount, ":random_num_looters"),
    (try_for_range, ":unused", 0, ":random_num_looters"),
      (store_random_in_range, ":random_radius", 5, 14),
      (set_spawn_radius, ":random_radius"),
      (spawn_around_party, "$g_encountered_party", "pt_looters"),
      (party_set_flags, reg0, pf_quest_party, 1),
    (try_end),
    (str_store_troop_name_link, s9, "$g_talk_troop"),
    (str_store_party_name_link, s13, "$g_encountered_party"),
    (str_store_party_name, s4, "$g_encountered_party"),
    (setup_quest_text, qst_deal_with_looters),
    (str_store_string, s2, "@The Guildmaster of {s13} has asked you to deal with looters in the surrounding countryside."),
    (call_script, "script_start_quest", qst_deal_with_looters, "$g_talk_troop"),
    (assign, "$g_leave_encounter", 1),
  ], "Excellent! You'll find the looters roaming around the countryside, probably trying to rob more good people. Kill or capture the bastards, I don't care what you do with them. I'll pay you a bounty of 40 denars on every band of looters you destroy, until all the looters are dealt with.", "close_window", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief.1
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 28),
  ], "You're looking for a job? Actually I was looking for someone to deliver some {s4}. Perhaps you can do that...", "merchant_quest_brief", [
    (quest_get_slot, ":target_item", qst_deliver_wine, slot_quest_target_item),
    (str_store_item_name, s4, ":target_item"),
  ]],

  # dlga_merchant_quest_brief:merchant_quest_brief_deliver_wine
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 28),
  ], "I have a cargo of {s6} that needs to be delivered to the tavern in {s4}. If you can take {reg5} units of {s6} to {s4} in 7 days, you may earn {reg8} denars. What do you say?", "merchant_quest_brief_deliver_wine", [
    (quest_get_slot, reg5, qst_deliver_wine, slot_quest_target_amount),
    (quest_get_slot, reg8, qst_deliver_wine, slot_quest_gold_reward),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (quest_get_slot, ":quest_target_center", qst_deliver_wine, slot_quest_target_center),
    (str_store_troop_name, s9, "$g_talk_troop"),
    (str_store_party_name_link, s3, "$g_encountered_party"),
    (str_store_party_name_link, s4, ":quest_target_center"),
    (str_store_item_name, s6, ":quest_target_item"),
    (setup_quest_text, qst_deliver_wine),
    (str_store_string, s2, "@{s9} of {s3} asked you to deliver {reg5} units of {s6} to the tavern in {s4} in 7 days."),
  ]],

  # dlga_merchant_quest_brief_deliver_wine:merchant_quest_taken
  [anyone|plyr, "merchant_quest_brief_deliver_wine", [
    (store_free_inventory_capacity, ":free_cap"),
    (quest_get_slot, ":target_amount", qst_deliver_wine, slot_quest_target_amount),
    (ge, ":free_cap", ":target_amount"),
  ], "Alright. I will make the delivery.", "merchant_quest_taken", [
    (quest_get_slot, ":quest_target_amount", qst_deliver_wine, slot_quest_target_amount),
    (quest_get_slot, ":quest_target_item", qst_deliver_wine, slot_quest_target_item),
    (troop_add_items, trp_player, ":quest_target_item", ":quest_target_amount"),
    (call_script, "script_start_quest", qst_deliver_wine, "$g_talk_troop"),
  ]],

  # dlga_merchant_quest_brief_deliver_wine:merchant_quest_stall
  [anyone|plyr, "merchant_quest_brief_deliver_wine", [
  ], "I am afraid I can't carry all that cargo now.", "merchant_quest_stall", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief.2
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 27),
  ], "You're looking for a job? Actually I was looking for someone to escort a caravan. Perhaps you can do that...", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_brief:escort_merchant_caravan_quest_brief
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 27),
  ], "I am going to send a caravan of goods to {s8}. However with all those bandits and deserters on the roads, I don't want to send them out without an escort. If you can lead that caravan to {s8} in 15 days, you will earn {reg8} denars. Of course your party needs to be at least {reg4} strong to offer them any protection.", "escort_merchant_caravan_quest_brief", [
    (quest_get_slot, reg8, qst_escort_merchant_caravan, slot_quest_gold_reward),
    (quest_get_slot, reg4, qst_escort_merchant_caravan, slot_quest_target_amount),
    (quest_get_slot, ":quest_target_center", qst_escort_merchant_caravan, slot_quest_target_center),
    (str_store_party_name, s8, ":quest_target_center"),
  ]],

  # dlga_escort_merchant_caravan_quest_brief:merchant_quest_taken
  [anyone|plyr, "escort_merchant_caravan_quest_brief", [
    (store_party_size_wo_prisoners, ":party_size", p_main_party),
    (quest_get_slot, ":target_amount", qst_escort_merchant_caravan, slot_quest_target_amount),
    (ge, ":party_size", ":target_amount"),
  ], "Alright. I will escort the caravan.", "merchant_quest_taken", [
    (quest_get_slot, ":quest_target_center", qst_escort_merchant_caravan, slot_quest_target_center),
    (set_spawn_radius, 1),
    (spawn_around_party, "$g_encountered_party", "pt_merchant_caravan"),
    (assign, ":quest_target_party", reg0),
    (party_set_ai_behavior, ":quest_target_party", ai_bhvr_track_party),
    (party_set_ai_object, ":quest_target_party", p_main_party),
    (party_set_flags, ":quest_target_party", pf_default_behavior, 0),
    (quest_set_slot, qst_escort_merchant_caravan, slot_quest_target_party, ":quest_target_party"),
    (quest_set_slot, qst_escort_merchant_caravan, slot_quest_current_state, 0),
    (str_store_party_name_link, s8, ":quest_target_center"),
    (setup_quest_text, qst_escort_merchant_caravan),
    (str_store_string, s2, "@Escort the merchant caravan to the town of {s8}."),
    (call_script, "script_start_quest", qst_escort_merchant_caravan, "$g_talk_troop"),
  ]],

  # dlga_escort_merchant_caravan_quest_brief:merchant_quest_stall
  [anyone|plyr, "escort_merchant_caravan_quest_brief", [
    (store_party_size_wo_prisoners, ":party_size", p_main_party),
    (quest_get_slot, ":target_amount", qst_escort_merchant_caravan, slot_quest_target_amount),
    (neg|ge, ":party_size", ":target_amount"),
  ], "I am afraid I don't have that many soldiers with me.", "merchant_quest_stall", [
  ]],

  # dlga_escort_merchant_caravan_quest_brief:merchant_quest_stall.1
  [anyone|plyr, "escort_merchant_caravan_quest_brief", [
    (store_party_size_wo_prisoners, ":party_size", p_main_party),
    (quest_get_slot, ":target_amount", qst_escort_merchant_caravan, slot_quest_target_amount),
    (ge, ":party_size", ":target_amount"),
  ], "Sorry. I can't do that right now", "merchant_quest_stall", [
  ]],

  # dlga_start:close_window.85
  [pt_merchant_caravan|party_tpl, "start", [
    (quest_get_slot, ":target_party", qst_escort_merchant_caravan, slot_quest_target_party),
    (eq, "$g_encountered_party", ":target_party"),
    (quest_slot_eq, qst_escort_merchant_caravan, slot_quest_current_state, 2),
  ], "We can cover the rest of the way ourselves. Thanks.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:close_window.86
  [pt_merchant_caravan|party_tpl, "start", [
    (quest_get_slot, ":target_party", qst_escort_merchant_caravan, slot_quest_target_party),
    (eq, "$g_encountered_party", ":target_party"),
    (quest_get_slot, ":target_center", qst_escort_merchant_caravan, slot_quest_target_center),
    (store_distance_to_party_from_party, ":distance", ":target_center", ":target_party"),
    (neg|ge, ":distance", 4),
    (quest_slot_eq, qst_escort_merchant_caravan, slot_quest_current_state, 1),
  ], "Well, we have almost reached {s21}. We can cover the rest of the way ourselves. Here's your pay... {reg14} denars. Thanks for escorting us. Good luck.", "close_window", [
    (quest_get_slot, ":target_party", qst_escort_merchant_caravan, slot_quest_target_party),
    (quest_get_slot, ":target_center", qst_escort_merchant_caravan, slot_quest_target_center),
    (quest_get_slot, ":giver_center", qst_escort_merchant_caravan, slot_quest_giver_center),
    (quest_get_slot, ":gold_reward", qst_escort_merchant_caravan, slot_quest_gold_reward),
    (party_set_ai_behavior, ":target_party", ai_bhvr_travel_to_party),
    (party_set_ai_object, ":target_party", ":target_center"),
    (party_set_flags, ":target_party", pf_default_behavior, 0),
    (str_store_party_name, s21, ":target_center"),
    (call_script, "script_change_player_relation_with_center", ":giver_center", 1),
    (call_script, "script_end_quest", qst_escort_merchant_caravan),
    (quest_set_slot, qst_escort_merchant_caravan, slot_quest_current_state, 2),
    (call_script, "script_troop_add_gold", 0, ":gold_reward"),
    (assign, ":tmp_val", ":gold_reward"),
    (val_mul, ":tmp_val", 5),
    (val_add, ":tmp_val", 100),
    (add_xp_as_reward, ":tmp_val"),
    (call_script, "script_change_troop_renown", 0, 2),
    (assign, reg14, ":gold_reward"),
    (try_begin),
      (this_or_next|eq, "$background_answer_3", cb3_eunuch),
      (eq, "$background_answer_3", cb3_courtesan),
      (call_script, "script_troop_add_gold", 0, ":gold_reward"),
      (assign, ":tmp_val", ":gold_reward"),
      (val_mul, ":tmp_val", 5),
      (val_add, ":tmp_val", 100),
      (add_xp_as_reward, ":tmp_val"),
      (call_script, "script_change_troop_renown", 0, 2),
      (assign, reg14, ":gold_reward"),
    (try_end),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:merchant_caravan_intro_1
  [pt_merchant_caravan|party_tpl, "start", [
    (quest_get_slot, ":target_party", qst_escort_merchant_caravan, slot_quest_target_party),
    (eq, "$g_encountered_party", ":target_party"),
    (quest_slot_eq, qst_escort_merchant_caravan, slot_quest_current_state, 0),
  ], "Greetings. You must be our escort, right?", "merchant_caravan_intro_1", [
    (quest_set_slot, qst_escort_merchant_caravan, slot_quest_current_state, 1),
  ]],

  # dlga_merchant_caravan_intro_1:merchant_caravan_intro_2
  [anyone|plyr, "merchant_caravan_intro_1", [
  ], "Yes. My name is {playername}. I will lead you to {s1}.", "merchant_caravan_intro_2", [
    (quest_get_slot, ":target_center", qst_escort_merchant_caravan, slot_quest_target_center),
    (str_store_party_name, s1, ":target_center"),
  ]],

  # dlga_merchant_caravan_intro_2:escort_merchant_caravan_talk
  [anyone, "merchant_caravan_intro_2", [
  ], "Well, It is good to know we won't travel alone. What do you want us to do now?", "escort_merchant_caravan_talk", [
  ]],

  # dlga_start:escort_merchant_caravan_talk
  [pt_merchant_caravan|party_tpl, "start", [
    (quest_get_slot, ":target_party", qst_escort_merchant_caravan, slot_quest_target_party),
    (eq, "$g_encountered_party", ":target_party"),
  ], "Eh. We've made it this far... What do you want us to do?", "escort_merchant_caravan_talk", [
  ]],

  # dlga_escort_merchant_caravan_talk:merchant_caravan_follow_lead
  [anyone|plyr, "escort_merchant_caravan_talk", [
  ], "You follow my lead. I'll take you through a safe route.", "merchant_caravan_follow_lead", [
  ]],

  # dlga_merchant_caravan_follow_lead:close_window
  [anyone, "merchant_caravan_follow_lead", [
  ], "Alright. We'll be right behind you.", "close_window", [
    (assign, "$escort_merchant_caravan_mode", 0),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_escort_merchant_caravan_talk:merchant_caravan_stay_here
  [anyone|plyr, "escort_merchant_caravan_talk", [
  ], "You stay here for a while. I'll go ahead and check the road.", "merchant_caravan_stay_here", [
  ]],

  # dlga_merchant_caravan_stay_here:close_window
  [anyone, "merchant_caravan_stay_here", [
  ], "Alright. We'll be waiting here for you.", "close_window", [
    (assign, "$escort_merchant_caravan_mode", 1),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief.3
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 29),
  ], "Actually, I was looking for an able adventurer like you. There's this group of particularly troublesome bandits. They have infested the vicinity of our town and are preying on my caravans. They have avoided all the soldiers and the militias up to now. If someone doesn't stop them soon, I am going to be ruined...", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_brief:troublesome_bandits_quest_brief
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 29),
  ], "I will pay you {reg8} denars if you hunt down those troublesome bandits. It's dangerous work. But I believe that you are the {man/one} for it. What do you say?", "troublesome_bandits_quest_brief", [
    (quest_get_slot, reg8, qst_troublesome_bandits, slot_quest_gold_reward),
  ]],

  # dlga_troublesome_bandits_quest_brief:merchant_quest_taken_bandits
  [anyone|plyr, "troublesome_bandits_quest_brief", [
  ], "Alright. I will hunt down those bandits.", "merchant_quest_taken_bandits", [
    (set_spawn_radius, 7),
    (quest_get_slot, ":quest_giver_center", qst_troublesome_bandits, slot_quest_giver_center),
    (spawn_around_party, ":quest_giver_center", "pt_troublesome_bandits"),
    (quest_set_slot, qst_troublesome_bandits, slot_quest_target_party, reg0),
    (store_num_parties_destroyed, "$qst_troublesome_bandits_eliminated", pt_troublesome_bandits),
    (store_num_parties_destroyed_by_player, "$qst_troublesome_bandits_eliminated_by_player", pt_troublesome_bandits),
    (str_store_troop_name, s9, "$g_talk_troop"),
    (str_store_party_name_link, s4, "$g_encountered_party"),
    (setup_quest_text, qst_troublesome_bandits),
    (str_store_string, s2, "@Merchant {s9} of {s4} asked you to hunt down the troublesome bandits in the vicinity of the town."),
    (call_script, "script_start_quest", qst_troublesome_bandits, "$g_talk_troop"),
  ]],

  # dlga_merchant_quest_taken_bandits:close_window
  [anyone, "merchant_quest_taken_bandits", [
  ], "You will? I am so happy to hear that. Good luck to you.", "close_window", [
  ]],

  # dlga_troublesome_bandits_quest_brief:merchant_quest_stall
  [anyone|plyr, "troublesome_bandits_quest_brief", [
  ], "Sorry. I don't have time for this right now.", "merchant_quest_stall", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief.4
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 30),
  ], "Actually, I was looking for a reliable {man/helper} that can undertake an important mission. A group of bandits have kidnapped the daughter of a friend of mine and are holding her for ransom. My friend is ready to pay them, but we still need someone to take the money to those rascals and bring the girl back to safety.", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_brief:kidnapped_girl_quest_brief
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 30),
  ], "The amount the bandits ask as ransom is {reg12} denars. I will give you that money once you accept to take the quest. You have 15 days to take the money to the bandits who will be waiting near the village of {s4}. Those bastards said that they are going to kill the poor girl if they don't get the money by that time. You will get your pay of {reg8} denars when you bring the girl safely back here.", "kidnapped_girl_quest_brief", [
    (quest_get_slot, ":quest_target_center", qst_kidnapped_girl, slot_quest_target_center),
    (str_store_party_name, s4, ":quest_target_center"),
    (quest_get_slot, reg8, qst_kidnapped_girl, slot_quest_gold_reward),
    (quest_get_slot, reg12, qst_kidnapped_girl, slot_quest_target_amount),
  ]],

  # dlga_kidnapped_girl_quest_brief:kidnapped_girl_quest_taken
  [anyone|plyr, "kidnapped_girl_quest_brief", [
  ], "Alright. I will take the ransom money to the bandits and bring back the girl.", "kidnapped_girl_quest_taken", [
    (set_spawn_radius, 4),
    (quest_get_slot, ":quest_target_center", qst_kidnapped_girl, slot_quest_target_center),
    (quest_get_slot, ":quest_target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (spawn_around_party, ":quest_target_center", "pt_bandits_awaiting_ransom"),
    (assign, ":quest_target_party", reg0),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_target_party, ":quest_target_party"),
    (party_set_ai_behavior, ":quest_target_party", ai_bhvr_hold),
    (party_set_ai_object, ":quest_target_party", p_main_party),
    (party_set_flags, ":quest_target_party", pf_default_behavior, 0),
    (call_script, "script_troop_add_gold", 0, ":quest_target_amount"),
    (assign, reg12, ":quest_target_amount"),
    (str_store_troop_name, s1, "$g_talk_troop"),
    (str_store_party_name_link, s4, "$g_encountered_party"),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (setup_quest_text, qst_kidnapped_girl),
    (str_store_string, s2, "@Guildmaster of {s4} gave you {reg12} denars to pay the ransom of a girl kidnapped by bandits. You are to meet the bandits near {s3} and pay them the ransom fee. After that you are to bring the girl back to {s4}."),
    (call_script, "script_start_quest", qst_kidnapped_girl, "$g_talk_troop"),
  ]],

  # dlga_kidnapped_girl_quest_taken:close_window
  [anyone, "kidnapped_girl_quest_taken", [
  ], "Good. I knew we could trust you at this. Here is the ransom money, {reg12} denars. Count it before taking it. And please, don't attempt to do anything rash. Keep in mind that the girl's well being is more important than anything else...", "close_window", [
  ]],

  # dlga_kidnapped_girl_quest_brief:merchant_quest_stall
  [anyone|plyr, "kidnapped_girl_quest_brief", [
  ], "Sorry. I don't have time for this right now.", "merchant_quest_stall", [
  ]],

  # dlga_start:close_window.87
  [trp_kidnapped_girl, "start", [
    (eq, "$talk_context", tc_entering_center_quest_talk),
  ], "Thank you so much for bringing me back!  I can't wait to see my family. Good-bye.", "close_window", [
    (remove_member_from_party, trp_kidnapped_girl),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 4),
  ]],

  # dlga_kidnapped_girl_liberated_map:kidnapped_girl_liberated_map_2a
  [trp_kidnapped_girl|plyr, "kidnapped_girl_liberated_map", [
  ], "Yes. Come with me. We are going home.", "kidnapped_girl_liberated_map_2a", [
  ]],

  # dlga_kidnapped_girl_liberated_map_2a:close_window
  [trp_kidnapped_girl, "kidnapped_girl_liberated_map_2a", [
    (neg|party_can_join),
  ], "Unfortunately. You do not have room in your party for me.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_kidnapped_girl_liberated_map_2a:close_window.1
  [trp_kidnapped_girl, "kidnapped_girl_liberated_map_2a", [
  ], "Oh really? Thank you so much!", "close_window", [
    (party_join),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 3),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_kidnapped_girl_liberated_map:kidnapped_girl_liberated_map_2b
  [trp_kidnapped_girl|plyr, "kidnapped_girl_liberated_map", [
  ], "Wait here a while longer. I'll come back for you.", "kidnapped_girl_liberated_map_2b", [
  ]],

  # dlga_kidnapped_girl_liberated_map_2b:close_window
  [trp_kidnapped_girl, "kidnapped_girl_liberated_map_2b", [
  ], "Oh, please {sir/madam}, do not leave me here all alone!", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:kidnapped_girl_liberated_map
  [trp_kidnapped_girl, "start", [
  ], "Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?", "kidnapped_girl_liberated_map", [
  ]],

  # dlga_kidnapped_girl_liberated_battle:kidnapped_girl_liberated_battle_2a
  [trp_kidnapped_girl|plyr, "kidnapped_girl_liberated_battle", [
  ], "Yes. Come with me. We are going home.", "kidnapped_girl_liberated_battle_2a", [
  ]],

  # dlga_kidnapped_girl_liberated_battle_2a:kidnapped_girl_liberated_battle_2b
  [trp_kidnapped_girl, "kidnapped_girl_liberated_battle_2a", [
    (neg|hero_can_join, p_main_party),
  ], "Unfortunately. You do not have room in your party for me.", "kidnapped_girl_liberated_battle_2b", [
  ]],

  # dlga_kidnapped_girl_liberated_battle_2a:close_window
  [trp_kidnapped_girl, "kidnapped_girl_liberated_battle_2a", [
  ], "Oh really? Thank you so much!", "close_window", [
    (party_add_members, "p_main_party", "trp_kidnapped_girl", 1),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 3),
  ]],

  # dlga_kidnapped_girl_liberated_battle:kidnapped_girl_liberated_battle_2b
  [trp_kidnapped_girl|plyr, "kidnapped_girl_liberated_battle", [
  ], "Wait here a while longer. I'll come back for you.", "kidnapped_girl_liberated_battle_2b", [
  ]],

  # dlga_kidnapped_girl_liberated_battle_2b:close_window
  [trp_kidnapped_girl, "kidnapped_girl_liberated_battle_2b", [
  ], "Oh, please {sir/madam}, do not leave me here all alone!", "close_window", [
    (add_companion_party, 270),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:kidnapped_girl_liberated_map.1
  [trp_kidnapped_girl, "start", [
  ], "Can I come with you now?", "kidnapped_girl_liberated_map", [
  ]],

  # dlga_start:bandits_awaiting_ransom_intro_1
  [pt_bandits_awaiting_ransom|party_tpl, "start", [
    (quest_slot_eq, qst_kidnapped_girl, slot_quest_current_state, 0),
  ], "Are you the one that brought the ransom? Quick, give us the money now.", "bandits_awaiting_ransom_intro_1", [
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 1),
  ]],

  # dlga_start:bandits_awaiting_ransom_intro_1.1
  [pt_bandits_awaiting_ransom|party_tpl, "start", [
    (quest_slot_eq, qst_kidnapped_girl, slot_quest_current_state, 1),
  ], "You came back? Quick, give us the money now.", "bandits_awaiting_ransom_intro_1", [
  ]],

  # dlga_bandits_awaiting_ransom_intro_1:bandits_awaiting_ransom_pay
  [pt_bandits_awaiting_ransom|plyr|party_tpl, "bandits_awaiting_ransom_intro_1", [
    (store_troop_gold, ":gold"),
    (quest_get_slot, ":target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (ge, ":gold", ":target_amount"),
  ], "Here, take the money. Just set the girl free.", "bandits_awaiting_ransom_pay", [
  ]],

  # dlga_bandits_awaiting_ransom_pay:close_window
  [pt_bandits_awaiting_ransom|party_tpl, "bandits_awaiting_ransom_pay", [
  ], "Heh. You've brought the money all right. You can take the girl now. It was a pleasure doing business with you...", "close_window", [
    (quest_get_slot, ":quest_target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (quest_get_slot, ":quest_target_party", qst_kidnapped_girl, slot_quest_target_party),
    (quest_get_slot, ":quest_target_center", qst_kidnapped_girl, slot_quest_target_center),
    (troop_remove_gold, trp_player, ":quest_target_amount"),
    (remove_member_from_party, trp_kidnapped_girl, ":quest_target_party"),
    (set_spawn_radius, 1),
    (spawn_around_party, ":quest_target_party", "pt_kidnapped_girl"),
    (assign, ":girl_party", reg0),
    (party_set_ai_behavior, ":girl_party", ai_bhvr_hold),
    (party_set_flags, ":girl_party", pf_default_behavior, 0),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 2),
    (party_set_ai_behavior, ":quest_target_party", ai_bhvr_travel_to_party),
    (party_set_ai_object, ":quest_target_party", ":quest_target_center"),
    (party_set_flags, ":quest_target_party", pf_default_behavior, 0),
    (add_gold_to_party, ":quest_target_amount", ":quest_target_party"),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_bandits_awaiting_ransom_intro_1:bandits_awaiting_ransom_b
  [anyone|plyr, "bandits_awaiting_ransom_intro_1", [
  ], "No way! You release the girl first.", "bandits_awaiting_ransom_b", [
  ]],

  # dlga_bandits_awaiting_ransom_b:bandits_awaiting_ransom_b2
  [anyone, "bandits_awaiting_ransom_b", [
  ], "You fool! Stop playing games and give us the money! ", "bandits_awaiting_ransom_b2", [
  ]],

  # dlga_bandits_awaiting_ransom_b2:bandits_awaiting_ransom_pay
  [anyone|plyr, "bandits_awaiting_ransom_b2", [
    (store_troop_gold, ":gold"),
    (quest_get_slot, ":target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (ge, ":gold", ":target_amount"),
  ], "All right. Here's your money. Let the girl go now.", "bandits_awaiting_ransom_pay", [
  ]],

  # dlga_bandits_awaiting_ransom_b2:bandits_awaiting_ransom_no_money
  [anyone|plyr, "bandits_awaiting_ransom_b2", [
  ], "I had left the money in a safe place. Let me go fetch it.", "bandits_awaiting_ransom_no_money", [
  ]],

  # dlga_bandits_awaiting_ransom_no_money:close_window
  [anyone, "bandits_awaiting_ransom_no_money", [
  ], "Are you testing our patience or something?  Go and bring that money here quickly.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_bandits_awaiting_ransom_b2:bandits_awaiting_ransom_fight
  [anyone|plyr, "bandits_awaiting_ransom_b2", [
  ], "I have no intention to pay you anything. I demand that you release the girl now!", "bandits_awaiting_ransom_fight", [
  ]],

  # dlga_bandits_awaiting_ransom_fight:close_window
  [anyone, "bandits_awaiting_ransom_fight", [
  ], "You won't be demanding anything when you're dead.", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:bandits_awaiting_remeet
  [pt_bandits_awaiting_ransom|party_tpl, "start", [
    (quest_slot_ge, qst_kidnapped_girl, slot_quest_current_state, 2),
  ], "What's it? You have given us the money. We have no more business.", "bandits_awaiting_remeet", [
  ]],

  # dlga_bandits_awaiting_remeet:close_window
  [anyone|plyr, "bandits_awaiting_remeet", [
  ], "Sorry to bother you. I'll be on my way now.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_bandits_awaiting_remeet:bandits_awaiting_remeet_2
  [anyone|plyr, "bandits_awaiting_remeet", [
  ], "We have one more business. You'll give the money back to me.", "bandits_awaiting_remeet_2", [
  ]],

  # dlga_bandits_awaiting_remeet_2:close_window
  [anyone, "bandits_awaiting_remeet_2", [
  ], "Oh, that business! Of course. Let us get down to it.", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:kidnapped_girl_encounter_1
  [pt_kidnapped_girl|party_tpl, "start", [
  ], "Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?", "kidnapped_girl_encounter_1", [
  ]],

  # dlga_kidnapped_girl_encounter_1:kidnapped_girl_join
  [anyone|plyr, "kidnapped_girl_encounter_1", [
  ], "Yes. Come with me. I'll take you home.", "kidnapped_girl_join", [
  ]],

  # dlga_kidnapped_girl_join:close_window
  [anyone, "kidnapped_girl_join", [
    (neg|party_can_join),
  ], "Unfortunately. You do not have room in your party for me.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_kidnapped_girl_join:close_window.1
  [anyone, "kidnapped_girl_join", [
  ], "Oh, thank you so much!", "close_window", [
    (party_join),
    (quest_set_slot, qst_kidnapped_girl, slot_quest_current_state, 3),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_kidnapped_girl_encounter_1:kidnapped_girl_wait
  [anyone|plyr, "kidnapped_girl_encounter_1", [
  ], "Wait here a while longer. I'll come back for you.", "kidnapped_girl_wait", [
  ]],

  # dlga_kidnapped_girl_wait:close_window
  [anyone, "kidnapped_girl_wait", [
  ], "Oh, please {sir/madam}, do not leave me here all alone!", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_merchant_quest_about_job_2:lost_kidnapped_girl
  [anyone|plyr, "merchant_quest_about_job_2", [
    (store_partner_quest, ":partner_quest"),
    (eq, ":partner_quest", 30),
    (quest_slot_eq, qst_kidnapped_girl, slot_quest_current_state, 3),
    (neg|main_party_has_troop, trp_kidnapped_girl),
  ], "Unfortunately I lost the girl on the way here...", "lost_kidnapped_girl", [
  ]],

  # dlga_lost_kidnapped_girl:lost_kidnapped_girl_2
  [anyone, "lost_kidnapped_girl", [
  ], "Oh no! How am I going to tell this to my friend?", "lost_kidnapped_girl_2", [
  ]],

  # dlga_lost_kidnapped_girl_2:lost_kidnapped_girl_3
  [anyone|plyr, "lost_kidnapped_girl_2", [
  ], "I'm sorry. I could do nothing about it.", "lost_kidnapped_girl_3", [
  ]],

  # dlga_lost_kidnapped_girl_3:lost_kidnapped_girl_4
  [anyone, "lost_kidnapped_girl_3", [
  ], "You let me down {playername}. I had trusted you. I will let people know of your incompetence at this task. Also, I want back that {reg8} denars I gave you as the ransom fee.", "lost_kidnapped_girl_4", [
    (quest_get_slot, reg8, qst_kidnapped_girl, slot_quest_target_amount),
    (try_for_parties, ":cur_party"),
      (party_count_members_of_type, ":num_members", ":cur_party", trp_kidnapped_girl),
      (gt, ":num_members", 0),
      (party_remove_members, ":cur_party", 270, 1),
      (party_remove_prisoners, ":cur_party", 270, 1),
    (try_end),
    (call_script, "script_end_quest", qst_kidnapped_girl),
    (call_script, "script_change_troop_renown", 0, -5),
  ]],

  # dlga_lost_kidnapped_girl_4:merchant_quest_about_job_5a
  [anyone|plyr, "lost_kidnapped_girl_4", [
    (store_troop_gold, ":gold"),
    (quest_get_slot, ":target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (ge, ":gold", ":target_amount"),
  ], "Of course. Here you are...", "merchant_quest_about_job_5a", [
    (quest_get_slot, ":target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (troop_remove_gold, trp_player, ":target_amount"),
  ]],

  # dlga_merchant_quest_about_job_5a:close_window
  [anyone, "merchant_quest_about_job_5a", [
  ], "At least you have the decency to return the money.", "close_window", [
  ]],

  # dlga_lost_kidnapped_girl_4:merchant_quest_about_job_5b
  [anyone|plyr, "lost_kidnapped_girl_4", [
  ], "Sorry. I don't have that amount with me.", "merchant_quest_about_job_5b", [
  ]],

  # dlga_merchant_quest_about_job_5b:close_window
  [anyone, "merchant_quest_about_job_5b", [
  ], "Do you expect me to believe that? You are going to pay that ransom fee back! Go and bring the money now!", "close_window", [
    (quest_get_slot, ":target_amount", qst_kidnapped_girl, slot_quest_target_amount),
    (val_add, "$debt_to_merchants_guild", ":target_amount"),
  ]],

  # dlga_merchant_quest_requested:merchant_quest_persuade_peace_1
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 31),
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (str_store_troop_name_link, s12, ":quest_object_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_faction_name_link, s14, ":quest_target_faction"),
    (str_store_faction_name_link, s15, "$g_encountered_party_faction"),
  ], "This war between {s15} and {s14} has brought our town to the verge of ruin. Our caravans get raided before they can reach their destination. Our merchants are afraid to leave the safety of the town walls. And as if those aren't enough, the taxes to maintain the war take away the last bits of our savings. If peace does not come soon, we can not hold on for much longer.", "merchant_quest_persuade_peace_1", [
  ]],

  # dlga_merchant_quest_persuade_peace_1:merchant_quest_brief
  [anyone|plyr, "merchant_quest_persuade_peace_1", [
  ], "You are right. But who can stop this madness called war?", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_persuade_peace_1:merchant_quest_persuade_peace_reject
  [anyone|plyr, "merchant_quest_persuade_peace_1", [
  ], "It is your duty to help the nobles in their war effort. You shouldn't complain about it.", "merchant_quest_persuade_peace_reject", [
  ]],

  # dlga_merchant_quest_persuade_peace_reject:close_window
  [anyone, "merchant_quest_persuade_peace_reject", [
  ], "Hah. The nobles fight their wars for their greed and their dreams of glory. And it is poor honest folk like us who have to bear the real burden. But you obviously don't want to hear about that.", "close_window", [
  ]],

  # dlga_merchant_quest_brief:merchant_quest_persuade_peace_3
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 31),
  ], "There have been attempts to reconcile the two sides and reach a settlement. However, there are powerful lords on both sides whose interests lie in continuing the war. These men urge all others not to heed to the word of sensible men, but to keep fighting. While these leaders remain influential, no peace settlement can be reached.", "merchant_quest_persuade_peace_3", [
  ]],

  # dlga_merchant_quest_persuade_peace_3:merchant_quest_persuade_peace_4
  [anyone|plyr, "merchant_quest_persuade_peace_3", [
  ], "Who are these warmongers who block the way of peace?", "merchant_quest_persuade_peace_4", [
  ]],

  # dlga_merchant_quest_persuade_peace_3:merchant_quest_persuade_peace_4.1
  [anyone|plyr, "merchant_quest_persuade_peace_3", [
  ], "Who are these lords you speak of?", "merchant_quest_persuade_peace_4", [
  ]],

  # dlga_merchant_quest_persuade_peace_4:merchant_quest_persuade_peace_5
  [anyone, "merchant_quest_persuade_peace_4", [
  ], "They are {s12} from {s15} and {s13} from {s14}. Until they change their mind or lose their influence, there will be no chance of having peace between the two sides.", "merchant_quest_persuade_peace_5", [
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (str_store_troop_name_link, s12, ":quest_object_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_faction_name_link, s14, ":quest_target_faction"),
    (str_store_faction_name_link, s15, "$g_encountered_party_faction"),
  ]],

  # dlga_merchant_quest_persuade_peace_5:merchant_quest_persuade_peace_6
  [anyone|plyr, "merchant_quest_persuade_peace_5", [
  ], "What can be done about this?", "merchant_quest_persuade_peace_6", [
  ]],

  # dlga_merchant_quest_persuade_peace_5:merchant_quest_persuade_peace_6.1
  [anyone|plyr, "merchant_quest_persuade_peace_5", [
  ], "Alas, it seems nothing can be done about it.", "merchant_quest_persuade_peace_6", [
  ]],

  # dlga_merchant_quest_persuade_peace_6:merchant_quest_persuade_peace_7
  [anyone, "merchant_quest_persuade_peace_6", [
  ], "There is a way to resolve the issue. A particularly determined person can perhaps persuade one or both of these lords to accept making peace. And even if that fails, it can be possible to see that these lords are defeated by force and taken prisoner. If they are captive, they will lose their influence and they can no longer oppose a settlement... What do you think? Can you do it?", "merchant_quest_persuade_peace_7", [
  ]],

  # dlga_merchant_quest_persuade_peace_7:merchant_quest_persuade_peace_8
  [anyone|plyr, "merchant_quest_persuade_peace_7", [
  ], "It seems difficult. But I will try.", "merchant_quest_persuade_peace_8", [
  ]],

  # dlga_merchant_quest_persuade_peace_7:merchant_quest_persuade_peace_8.1
  [anyone|plyr, "merchant_quest_persuade_peace_7", [
  ], "If the price is right, I may.", "merchant_quest_persuade_peace_8", [
  ]],

  # dlga_merchant_quest_persuade_peace_7:merchant_quest_persuade_peace_8.2
  [anyone|plyr, "merchant_quest_persuade_peace_7", [
  ], "Forget it. This is not my problem.", "merchant_quest_persuade_peace_8", [
  ]],

  # dlga_merchant_quest_persuade_peace_8:merchant_quest_persuade_peace_9
  [anyone, "merchant_quest_persuade_peace_8", [
  ], "Most of the merchants in the town will gladly open up their purses to support such a plan. I think we can collect {reg12} denars between ourselves. We will be happy to reward you with that sum, if you can work this out. Convince {s12} and {s13} to accept a peace settlement, and if either of them proves too stubborn, make sure he falls captive and can not be ransomed until a peace deal is settled.", "merchant_quest_persuade_peace_9", [
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (str_store_troop_name_link, s12, ":quest_object_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (quest_get_slot, ":quest_reward", qst_persuade_lords_to_make_peace, slot_quest_gold_reward),
    (assign, reg12, ":quest_reward"),
  ]],

  # dlga_merchant_quest_persuade_peace_9:merchant_quest_persuade_peace_10
  [anyone|plyr, "merchant_quest_persuade_peace_9", [
  ], "All right. I will do my best.", "merchant_quest_persuade_peace_10", [
  ]],

  # dlga_merchant_quest_persuade_peace_9:merchant_quest_persuade_peace_no
  [anyone|plyr, "merchant_quest_persuade_peace_9", [
  ], "Sorry. I can not do this.", "merchant_quest_persuade_peace_no", [
  ]],

  # dlga_merchant_quest_persuade_peace_10:close_window
  [anyone, "merchant_quest_persuade_peace_10", [
  ], "Excellent. You will have our blessings. I hope you can deal with those two old goats. We will be waiting and hoping for the good news.", "close_window", [
    (str_store_party_name_link, s4, "$g_encountered_party"),
    (quest_get_slot, ":quest_target_faction", qst_persuade_lords_to_make_peace, slot_quest_target_faction),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (quest_get_slot, ":quest_reward", qst_persuade_lords_to_make_peace, slot_quest_gold_reward),
    (assign, reg12, ":quest_reward"),
    (str_store_troop_name_link, s12, ":quest_object_troop"),
    (str_store_troop_name_link, s13, ":quest_target_troop"),
    (str_store_faction_name_link, s14, ":quest_target_faction"),
    (str_store_faction_name_link, s15, "$g_encountered_party_faction"),
    (setup_quest_text, qst_persuade_lords_to_make_peace),
    (str_store_string, s2, "@Guildmaster of {s4} promised you {reg12} denars if you can make sure that {s12} and {s13} no longer pose a threat to a peace settlement between {s15} and {s14}. In order to do that, you must either convince them or make sure they fall captive and remain so until a peace agreement is made."),
    (call_script, "script_start_quest", qst_persuade_lords_to_make_peace, "$g_talk_troop"),
    (quest_get_slot, ":quest_object_troop", qst_persuade_lords_to_make_peace, slot_quest_object_troop),
    (quest_get_slot, ":quest_target_troop", qst_persuade_lords_to_make_peace, slot_quest_target_troop),
    (call_script, "script_report_quest_troop_positions", qst_persuade_lords_to_make_peace, ":quest_object_troop", 3),
    (call_script, "script_report_quest_troop_positions", qst_persuade_lords_to_make_peace, ":quest_target_troop", 4),
  ]],

  # dlga_merchant_quest_persuade_peace_no:close_window
  [anyone, "merchant_quest_persuade_peace_no", [
  ], "Don't say no right away. Think about this for some time. If there is a {man/lady} who can manage to do this, it is you.", "close_window", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_deal_with_night_bandits
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 33),
  ], "Do I indeed! There's a group of bandits infesting the town, and I'm at the end of my rope as to how to deal with them. They've been ambushing and robbing townspeople under the cover of night, and then fading away quick as lightning when the guards finally show up. We've not been able to catch a one of them. They only attack lone people, never daring to show themselves when there's a group about. I need someone who can take on these bandits alone and win. That seems to be the only way of bringing them to justice. Are you up to the task?", "merchant_quest_deal_with_night_bandits", [
  ]],

  # dlga_merchant_quest_brief:merchant_quest_deal_with_night_bandits
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 33),
  ], "There's a group of bandits infesting the town, and I'm at the end of my rope as to how to deal with them. They've been ambushing and robbing townspeople under the cover of night, and then fading away quick as lightning when the guards finally show up. We've not been able to catch a one of them. They only attack lone people, never daring to show themselves when there's a group about. I need someone who can take on these bandits alone and win. That seems to be the only way of bringing them to justice. Are you up to the task?", "merchant_quest_deal_with_night_bandits", [
  ]],

  # dlga_merchant_quest_deal_with_night_bandits:deal_with_night_bandits_quest_taken
  [anyone|plyr, "merchant_quest_deal_with_night_bandits", [
  ], "Killing bandits? Why, certainly!", "deal_with_night_bandits_quest_taken", [
    (str_store_party_name_link, s14, "$g_encountered_party"),
    (setup_quest_text, qst_deal_with_night_bandits),
    (str_store_string, s2, "@The Guildmaster of {s14} has asked you to deal with a group of bandits terrorising the streets of {s14}. They only come out at night, and only attack lone travellers on the streets."),
    (call_script, "script_start_quest", qst_deal_with_night_bandits, "$g_talk_troop"),
  ]],

  # dlga_merchant_quest_deal_with_night_bandits:merchant_quest_stall
  [anyone|plyr, "merchant_quest_deal_with_night_bandits", [
  ], "My apologies, I'm not interested.", "merchant_quest_stall", [
  ]],

  # dlga_deal_with_night_bandits_quest_taken:mayor_pretalk
  [anyone, "deal_with_night_bandits_quest_taken", [
  ], "That takes a weight off my shoulders, {playername}. You can expect a fine reward if you come back successful. Just don't get yourself killed, eh?", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_requested:merchant_quest_brief.5
  [anyone, "merchant_quest_requested", [
    (eq, "$random_merchant_quest_no", 26),
    (quest_get_slot, ":target_center", qst_move_cattle_herd, slot_quest_target_center),
    (str_store_party_name, s13, ":target_center"),
  ], "One of the merchants here is looking for herdsmen to take his cattle to the market at {s13}.", "merchant_quest_brief", [
  ]],

  # dlga_merchant_quest_brief:move_cattle_herd_quest_brief
  [anyone, "merchant_quest_brief", [
    (eq, "$random_merchant_quest_no", 26),
    (quest_get_slot, reg8, qst_move_cattle_herd, slot_quest_gold_reward),
    (quest_get_slot, ":target_center", qst_move_cattle_herd, slot_quest_target_center),
    (str_store_party_name, s13, ":target_center"),
  ], "The cattle herd must be at {s13} within 30 days. Sooner is better, much better, but it must be absolutely no later than 30 days. If you can do that, I'd be willing to pay you {reg8} denars for your trouble. Interested?", "move_cattle_herd_quest_brief", [
  ]],

  # dlga_move_cattle_herd_quest_brief:move_cattle_herd_quest_taken
  [anyone|plyr, "move_cattle_herd_quest_brief", [
  ], "Aye, I can take the herd to {s13}.", "move_cattle_herd_quest_taken", [
    (call_script, "script_create_cattle_herd", "$g_encountered_party", 0),
    (quest_set_slot, qst_move_cattle_herd, slot_quest_target_party, reg0),
    (str_store_party_name_link, s10, "$g_encountered_party"),
    (quest_get_slot, ":target_center", qst_move_cattle_herd, slot_quest_target_center),
    (str_store_party_name_link, s13, ":target_center"),
    (quest_get_slot, reg8, qst_move_cattle_herd, slot_quest_gold_reward),
    (setup_quest_text, qst_move_cattle_herd),
    (str_store_string, s2, "@Guildmaster of {s10} asked you to move a cattle herd to {s13}. You will earn {reg8} denars in return."),
    (call_script, "script_start_quest", qst_move_cattle_herd, "$g_talk_troop"),
  ]],

  # dlga_move_cattle_herd_quest_brief:merchant_quest_stall
  [anyone|plyr, "move_cattle_herd_quest_brief", [
  ], "I am sorry, but no.", "merchant_quest_stall", [
  ]],

  # dlga_move_cattle_herd_quest_taken:mayor_pretalk
  [anyone, "move_cattle_herd_quest_taken", [
  ], "Splendid. You can find the herd right outside the town. After you take the animals to {s13}, return back to me and I will give you your pay.", "mayor_pretalk", [
  ]],

  # dlga_merchant_quest_requested:mayor_pretalk
  [anyone, "merchant_quest_requested", [
  ], "I am afraid I can't offer you a job right now.", "mayor_pretalk", [
  ]],

  # dlga_start:village_elder_deliver_cattle_thank
  [anyone, "start", [
    (is_between, "$g_talk_troop", village_elders_begin, village_elders_end),
    (store_partner_quest, ":elder_quest"),
    (eq, ":elder_quest", 35),
    (check_quest_succeeded, ":elder_quest"),
    (quest_get_slot, reg5, qst_deliver_cattle, slot_quest_target_amount),
  ], "My good {sir/madam}. Our village is grateful for your help. Thanks to the {reg5} heads of cattle you have brought, we can now raise our own herd.", "village_elder_deliver_cattle_thank", [
    (add_xp_as_reward, 400),
    (quest_get_slot, ":num_cattle", qst_deliver_cattle, slot_quest_target_amount),
    (party_set_slot, "$current_town", slot_village_number_of_cattle, ":num_cattle"),
    (call_script, "script_change_center_prosperity", "$current_town", 4),
    (call_script, "script_change_player_relation_with_center", "$current_town", 5),
    (call_script, "script_end_quest", qst_deliver_cattle),
    (call_script, "script_add_log_entry", logent_helped_peasants, 0, "$current_town", -1, -1),
  ]],

  # dlga_village_elder_deliver_cattle_thank:village_elder_talk
  [anyone, "village_elder_deliver_cattle_thank", [
  ], "My good {lord/lady}, please, is there anything I can do for you?", "village_elder_talk", [
  ]],

  # dlga_start:village_elder_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", village_elders_begin, village_elders_end),
    (eq, "$g_talk_troop_met", 0),
    (str_store_party_name, s9, "$current_town"),
  ], "Good day, {sir/madam}, and welcome to {s9}. I am the elder of this village.", "village_elder_talk", [
  ]],

  # dlga_start:village_elder_talk.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", village_elders_begin, village_elders_end),
    (eq, "$g_talk_troop_met", 0),
    (str_store_party_name, s9, "$current_town"),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "Welcome to {s9}, my {lord/lady}. We were rejoiced by the news that you are the new {lord/lady} of our humble village. I am the village elder and I will be honoured to serve you in any way I can.", "village_elder_talk", [
  ]],

  # dlga_start:village_elder_talk.2
  [anyone, "start", [
    (is_between, "$g_talk_troop", village_elders_begin, village_elders_end),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "{My lord/My lady}, you honour our humble village with your presence.", "village_elder_talk", [
  ]],

  # dlga_start:village_elder_talk.3
  [anyone, "start", [
    (is_between, "$g_talk_troop", village_elders_begin, village_elders_end),
  ], "Good day, {sir/madam}.", "village_elder_talk", [
  ]],

  # dlga_village_elder_pretalk:village_elder_talk
  [anyone, "village_elder_pretalk", [
  ], "Is there anything else I can do for you?", "village_elder_talk", [
  ]],

  # dlga_village_elder_talk:village_elder_ask_fugitive
  [anyone|plyr, "village_elder_talk", [
    (check_quest_active, "qst_hunt_down_fugitive"),
    (neg|check_quest_concluded, qst_hunt_down_fugitive),
    (quest_slot_eq, qst_hunt_down_fugitive, slot_quest_target_center, "$current_town"),
    (quest_get_slot, ":quest_target_dna", qst_hunt_down_fugitive, slot_quest_target_dna),
    (call_script, "script_get_name_from_dna_to_s50", ":quest_target_dna"),
    (str_store_string, s4, s50),
  ], "I am looking for a man by the name of {s4}. I was told he may be hiding here.", "village_elder_ask_fugitive", [
  ]],

  # dlga_village_elder_ask_fugitive:village_elder_pretalk
  [anyone, "village_elder_ask_fugitive", [
    (is_currently_night),
  ], "Strangers come and go to our village, {sir/madam}. But I doubt you'll run into him at this hour of the night. You would have better luck during the day.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_ask_fugitive:close_window
  [anyone, "village_elder_ask_fugitive", [
  ], "Strangers come and go to our village, {sir/madam}. If he is hiding here, you will surely find him if you look around.", "close_window", [
  ]],

  # dlga_village_elder_talk:village_elder_active_mission_1
  [anyone|plyr, "village_elder_talk", [
    (store_partner_quest, ":partner_quest"),
    (ge, ":partner_quest", 0),
  ], "About the task you asked of me...", "village_elder_active_mission_1", [
  ]],

  # dlga_village_elder_talk:village_elder_request_mission_ask
  [anyone|plyr, "village_elder_talk", [
    (ge, "$g_talk_troop_faction_relation", 0),
    (store_partner_quest, ":partner_quest"),
    (neg|ge, ":partner_quest", 0),
  ], "Do you have any tasks I can help you with?", "village_elder_request_mission_ask", [
  ]],

  # dlga_village_elder_talk:village_elder_trade_begin
  [anyone|plyr, "village_elder_talk", [
    (party_slot_eq, "$current_town", slot_village_state, svs_normal),
    (neg|party_slot_ge, "$current_town", slot_village_infested_by_bandits, 1),
  ], "I want to buy some supplies. I will pay with gold.", "village_elder_trade_begin", [
  ]],

  # dlga_village_elder_trade_begin:village_elder_trade_talk
  [anyone, "village_elder_trade_begin", [
  ], "Of course, {sir/madam}. Do you want to buy goods or cattle?", "village_elder_trade_talk", [
  ]],

  # dlga_village_elder_trade_talk:village_elder_trade
  [anyone|plyr, "village_elder_trade_talk", [
  ], "I want to buy food and supplies.", "village_elder_trade", [
  ]],

  # dlga_village_elder_trade:village_elder_pretalk
  [anyone, "village_elder_trade", [
  ], "We have some food and other supplies in our storehouse. Come have a look.", "village_elder_pretalk", [
    (change_screen_trade, "$g_talk_troop"),
  ]],

  # dlga_village_elder_trade_talk:village_elder_buy_cattle
  [anyone|plyr, "village_elder_trade_talk", [
    (party_slot_eq, "$current_town", slot_village_state, svs_normal),
    (neg|party_slot_ge, "$current_town", slot_village_infested_by_bandits, 1),
    (assign, ":quest_village", 0),
    (try_begin),
      (check_quest_active, "qst_deliver_cattle"),
      (quest_slot_eq, qst_deliver_cattle, slot_quest_target_center, "$current_town"),
      (assign, ":quest_village", 1),
    (try_end),
    (eq, ":quest_village", 0),
  ], "I want to buy some cattle.", "village_elder_buy_cattle", [
  ]],

  # dlga_village_elder_trade_talk:village_elder_pretalk
  [anyone|plyr, "village_elder_trade_talk", [
  ], "I changed my mind. I don't need to buy anything.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_talk:village_elder_ask_enemies
  [anyone|plyr, "village_elder_talk", [
  ], "Have you seen any enemies around here recently?", "village_elder_ask_enemies", [
  ]],

  # dlga_village_elder_ask_enemies:village_elder_pretalk
  [anyone, "village_elder_ask_enemies", [
    (assign, ":give_report", 0),
    (party_get_slot, ":original_faction", "$g_encountered_party", slot_center_original_faction),
    (store_relation, ":original_faction_relation", ":original_faction", "fac_player_supporters_faction"),
    (try_begin),
      (gt, ":original_faction_relation", 0),
      (party_slot_ge, "$g_encountered_party", slot_center_player_relation, 0),
      (assign, ":give_report", 1),
    (else_try),
      (party_slot_ge, "$g_encountered_party", slot_center_player_relation, 30),
      (assign, ":give_report", 1),
    (try_end),
    (eq, ":give_report", 0),
  ], "I am sorry, {sir/madam}. We have neither seen nor heard of any war parties in this area.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_ask_enemies:village_elder_tell_enemies
  [anyone, "village_elder_ask_enemies", [
  ], "Hmm. Let me think about it...", "village_elder_tell_enemies", [
    (assign, "$temp", 0),
  ]],

  # dlga_village_elder_tell_enemies:village_elder_tell_enemies
  [anyone, "village_elder_tell_enemies", [
    (assign, ":target_hero_index", "$temp"),
    (assign, ":end_cond", 491),
    (try_for_range, ":cur_troop", 358, ":end_cond"),
      (troop_get_slot, ":cur_party", ":cur_troop", slot_troop_leaded_party),
      (gt, ":cur_party", 0),
      (store_troop_faction, ":cur_faction", ":cur_troop"),
      (store_relation, ":reln", ":cur_faction", "fac_player_supporters_faction"),
      (neg|ge, ":reln", 0),
      (store_distance_to_party_from_party, ":dist", "$g_encountered_party", ":cur_party"),
      (neg|ge, ":dist", 10),
      (call_script, "script_get_information_about_troops_position", ":cur_troop", 0),
      (eq, reg0, 1),
      (val_sub, ":target_hero_index", 1),
      (neg|ge, ":target_hero_index", 0),
      (assign, ":end_cond", 0),
      (str_store_string, s2, "@He is not commanding any men at the moment."),
      (assign, ":num_troops", 0),
      (assign, ":num_wounded_troops", 0),
      (party_get_num_companion_stacks, ":num_stacks", ":cur_party"),
      (try_for_range_backwards, ":i_stack", 0, ":num_stacks"),
        (party_stack_get_troop_id, ":stack_troop", ":cur_party", ":i_stack"),
        (neg|troop_is_hero, ":stack_troop"),
        (party_stack_get_size, ":stack_size", ":cur_party", ":i_stack"),
        (party_stack_get_num_wounded, ":num_wounded", ":cur_party", ":i_stack"),
        (val_add, ":num_troops", ":stack_size"),
        (val_add, ":num_wounded_troops", ":num_wounded"),
      (try_end),
      (gt, ":num_troops", 0),
      (call_script, "script_round_value", ":num_wounded_troops"),
      (assign, reg1, reg0),
      (call_script, "script_round_value", ":num_troops"),
      (str_store_string, s2, "@He currently commands {reg0} men{reg1?, of which around {reg1} are wounded:}."),
    (try_end),
    (eq, ":end_cond", 0),
  ], "{s1} {s2}", "village_elder_tell_enemies", [
    (val_add, "$temp", 1),
  ]],

  # dlga_village_elder_tell_enemies:village_elder_pretalk
  [anyone, "village_elder_tell_enemies", [
    (eq, "$temp", 0),
  ], "No, {sir/madam}. We haven't seen any war parties in this area for some time.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_tell_enemies:village_elder_pretalk.1
  [anyone, "village_elder_tell_enemies", [
  ], "Well, I guess that was all.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_talk:village_elder_recruit_start
  [anyone|plyr, "village_elder_talk", [
    (call_script, "script_cf_village_recruit_volunteers_cond"),
  ], "Are there any lads from this village who might want to seek their fortune in the wars?", "village_elder_recruit_start", [
  ]],

  # dlga_village_elder_talk:village_elder_changeling_start
  [anyone|plyr, "village_elder_talk", [
    (eq, "$changelingtold", 1),
  ], "Have any of the children of the village been acting strangely?", "village_elder_changeling_start", [
  ]],

  # dlga_village_elder_changeling_start:village_elder_pretalk
  [anyone, "village_elder_changeling_start", [
    (store_encountered_party, ":encountered_party"),
    (neg|eq, ":encountered_party", "$changelingvillage"),
  ], "That's an odd question to ask. Our children are just fine...", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_changeling_start:village_changeling_start2
  [anyone, "village_elder_changeling_start", [
    (store_encountered_party, ":encountered_party"),
    (eq, ":encountered_party", "$changelingvillage"),
  ], "Now that you mention it, one has indeed. A young woman named Rosemary here in the village recently had her child turn... ill? It fusses constantly, breaks its toys against the wall, and bites her if she offers her breast... then it laughs! Such laughter! It's not natural! The rest of the village is up in arms over it! Forgive me, but you look like someone with... experience in this subject. Follow me...", "village_changeling_start2", [
  ]],

  # dlga_village_changeling_start2:close_window
  [anyone|plyr, "village_changeling_start2", [
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_shovel2"),
    (player_has_item, "itm_shovel2"),
    (player_has_item, "itm_iron"),
    (player_has_item, "itm_book_changelingcage"),
  ], "Lead the way...", "close_window", [
    (jump_to_menu, "mnu_changeling_ritual"),
    (finish_mission),
  ]],

  # dlga_village_changeling_start2:village_elder_pretalk
  [anyone|plyr, "village_changeling_start2", [
  ], "I am unprepared...", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_talk:village_elder_burnstory_start
  [anyone|plyr, "village_elder_talk", [
    (store_encountered_party, ":encountered_party"),
    (eq, ":encountered_party", p_village_4),
    (eq, "$dreamdead", 13),
  ], "How is it that the ruin of this building looks so old? That's impossible...", "village_elder_burnstory_start", [
  ]],

  # dlga_village_elder_burnstory_start:village_burnstory2
  [anyone, "village_elder_burnstory_start", [
    (eq, "$dreamdead", 13),
  ], "Quite the derelict, isn't it? 'Twas burned in a village raid, some odd sixty years ago, by a group of outlaws... just before my time, I reckon. Killed the Sheriff of the town, they did - a good man, they say; never too tight on his taxes. Nothing grows in that spot, to this day. The town moved on, as it must. Sometimes wanderers will hole-up in there for the night. They always have such strange dreams... sure wish they'd stop leaving their garbage in there...", "village_burnstory2", [
  ]],

  # dlga_village_burnstory2:village_burnstory3
  [anyone|plyr, "village_burnstory2", [
  ], "Dreams? But-", "village_burnstory3", [
  ]],

  # dlga_village_burnstory3:village_burnstory4
  [anyone, "village_burnstory3", [
  ], "Ohh... say! I didn't notice it was you. Did you enjoy your stay? Sorry about the lack of a roof, but beggars can't be choosers, you know. Hahaha...", "village_burnstory4", [
  ]],

  # dlga_village_burnstory4:close_window
  [anyone|plyr, "village_burnstory4", [
  ], "Gods...", "close_window", [
    (jump_to_menu, "mnu_sascredits"),
    (finish_mission),
  ]],

  # dlga_village_elder_talk:close_window
  [anyone|plyr, "village_elder_talk", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_village_elder_buy_cattle:village_elder_buy_cattle_2
  [anyone, "village_elder_buy_cattle", [
    (party_get_slot, reg5, "$g_encountered_party", slot_village_number_of_cattle),
    (gt, reg5, 0),
    (store_item_value, ":cattle_cost", itm_cattle_meat),
    (call_script, "script_game_get_item_buy_price_factor", 104),
    (val_mul, ":cattle_cost", reg0),
    (val_div, ":cattle_cost", 50),
    (assign, "$temp", ":cattle_cost"),
    (assign, reg6, ":cattle_cost"),
  ], "We have {reg5} heads of cattle, each for {reg6} denars. How many do you want to buy?", "village_elder_buy_cattle_2", [
  ]],

  # dlga_village_elder_buy_cattle:village_elder_buy_cattle_2.1
  [anyone, "village_elder_buy_cattle", [
  ], "I am afraid we have no cattle left in the village {sir/madam}.", "village_elder_buy_cattle_2", [
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_buy_cattle_complete
  [anyone|plyr, "village_elder_buy_cattle_2", [
    (party_get_slot, ":num_cattle", "$g_encountered_party", slot_village_number_of_cattle),
    (ge, ":num_cattle", 1),
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", "$temp"),
  ], "One.", "village_elder_buy_cattle_complete", [
    (call_script, "script_buy_cattle_from_village", "$g_encountered_party", 1, "$temp"),
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_buy_cattle_complete.1
  [anyone|plyr, "village_elder_buy_cattle_2", [
    (party_get_slot, ":num_cattle", "$g_encountered_party", slot_village_number_of_cattle),
    (ge, ":num_cattle", 2),
    (store_troop_gold, ":gold", trp_player),
    (store_mul, ":cost", "$temp", 2),
    (ge, ":gold", ":cost"),
  ], "Two.", "village_elder_buy_cattle_complete", [
    (call_script, "script_buy_cattle_from_village", "$g_encountered_party", 2, "$temp"),
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_buy_cattle_complete.2
  [anyone|plyr, "village_elder_buy_cattle_2", [
    (party_get_slot, ":num_cattle", "$g_encountered_party", slot_village_number_of_cattle),
    (ge, ":num_cattle", 3),
    (store_troop_gold, ":gold", trp_player),
    (store_mul, ":cost", "$temp", 3),
    (ge, ":gold", ":cost"),
  ], "Three.", "village_elder_buy_cattle_complete", [
    (call_script, "script_buy_cattle_from_village", "$g_encountered_party", 3, "$temp"),
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_buy_cattle_complete.3
  [anyone|plyr, "village_elder_buy_cattle_2", [
    (party_get_slot, ":num_cattle", "$g_encountered_party", slot_village_number_of_cattle),
    (ge, ":num_cattle", 4),
    (store_troop_gold, ":gold", trp_player),
    (store_mul, ":cost", "$temp", 4),
    (ge, ":gold", ":cost"),
  ], "Four.", "village_elder_buy_cattle_complete", [
    (call_script, "script_buy_cattle_from_village", "$g_encountered_party", 4, "$temp"),
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_buy_cattle_complete.4
  [anyone|plyr, "village_elder_buy_cattle_2", [
    (party_get_slot, ":num_cattle", "$g_encountered_party", slot_village_number_of_cattle),
    (ge, ":num_cattle", 5),
    (store_troop_gold, ":gold", trp_player),
    (store_mul, ":cost", "$temp", 5),
    (ge, ":gold", ":cost"),
  ], "Five.", "village_elder_buy_cattle_complete", [
    (call_script, "script_buy_cattle_from_village", "$g_encountered_party", 5, "$temp"),
  ]],

  # dlga_village_elder_buy_cattle_2:village_elder_pretalk
  [anyone|plyr, "village_elder_buy_cattle_2", [
  ], "Forget it.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_buy_cattle_complete:village_elder_pretalk
  [anyone, "village_elder_buy_cattle_complete", [
  ], "I will tell the herders to round up the animals and bring them to you, {sir/madam}. I am sure you will be satisfied with your purchase.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_recruit_start:village_elder_talk
  [anyone, "village_elder_recruit_start", [
    (party_slot_eq, "$current_town", slot_center_volunteer_troop_amount, 0),
  ], "I don't think anyone would be interested, {sir/madam}. Is there anything else I can do for you?", "village_elder_talk", [
  ]],

  # dlga_village_elder_recruit_start:village_elder_recruit_decision
  [anyone, "village_elder_recruit_start", [
    (party_get_slot, ":num_volunteers", "$current_town", slot_center_volunteer_troop_amount),
    (party_get_free_companions_capacity, ":free_capacity", p_main_party),
    (val_min, ":num_volunteers", ":free_capacity"),
    (assign, "$temp", ":num_volunteers"),
    (assign, reg5, ":num_volunteers"),
    (store_add, reg7, ":num_volunteers", -1),
  ], "I can think of {reg5} whom I suspect would jump at the chance. If you could pay 10 denars {reg7?each for their equipment:for his equipment}. Does that suit you?", "village_elder_recruit_decision", [
  ]],

  # dlga_village_elder_recruit_decision:village_elder_pretalk
  [anyone|plyr, "village_elder_recruit_decision", [
    (party_slot_eq, "$current_town", slot_center_volunteer_troop_amount, 0),
  ], "So be it.", "village_elder_pretalk", [
    (party_set_slot, "$current_town", slot_center_volunteer_troop_amount, -1),
  ]],

  # dlga_village_elder_recruit_decision:village_elder_pretalk.1
  [anyone|plyr, "village_elder_recruit_decision", [
    (assign, ":temp", "$temp"),
    (ge, ":temp", 1),
    (store_add, reg7, ":temp", -1),
  ], "Tell {reg7?them:him} to make ready.", "village_elder_pretalk", [
    (call_script, "script_village_recruit_volunteers_recruit"),
  ]],

  # dlga_village_elder_recruit_decision:village_elder_pretalk.2
  [anyone|plyr, "village_elder_recruit_decision", [
    (party_slot_ge, "$current_town", slot_center_volunteer_troop_amount, 1),
  ], "No, not now.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_active_mission_1:village_elder_active_mission_2
  [anyone, "village_elder_active_mission_1", [
  ], "Yes {sir/madam}, have you made any progress on it?", "village_elder_active_mission_2", [
  ]],

  # dlga_village_elder_active_mission_2:village_elder_deliver_grain_thank
  [anyone|plyr, "village_elder_active_mission_2", [
    (store_partner_quest, ":elder_quest"),
    (eq, ":elder_quest", 34),
    (quest_get_slot, ":quest_target_amount", qst_deliver_grain, slot_quest_target_amount),
    (call_script, "script_get_troop_item_amount", 0, 146),
    (assign, ":cur_amount", reg0),
    (ge, ":cur_amount", ":quest_target_amount"),
    (assign, reg5, ":quest_target_amount"),
  ], "Indeed. I brought you {reg5} packs of wheat.", "village_elder_deliver_grain_thank", [
  ]],

  # dlga_village_elder_deliver_grain_thank:village_elder_deliver_grain_thank_2
  [anyone, "village_elder_deliver_grain_thank", [
    (str_store_party_name, s13, "$current_town"),
  ], "My good {lord/lady}. You have saved us from hunger and desperation. We cannot thank you enough, but you'll always be in our prayers. The village of {s13} will not forget what you have done for us.", "village_elder_deliver_grain_thank_2", [
    (quest_get_slot, ":quest_target_amount", qst_deliver_grain, slot_quest_target_amount),
    (troop_remove_items, 0, 146, ":quest_target_amount"),
    (add_xp_as_reward, 400),
    (call_script, "script_change_center_prosperity", "$current_town", 4),
    (call_script, "script_change_player_relation_with_center", "$current_town", 5),
    (call_script, "script_end_quest", qst_deliver_grain),
    (call_script, "script_add_log_entry", logent_helped_peasants, 0, "$current_town", -1, -1),
  ]],

  # dlga_village_elder_deliver_grain_thank_2:village_elder_talk
  [anyone, "village_elder_deliver_grain_thank_2", [
  ], "My good {lord/lady}, please, is there anything I can do for you?", "village_elder_talk", [
  ]],

  # dlga_village_elder_active_mission_2:village_elder_active_mission_3
  [anyone|plyr, "village_elder_active_mission_2", [
  ], "I am still working on it.", "village_elder_active_mission_3", [
  ]],

  # dlga_village_elder_active_mission_2:village_elder_mission_failed
  [anyone|plyr, "village_elder_active_mission_2", [
  ], "I am afraid I won't be able to finish it.", "village_elder_mission_failed", [
  ]],

  # dlga_village_elder_active_mission_3:village_elder_pretalk
  [anyone, "village_elder_active_mission_3", [
  ], "Thank you, {sir/madam}. We are praying for your success everyday.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_mission_failed:village_elder_pretalk
  [anyone, "village_elder_mission_failed", [
  ], "Ah, I am sorry to hear that {sir/madam}. I'll try to think of something else.", "village_elder_pretalk", [
    (store_partner_quest, ":partner_quest"),
    (call_script, "script_abort_quest", ":partner_quest", 1),
  ]],

  # dlga_village_elder_request_mission_ask:village_elder_pretalk
  [anyone, "village_elder_request_mission_ask", [
    (store_partner_quest, ":partner_quest"),
    (ge, ":partner_quest", 0),
  ], "Well {sir/madam}, you are already engaged with a task helping us. We cannot ask more from you.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_request_mission_ask:village_elder_pretalk.1
  [anyone, "village_elder_request_mission_ask", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ], "No {sir/madam}, We don't have any other tasks for you.", "village_elder_pretalk", [
  ]],

  # dlga_village_elder_request_mission_ask:village_elder_tell_mission
  [anyone|auto_proceed, "village_elder_request_mission_ask", [
  ], "A task?", "village_elder_tell_mission", [
    (call_script, "script_get_random_quest", "$g_talk_troop"),
    (assign, "$random_quest_no", reg0),
  ]],

  # dlga_village_elder_tell_mission:village_elder_tell_deliver_grain_mission
  [anyone, "village_elder_tell_mission", [
    (eq, "$random_quest_no", 34),
  ], "{My good sir/My good lady}, our village has been going through such hardships lately. The harvest has been bad, and recently some merciless bandits took away our seed grain that we had reserved for the planting season. If we cannot find some grain soon, we will not be able to plant our fields and then we will have nothing to eat for the coming year. If you can help us, we would be indebted to you forever.", "village_elder_tell_deliver_grain_mission", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (quest_get_slot, reg5, "$random_quest_no", slot_quest_target_amount),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@The elder of the village of {s3} asked you to bring them {reg5} packs of wheat."),
  ]],

  # dlga_village_elder_tell_deliver_grain_mission:village_elder_tell_deliver_grain_mission_2
  [anyone|plyr, "village_elder_tell_deliver_grain_mission", [
  ], "Hmmm. How much grain do you need?", "village_elder_tell_deliver_grain_mission_2", [
  ]],

  # dlga_village_elder_tell_deliver_grain_mission:village_elder_deliver_grain_mission_reject
  [anyone|plyr, "village_elder_tell_deliver_grain_mission", [
  ], "I can't be bothered with this. Ask help from someone else.", "village_elder_deliver_grain_mission_reject", [
  ]],

  # dlga_village_elder_tell_deliver_grain_mission_2:village_elder_tell_deliver_grain_mission_3
  [anyone, "village_elder_tell_deliver_grain_mission_2", [
    (quest_get_slot, reg5, "$random_quest_no", slot_quest_target_amount),
  ], "I think {reg5} packs of wheat will let us start the planting. Hopefully, we can find charitable people to help us with the rest.", "village_elder_tell_deliver_grain_mission_3", [
  ]],

  # dlga_village_elder_tell_deliver_grain_mission_3:village_elder_deliver_grain_mission_accept
  [anyone|plyr, "village_elder_tell_deliver_grain_mission_3", [
  ], "Then I will go and find you the wheat you need.", "village_elder_deliver_grain_mission_accept", [
  ]],

  # dlga_village_elder_tell_deliver_grain_mission_3:village_elder_deliver_grain_mission_reject
  [anyone|plyr, "village_elder_tell_deliver_grain_mission_3", [
  ], "I am afraid I don't have time for this. You'll need to find help elsewhere.", "village_elder_deliver_grain_mission_reject", [
  ]],

  # dlga_village_elder_deliver_grain_mission_accept:close_window
  [anyone, "village_elder_deliver_grain_mission_accept", [
  ], "Thank you, {sir/madam}. We'll be praying for you night and day.", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_change_player_relation_with_center", "$current_town", 5),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
  ]],

  # dlga_village_elder_deliver_grain_mission_reject:close_window
  [anyone, "village_elder_deliver_grain_mission_reject", [
  ], "Yes {sir/madam}, of course. I am sorry if I have bothered you with our troubles.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_village_elder_tell_mission:village_elder_tell_train_peasants_against_bandits_mission
  [anyone, "village_elder_tell_mission", [
    (eq, "$random_quest_no", 36),
  ], "We are suffering greatly at the hands of a group of bandits. They take our food and livestock, and kill anyone who doesn't obey them immediately. Our men are angry that we cannot defend ourselves, but we are only simple farmers... However, with some help, I think that some of the people here could be more than that. We just need an experienced warrior to teach us how to fight.", "village_elder_tell_train_peasants_against_bandits_mission", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s13, ":quest_target_center"),
    (quest_get_slot, reg5, "$random_quest_no", slot_quest_target_amount),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@The elder of the village of {s13} asked you to train {reg5} peasants to fight against local bandits."),
  ]],

  # dlga_village_elder_tell_train_peasants_against_bandits_mission:village_elder_train_peasants_against_bandits_mission_accept
  [anyone|plyr, "village_elder_tell_train_peasants_against_bandits_mission", [
  ], "I can teach you how to defend yourself.", "village_elder_train_peasants_against_bandits_mission_accept", [
  ]],

  # dlga_village_elder_tell_train_peasants_against_bandits_mission:village_elder_train_peasants_against_bandits_mission_reject
  [anyone|plyr, "village_elder_tell_train_peasants_against_bandits_mission", [
  ], "You peasants have no business taking up arms. Just pay the bandits and be off with it.", "village_elder_train_peasants_against_bandits_mission_reject", [
  ]],

  # dlga_village_elder_train_peasants_against_bandits_mission_accept:close_window
  [anyone, "village_elder_train_peasants_against_bandits_mission_accept", [
  ], "You will? Oh, splendid! We would be deeply indebted to you, {sir/madam}. I'll instruct the village folk to assemble here and receive your training. If you can teach us how to defend ourselves, I promise you'll receive everything we can give you in return for your efforts.", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_change_player_relation_with_center", "$current_town", 3),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
  ]],

  # dlga_village_elder_train_peasants_against_bandits_mission_reject:close_window
  [anyone, "village_elder_train_peasants_against_bandits_mission_reject", [
  ], "Yes, of course {sir/madam}. Thank you for your counsel.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_village_elder_tell_mission:village_elder_tell_deliver_cattle_mission
  [anyone, "village_elder_tell_mission", [
    (eq, "$random_quest_no", 35),
  ], "Bandits have driven away our cattle. Our pastures are empty. If we had just a few heads of cattle we could start to raise a herd again.", "village_elder_tell_deliver_cattle_mission", [
    (quest_get_slot, ":quest_target_center", "$random_quest_no", slot_quest_target_center),
    (str_store_party_name_link, s3, ":quest_target_center"),
    (quest_get_slot, reg5, "$random_quest_no", slot_quest_target_amount),
    (setup_quest_text, "$random_quest_no"),
    (str_store_string, s2, "@The elder of the village of {s3} asked you to bring them {reg5} heads of cattle."),
  ]],

  # dlga_village_elder_tell_deliver_cattle_mission:village_elder_tell_deliver_cattle_mission_2
  [anyone|plyr, "village_elder_tell_deliver_cattle_mission", [
  ], "How many animals do you need?", "village_elder_tell_deliver_cattle_mission_2", [
  ]],

  # dlga_village_elder_tell_deliver_cattle_mission:village_elder_deliver_cattle_mission_reject
  [anyone|plyr, "village_elder_tell_deliver_cattle_mission", [
  ], "I don't have time for this. Ask help from someone else.", "village_elder_deliver_cattle_mission_reject", [
  ]],

  # dlga_village_elder_tell_deliver_cattle_mission_2:village_elder_tell_deliver_cattle_mission_3
  [anyone, "village_elder_tell_deliver_cattle_mission_2", [
    (quest_get_slot, reg5, "$random_quest_no", slot_quest_target_amount),
  ], "I think {reg5} heads will suffice for a small herd.", "village_elder_tell_deliver_cattle_mission_3", [
  ]],

  # dlga_village_elder_tell_deliver_cattle_mission_3:village_elder_deliver_cattle_mission_accept
  [anyone|plyr, "village_elder_tell_deliver_cattle_mission_3", [
  ], "Then I will bring you the cattle you need.", "village_elder_deliver_cattle_mission_accept", [
  ]],

  # dlga_village_elder_tell_deliver_cattle_mission_3:village_elder_deliver_cattle_mission_reject
  [anyone|plyr, "village_elder_tell_deliver_cattle_mission_3", [
  ], "I am afraid I don't have time for this. You'll need to find help elsewhere.", "village_elder_deliver_cattle_mission_reject", [
  ]],

  # dlga_village_elder_deliver_cattle_mission_accept:close_window
  [anyone, "village_elder_deliver_cattle_mission_accept", [
  ], "Thank you, {sir/madam}. We'll be praying for you night and day.", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (call_script, "script_change_player_relation_with_center", "$current_town", 3),
    (call_script, "script_start_quest", "$random_quest_no", "$g_talk_troop"),
  ]],

  # dlga_village_elder_deliver_cattle_mission_reject:close_window
  [anyone, "village_elder_deliver_cattle_mission_reject", [
  ], "Yes {sir/madam}, of course. I am sorry if I have bothered you with our troubles.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_does_not_give_quest, 1),
  ]],

  # dlga_village_elder_tell_mission:village_elder_pretalk
  [anyone, "village_elder_tell_mission", [
  ], "Thank you, {sir/madam}, but we do not really need anything right now.", "village_elder_pretalk", [
  ]],

  # dlga_start:goods_merchant_talk
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_merchant, trp_town_1_horse_merchant),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "{My lord/my lady}, you honour my humble shop with your presence.", "goods_merchant_talk", [
  ]],

  # dlga_start:goods_merchant_talk.1
  [anyone, "start", [
    (is_between, "$g_talk_troop", trp_town_1_merchant, trp_town_1_horse_merchant),
  ], "Welcome {sir/madam}. What can I do for you?", "goods_merchant_talk", [
  ]],

  # dlga_goods_merchant_pretalk:goods_merchant_talk
  [anyone, "goods_merchant_pretalk", [
  ], "Anything else?", "goods_merchant_talk", [
  ]],

  # dlga_goods_merchant_talk:goods_trade_requested
  [anyone|plyr, "goods_merchant_talk", [
  ], "I want to buy a few items... and perhaps sell some.", "goods_trade_requested", [
  ]],

  # dlga_goods_trade_requested:goods_trade_completed
  [anyone, "goods_trade_requested", [
  ], "Sure, sure... Here, have a look at my stock...", "goods_trade_completed", [
    (change_screen_trade),
  ]],

  # dlga_goods_trade_completed:goods_merchant_talk
  [anyone, "goods_trade_completed", [
  ], "Anything else?", "goods_merchant_talk", [
  ]],

  # dlga_goods_merchant_talk:trade_info_request
  [anyone|plyr, "goods_merchant_talk", [
  ], "What goods should I buy here to trade with other towns?", "trade_info_request", [
  ]],

  # dlga_goods_merchant_talk:close_window
  [anyone|plyr, "goods_merchant_talk", [
  ], "Nothing. Thanks.", "close_window", [
  ]],

  # dlga_trade_info_request:trade_info_request_2
  [anyone, "trade_info_request", [
  ], "That information can be best obtained from caravan masters and travelling merchants. If you want I can send you to the district where foreign merchants stay at when they come to the town. If you spend some time there and listen to the talk, you can learn a lot about what to buy and where to sell it.", "trade_info_request_2", [
  ]],

  # dlga_trade_info_request_2:close_window
  [anyone|plyr, "trade_info_request_2", [
  ], "Then I'll go and spend some time with these merchants.", "close_window", [
    (jump_to_menu, "mnu_town_trade_assessment_begin"),
    (finish_mission),
  ]],

  # dlga_trade_info_request_2:goods_merchant_pretalk
  [anyone|plyr, "trade_info_request_2", [
  ], "I have no time for this right now.", "goods_merchant_pretalk", [
  ]],

  # dlga_start:arena_intro_1
  [anyone, "start", [
    (store_conversation_troop, reg1),
    (is_between, reg1, arena_masters_begin, arena_masters_end),
    (assign, "$arena_reward_asked", 0),
    (assign, "$arena_tournaments_asked", 0),
    (eq, 1, 0),
  ], ".", "arena_intro_1", [
  ]],

  # dlga_start:arena_intro_1.1
  [anyone, "start", [
    (store_conversation_troop, reg1),
    (is_between, reg1, arena_masters_begin, arena_masters_end),
    (eq, "$arena_master_first_talk", 0),
  ], "Good day friend. If you came to watch the tournaments you came in vain. There won't be a tournament here anytime soon.", "arena_intro_1", [
    (assign, "$arena_master_first_talk", 1),
  ]],

  # dlga_arena_intro_1:arena_intro_2
  [anyone|plyr, "arena_intro_1", [
  ], "Tournaments? So they hold the tournaments here...", "arena_intro_2", [
  ]],

  # dlga_arena_intro_2:arena_intro_3
  [anyone, "arena_intro_2", [
  ], "Yes. You should see this place during one of the tournament fights. Everyone from the town and nearby villages comes here. The crowd becomes mad with excitement. Anyway, as I said, there won't be an event here soon, so there isn't much to see. Except, there is an official duel every now and then, and  of course we have melee fights almost every day.", "arena_intro_3", [
  ]],

  # dlga_arena_intro_3:arena_training_melee_intro
  [anyone|plyr, "arena_intro_3", [
  ], "Tell me about the melee fights.", "arena_training_melee_intro", [
  ]],

  # dlga_arena_training_melee_intro:arena_training_melee_intro_2
  [anyone, "arena_training_melee_intro", [
  ], "The fighters and knights get bored waiting for the next tournament, so they have invented the training melee. It is a simple idea really. Fighters jump into the arena with a weapon. There are no rules, no teams. Everyone beats at each other until there is only fighter left standing. Sounds like fun, eh?", "arena_training_melee_intro_2", [
  ]],

  # dlga_arena_training_melee_intro_2:arena_training_melee_intro_reward
  [anyone|plyr, "arena_training_melee_intro_2", [
    (eq, "$arena_reward_asked", 0),
  ], "Is there a reward?", "arena_training_melee_intro_reward", [
    (assign, "$arena_reward_asked", 1),
  ]],

  # dlga_arena_training_melee_intro_reward:arena_training_melee_intro_2
  [anyone, "arena_training_melee_intro_reward", [
    (assign, reg1, arena_tier1_opponents_to_beat),
    (assign, reg11, arena_tier1_prize),
    (assign, reg2, arena_tier2_opponents_to_beat),
    (assign, reg12, arena_tier2_prize),
    (assign, reg3, arena_tier3_opponents_to_beat),
    (assign, reg13, arena_tier3_prize),
    (assign, reg4, arena_tier4_opponents_to_beat),
    (assign, reg14, arena_tier4_prize),
    (assign, reg15, arena_grand_prize),
  ], "There is, actually. Some of the wealthy townsmen offer prizes for those fighters who show great skill in the fights. If you can beat {reg1} opponents before going down, you'll earn {reg11} denars. You'll get {reg12} denars for striking down at least {reg2} opponents, {reg13} denars if you can defeat {reg3} opponents, and {reg14} denars if you can survive long enough to beat {reg4} opponents. If you can manage to be the last {man/fighter} standing, you'll earn the great prize of the fights, {reg15} denars. Sounds good, eh?", "arena_training_melee_intro_2", [
    (assign, "$arena_tournaments_asked", 1),
  ]],

  # dlga_arena_training_melee_explain_reward:arena_master_melee_pretalk
  [anyone, "arena_training_melee_explain_reward", [
    (assign, reg1, arena_tier1_opponents_to_beat),
    (assign, reg11, arena_tier1_prize),
    (assign, reg2, arena_tier2_opponents_to_beat),
    (assign, reg12, arena_tier2_prize),
    (assign, reg3, arena_tier3_opponents_to_beat),
    (assign, reg13, arena_tier3_prize),
    (assign, reg4, arena_tier4_opponents_to_beat),
    (assign, reg14, arena_tier4_prize),
    (assign, reg15, arena_grand_prize),
  ], "Some of the wealthy townsmen offer prizes for those fighters who show great skill in the fights. If you can beat {reg1} opponents before going down, you'll earn {reg11} denars. You'll get {reg12} denars for striking down at least {reg2} opponents, {reg13} denars if you can defeat {reg3} opponents, and {reg14} denars if you can survive long enough to beat {reg4} opponents. If you can manage to be the last {man/fighter} standing, you'll earn the great prize of the fights, {reg15} denars. Sounds good, eh?", "arena_master_melee_pretalk", [
  ]],

  # dlga_arena_training_melee_intro_2:arena_training_melee_intro_3
  [anyone|plyr, "arena_training_melee_intro_2", [
  ], "Can I join too?", "arena_training_melee_intro_3", [
  ]],

  # dlga_arena_training_melee_intro_3:arena_master_melee_talk
  [anyone, "arena_training_melee_intro_3", [
  ], "Ha ha. You would have to be out of your mind not to. Of course. The melee fights are open to all. Actually there is going to be a fight soon. You can go and hop in if you want to.", "arena_master_melee_talk", [
  ]],

  # dlga_start:arena_master_intro_1
  [anyone, "start", [
    (store_conversation_troop, reg1),
    (is_between, reg1, arena_masters_begin, arena_masters_end),
    (eq, "$g_talk_troop_met", 0),
  ], "Hello. You seem to be new here. Care to share your name?", "arena_master_intro_1", [
  ]],

  # dlga_arena_master_intro_1:arena_master_intro_2
  [anyone|plyr, "arena_master_intro_1", [
  ], "I am {playername}.", "arena_master_intro_2", [
  ]],

  # dlga_arena_master_intro_2:arena_master_pre_talk
  [anyone, "arena_master_intro_2", [
    (store_encountered_party, reg2),
    (str_store_party_name, s1, reg2),
  ], "Well met {playername}. I am the master of the tournaments here at {s1}. Talk to me if you want to join the fights.", "arena_master_pre_talk", [
  ]],

  # dlga_start:arena_master_fight_result
  [anyone|auto_proceed, "start", [
    (store_conversation_troop, reg1),
    (is_between, reg1, arena_masters_begin, arena_masters_end),
    (eq, "$last_training_fight_town", "$current_town"),
    (store_current_hours, ":cur_hours"),
    (val_add, ":cur_hours", -4),
    (neg|ge, ":cur_hours", "$training_fight_time"),
  ], ".", "arena_master_fight_result", [
    (assign, "$arena_reward_asked", 0),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (eq, "$g_arena_training_kills", 0),
  ], "Ha-ha, that's quite the bruise you're sporting. But don't worry; everybody gets trounced once in awhile. The important thing is to pick yourself up, dust yourself off and keep fighting. That's what champions do.", "arena_master_pre_talk", [
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.1
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (neg|ge, "$g_arena_training_kills", 3),
    (assign, reg8, "$g_arena_training_kills"),
  ], "Hey, you managed to take down {reg8} opponents. Not bad. But that won't bring you any prize money. Now, if I were you, I would go back there and show everyone what I can do...", "arena_master_pre_talk", [
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.2
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (neg|ge, "$g_arena_training_kills", 6),
    (assign, reg8, "$g_arena_training_kills"),
    (assign, reg10, 5),
  ], "You put up quite a good fight there. Good moves. You definitely show promise. And you earned a prize of {reg10} denars for knocking down {reg8} opponents.", "arena_master_pre_talk", [
    (call_script, "script_troop_add_gold", 0, 5),
    (add_xp_to_troop, 5, trp_player),
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.3
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (neg|ge, "$g_arena_training_kills", 10),
    (assign, reg8, "$g_arena_training_kills"),
    (assign, reg10, 10),
    (assign, reg12, 6),
  ], "That was a good fight you put up there. You managed to take down no less than {reg8} opponents. And of course, you earned a prize money of {reg10} denars.", "arena_master_pre_talk", [
    (call_script, "script_troop_add_gold", 0, 10),
    (add_xp_to_troop, 10, trp_player),
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.4
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (neg|ge, "$g_arena_training_kills", 20),
    (assign, reg8, "$g_arena_training_kills"),
    (assign, reg10, 25),
  ], "Your performance was amazing! You are without doubt a very skilled fighter. Not everyone can knock down {reg8} people in the fights. Of course you deserve a prize with that performance: {reg10} denars. Nice, eh?", "arena_master_pre_talk", [
    (call_script, "script_troop_add_gold", 0, 25),
    (add_xp_to_troop, 10, trp_player),
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.5
  [anyone, "arena_master_fight_result", [
    (eq, "$g_arena_training_won", 0),
    (assign, reg8, "$g_arena_training_kills"),
    (assign, reg10, 60),
  ], "That was damned good fighting, {playername}. You have very good moves, excellent tactics. And you earned a prize of {reg10} denars for knocking down {reg8} opponents.", "arena_master_pre_talk", [
    (call_script, "script_troop_add_gold", 0, 60),
    (add_xp_to_troop, 10, trp_player),
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_arena_master_fight_result:arena_master_pre_talk.6
  [anyone, "arena_master_fight_result", [
    (assign, reg10, 250),
  ], "Congratulations champion! Your fight there was something to remember! You managed to be the last fighter standing beating down everyone else. And of course you won the grand prize of the fights: {reg10} denars.", "arena_master_pre_talk", [
    (call_script, "script_troop_add_gold", 0, 250),
    (add_xp_to_troop, 200, trp_player),
    (assign, "$last_training_fight_town", -1),
  ]],

  # dlga_start:arena_master_pre_talk
  [anyone, "start", [
    (store_conversation_troop, reg1),
    (is_between, reg1, arena_masters_begin, arena_masters_end),
  ], "Hello {playername}. Good to see you again.", "arena_master_pre_talk", [
    (assign, "$arena_reward_asked", 0),
  ]],

  # dlga_arena_master_pre_talk:arena_master_talk
  [anyone, "arena_master_pre_talk", [
  ], "What would you like to do?", "arena_master_talk", [
  ]],

  # dlga_arena_master_talk:arena_master_melee_pretalk
  [anyone|plyr, "arena_master_talk", [
  ], "About the melee fights...", "arena_master_melee_pretalk", [
  ]],

  # dlga_arena_master_talk:arena_master_ask_tournaments
  [anyone|plyr, "arena_master_talk", [
    (eq, "$arena_tournaments_asked", 0),
  ], "Will there be a tournament in nearby towns soon?", "arena_master_ask_tournaments", [
    (assign, "$arena_tournaments_asked", 1),
  ]],

  # dlga_arena_master_talk:close_window
  [anyone|plyr, "arena_master_talk", [
  ], "I need to leave now. Good bye.", "close_window", [
  ]],

  # dlga_arena_master_ask_tournaments:arena_master_talk
  [anyone, "arena_master_ask_tournaments", [
  ], "{reg2?There won't be any tournaments any time soon.:{reg1?Tournaments are:A tournament is} going to be held at {s15}.}", "arena_master_talk", [
    (assign, ":num_tournaments", 0),
    (try_for_range_backwards, ":town_no", p_town_1, p_castle_1),
      (party_slot_ge, ":town_no", slot_town_has_tournament, 1),
      (val_add, ":num_tournaments", 1),
      (try_begin),
        (eq, ":num_tournaments", 1),
        (str_store_party_name, s15, ":town_no"),
      (else_try),
        (str_store_party_name, s16, ":town_no"),
        (eq, ":num_tournaments", 2),
        (str_store_string, s15, "@{s16} and {s15}"),
      (else_try),
        (str_store_string, s15, "@{s16}, {s15}"),
      (try_end),
    (try_end),
    (try_begin),
      (eq, ":num_tournaments", 0),
      (assign, reg2, 1),
    (else_try),
      (assign, reg2, 0),
      (store_sub, reg1, ":num_tournaments", 1),
    (try_end),
  ]],

  # dlga_arena_master_melee_pretalk:arena_master_melee_talk
  [anyone, "arena_master_melee_pretalk", [
  ], "There will be a fight here soon. You can go and jump in if you like.", "arena_master_melee_talk", [
  ]],

  # dlga_arena_master_melee_talk:close_window
  [anyone|plyr, "arena_master_melee_talk", [
  ], "Good. That's what I am going to do.", "close_window", [
    (assign, "$last_training_fight_town", "$current_town"),
    (store_current_hours, "$training_fight_time"),
    (assign, "$g_mt_mode", 1),
    (party_get_slot, ":arena", "$current_town", slot_town_arena),
    (modify_visitors_at_site, ":arena"),
    (reset_visitors),
    (store_random_in_range, "$g_player_entry_point", 32, 40),
    (set_visitor, "$g_player_entry_point", "trp_player"),
    (try_begin),
      (eq, "$current_town", p_town_19),
      (set_jump_mission, mst_arena_melee_fight_necropolis),
    (else_try),
      (set_jump_mission, mst_arena_melee_fight),
    (try_end),
    (jump_to_scene, ":arena"),
  ]],

  # dlga_arena_master_melee_talk:arena_master_melee_reject
  [anyone|plyr, "arena_master_melee_talk", [
  ], "Thanks. But I will give my bruises some time to heal.", "arena_master_melee_reject", [
  ]],

  # dlga_arena_master_melee_reject:arena_master_pre_talk
  [anyone, "arena_master_melee_reject", [
  ], "Good {man/girl}. That's clever of you.", "arena_master_pre_talk", [
  ]],

  # dlga_arena_master_melee_talk:arena_training_melee_explain_reward
  [anyone|plyr, "arena_master_melee_talk", [
    (eq, "$arena_reward_asked", 0),
  ], "Actually, can you tell me about the rewards again?", "arena_training_melee_explain_reward", [
    (assign, "$arena_reward_asked", 1),
  ]],

  # dlga_start:galeas_talk
  [trp_galeas, "start", [
  ], "Hello {boy/girl}. If you have any prisoners, I will be happy to buy them from you.", "galeas_talk", [
  ]],

  # dlga_galeas_talk:galeas_sell_prisoners
  [trp_galeas|plyr, "galeas_talk", [
    (store_num_regular_prisoners, reg0),
    (ge, reg0, 1),
  ], "Then you'd better bring your purse. I have got prisoners to sell.", "galeas_sell_prisoners", [
  ]],

  # dlga_galeas_talk:close_window
  [trp_galeas|plyr, "galeas_talk", [
  ], "Not this time. Good-bye.", "close_window", [
  ]],

  # dlga_galeas_sell_prisoners:galeas_sell_prisoners_2
  [trp_galeas, "galeas_sell_prisoners", [
  ], "Let me see what you have...", "galeas_sell_prisoners_2", [
    (change_screen_trade_prisoners),
  ]],

  # dlga_galeas_sell_prisoners_2:close_window
  [trp_galeas, "galeas_sell_prisoners_2", [
  ], "You take more prisoners, bring them to me. I will pay well.", "close_window", [
  ]],

  # dlga_start:bandit_introduce
  [pt_mountain_bandits|party_tpl|auto_proceed, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (encountered_party_is_attacker),
  ], "Warning: This line should never display.", "bandit_introduce", [
  ]],

  # dlga_start:bandit_introduce
  [pt_forest_bandits|party_tpl|auto_proceed, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (encountered_party_is_attacker),
  ], "Warning: This line should never display.", "bandit_introduce", [
  ]],

  # dlga_bandit_introduce:bandit_talk
  [anyone, "bandit_introduce", [
    (store_random_in_range, ":rand", 11, 15),
    (str_store_string, s11, "@I can smell a fat purse a mile away. Methinks yours could do with some lightening, eh?"),
    (str_store_string, s12, "@Why, it be another traveller, chance met upon the road! I should warn you, country here's a mite dangerous for a good {fellow/woman} like you. But for a small donation my boys and I'll make sure you get rightways to your destination, eh?"),
    (str_store_string, s13, "@Well well, look at this! You'd best start coughing up some silver, friend, or me and my boys'll have to break you."),
    (str_store_string, s14, "@There's a toll for passin' through this land, payable to us, so if you don't mind we'll just be collectin' our due from your purse..."),
    (str_store_string_reg, s5, ":rand"),
  ], "{s5}", "bandit_talk", [
    (play_sound, "snd_encounter_bandits"),
  ]],

  # dlga_bandit_talk:close_window
  [anyone|plyr, "bandit_talk", [
  ], "I'll give you nothing but cold steel, you scum!", "close_window", [
    (encounter_attack),
  ]],

  # dlga_bandit_talk:bandit_barter
  [anyone|plyr, "bandit_talk", [
  ], "There's no need to fight. I can pay for free passage.", "bandit_barter", [
  ]],

  # dlga_bandit_barter:bandit_barter_2
  [anyone, "bandit_barter", [
    (store_relation, ":bandit_relation", "fac_player_faction", "$g_encountered_party_faction"),
    (ge, ":bandit_relation", -50),
    (store_mul, "$bandit_tribute", ":bandit_relation", ":bandit_relation"),
    (val_div, "$bandit_tribute", 70),
    (val_add, "$bandit_tribute", 100),
    (val_mul, "$bandit_tribute", 10),
    (assign, reg5, "$bandit_tribute"),
  ], "Silver without blood, that's our favourite kind. Pay us {reg5} denars and we'll let you be on your way.", "bandit_barter_2", [
  ]],

  # dlga_bandit_barter_2:bandit_barter_3a
  [anyone|plyr, "bandit_barter_2", [
    (store_troop_gold, reg2),
    (ge, reg2, "$bandit_tribute"),
    (assign, reg5, "$bandit_tribute"),
  ], "Very well, take it.", "bandit_barter_3a", [
    (troop_remove_gold, trp_player, "$bandit_tribute"),
  ]],

  # dlga_bandit_barter_2:bandit_barter_3b
  [anyone|plyr, "bandit_barter_2", [
  ], "I don't have that much money with me", "bandit_barter_3b", [
  ]],

  # dlga_bandit_barter_3b:close_window
  [anyone, "bandit_barter_3b", [
  ], "That's too bad. I guess we'll just have to sell you into slavery. Take {him/her}, lads!", "close_window", [
    (encounter_attack),
  ]],

  # dlga_bandit_barter:close_window
  [anyone, "bandit_barter", [
  ], "Hey, I've heard of you! You slaughter us freebooters like dogs, and now you expect us to let you go for a few stinking coins? Forget it. You gave us no quarter, and you'll get none from us.", "close_window", [
  ]],

  # dlga_bandit_barter_3a:close_window
  [anyone, "bandit_barter_3a", [
  ], "Heh, that wasn't so hard, was it? All right, we'll let you go now. Be off.", "close_window", [
    (store_current_hours, ":protected_until"),
    (val_add, ":protected_until", 72),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, ":protected_until"),
    (party_ignore_player, "$g_encountered_party", 72),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:bandit_meet
  [anyone, "start", [
    (this_or_next|eq, "$g_encountered_party_template", 39),
    (eq, "$g_encountered_party_template", 38),
  ], "Eh? What is it?", "bandit_meet", [
  ]],

  # dlga_bandit_meet:bandit_attack
  [anyone|plyr, "bandit_meet", [
  ], "Your luck has run out, wretch. Prepare to die!", "bandit_attack", [
    (store_relation, ":bandit_relation", "fac_player_faction", "$g_encountered_party_faction"),
    (val_sub, ":bandit_relation", 3),
    (val_max, ":bandit_relation", -100),
    (set_relation, "fac_player_faction", "$g_encountered_party_faction", ":bandit_relation"),
    (party_ignore_player, "$g_encountered_party", 0),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, 0),
  ]],

  # dlga_bandit_attack:close_window
  [anyone, "bandit_attack", [
    (store_random_in_range, ":rand", 11, 15),
    (str_store_string, s11, "@Another fool come to throw {him/her}self on my weapon, eh? Fine, let's fight!"),
    (str_store_string, s12, "@We're not afraid of you, {sirrah/wench}. Time to bust some heads!"),
    (str_store_string, s13, "@That was a mistake. Now I'm going to have to make your death long and painful."),
    (str_store_string, s14, "@Brave words. Let's see you back them up with deeds, cur!"),
    (str_store_string_reg, s5, ":rand"),
  ], "{s5}", "close_window", [
  ]],

  # dlga_bandit_meet:close_window
  [anyone|plyr, "bandit_meet", [
  ], "Never mind, I have no business with you.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:troublesome_bandits_intro_1
  [pt_troublesome_bandits|party_tpl, "start", [
    (quest_slot_eq, qst_troublesome_bandits, slot_quest_target_party, "$g_encountered_party"),
  ], "This must be your unlucky day indeed. We are the baddest guys you could have run into in these parts...", "troublesome_bandits_intro_1", [
  ]],

  # dlga_troublesome_bandits_intro_1:troublesome_bandits_intro_2
  [anyone|plyr, "troublesome_bandits_intro_1", [
  ], "Heh. For me, you are nothing more than walking money bags. A merchant in {s1} offered me good money for your heads.", "troublesome_bandits_intro_2", [
    (quest_get_slot, ":giver_center", qst_troublesome_bandits, slot_quest_giver_center),
    (str_store_party_name, s1, ":giver_center"),
  ]],

  # dlga_troublesome_bandits_intro_2:close_window
  [anyone, "troublesome_bandits_intro_2", [
  ], "A bounty hunter! ... I hate bounty hunters! Kill {him/her}! Kill {him/her} now!", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:disbanded_troop_ask
  [pt_rescued_prisoners|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
  ], "Do you want us to follow you?", "disbanded_troop_ask", [
  ]],

  # dlga_disbanded_troop_ask:disbanded_troop_join
  [anyone|plyr, "disbanded_troop_ask", [
  ], "Yes. Let us ride together.", "disbanded_troop_join", [
  ]],

  # dlga_disbanded_troop_ask:close_window
  [anyone|plyr, "disbanded_troop_ask", [
  ], "No. Not at this time.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_disbanded_troop_join:close_window
  [anyone, "disbanded_troop_join", [
    (neg|party_can_join),
  ], "Unfortunately. You do not have room in your party for us.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_disbanded_troop_join:close_window.1
  [anyone, "disbanded_troop_join", [
  ], "We are at your command.", "close_window", [
    (party_join),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:enemy_talk_1
  [pt_enemy|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
  ], "You will not capture me again. Not this time.", "enemy_talk_1", [
  ]],

  # dlga_enemy_talk_1:enemy_talk_2
  [pt_enemy|plyr|party_tpl, "enemy_talk_1", [
  ], "You don't have a chance against me. Give up.", "enemy_talk_2", [
  ]],

  # dlga_enemy_talk_2:close_window
  [pt_enemy|party_tpl, "enemy_talk_2", [
  ], "I will give up when you are dead!", "close_window", [
    (encounter_attack),
  ]],

  # dlga_sell_prisoner_outlaws:sell_prisoner_outlaws
  [anyone, "sell_prisoner_outlaws", [
    (store_troop_kind_count, 0, 248),
    (ge, reg0, 1),
    (assign, reg1, reg0),
    (val_mul, reg1, 10),
    (val_mul, reg2, reg0),
    (val_mul, reg2, 10),
  ], "Hmmm. 10 denars for each looter makes {reg1} denars for all {reg0} of them.", "sell_prisoner_outlaws", [
    (call_script, "script_troop_add_gold", 0, reg1),
    (add_xp_to_troop, reg2),
    (remove_member_from_party, trp_looter),
  ]],

  # dlga_sell_prisoner_outlaws:sell_prisoner_outlaws.1
  [anyone, "sell_prisoner_outlaws", [
    (store_troop_kind_count, 0, 249),
    (ge, reg0, 1),
    (assign, reg1, reg0),
    (val_mul, reg1, 20),
    (assign, reg2, reg0),
    (val_mul, reg2, 20),
  ], "Let me see. You've brought {reg0} bandits, so 20 denars for each comes up to {reg1} denars.", "sell_prisoner_outlaws", [
    (call_script, "script_troop_add_gold", 0, reg1),
    (add_xp_to_troop, reg2),
    (remove_member_from_party, trp_bandit),
  ]],

  # dlga_sell_prisoner_outlaws:sell_prisoner_outlaws.2
  [anyone, "sell_prisoner_outlaws", [
    (store_troop_kind_count, 0, 250),
    (ge, reg0, 1),
    (assign, reg1, reg0),
    (val_mul, reg1, 30),
    (assign, reg2, reg0),
    (val_mul, reg2, 30),
  ], "Well well, you've captured {reg0} brigands. Each one is worth 30 denars, so I'll give you {reg1} for them in total.", "sell_prisoner_outlaws", [
    (call_script, "script_troop_add_gold", 0, reg1),
    (add_xp_to_troop, reg2),
    (remove_member_from_party, trp_brigand),
  ]],

  # dlga_sell_prisoner_outlaws:close_window
  [anyone, "sell_prisoner_outlaws", [
  ], "I suppose that'll be all, then.", "close_window", [
  ]],

  # dlga_prisoner_chat:prisoner_chat_2
  [anyone|plyr, "prisoner_chat", [
  ], "Do not try running away or trying something stupid. I will be watching you.", "prisoner_chat_2", [
  ]],

  # dlga_prisoner_chat_2:close_window
  [anyone, "prisoner_chat_2", [
  ], "No, I swear I won't.", "close_window", [
  ]],

  # dlga_start:town_merchant_talk
  [anyone, "start", [
    (party_slot_eq, "$current_town", slot_town_lord, 0),
    (this_or_next|is_between, "$g_talk_troop", trp_town_1_weaponsmith, trp_town_1_tavernkeeper),
    (this_or_next|is_between, "$g_talk_troop", trp_town_1_armorer, trp_town_1_weaponsmith),
    (is_between, "$g_talk_troop", trp_town_1_horse_merchant, trp_town_1_mayor),
  ], "Greetings, {your lordship/my lady}. How can I serve you today?", "town_merchant_talk", [
  ]],

  # dlga_start:town_merchant_talk.1
  [anyone, "start", [
    (this_or_next|is_between, "$g_talk_troop", trp_town_1_weaponsmith, trp_town_1_tavernkeeper),
    (this_or_next|is_between, "$g_talk_troop", trp_town_1_armorer, trp_town_1_weaponsmith),
    (is_between, "$g_talk_troop", trp_town_1_horse_merchant, trp_town_1_mayor),
  ], "Good day. What can I do for you?", "town_merchant_talk", [
  ]],

  # dlga_town_merchant_talk:trade_requested_weapons
  [anyone|plyr, "town_merchant_talk", [
    (is_between, "$g_talk_troop", trp_town_1_weaponsmith, trp_town_1_tavernkeeper),
  ], "I want to buy a new weapon. Show me your wares.", "trade_requested_weapons", [
  ]],

  # dlga_town_merchant_talk:trade_requested_armor
  [anyone|plyr, "town_merchant_talk", [
    (is_between, "$g_talk_troop", trp_town_1_armorer, trp_town_1_weaponsmith),
  ], "I am looking for some equipment. Show me what you have.", "trade_requested_armor", [
  ]],

  # dlga_town_merchant_talk:trade_requested_horse
  [anyone|plyr, "town_merchant_talk", [
    (is_between, "$g_talk_troop", trp_town_1_horse_merchant, trp_town_1_mayor),
  ], "I am thinking of buying a horse.", "trade_requested_horse", [
  ]],

  # dlga_trade_requested_weapons:merchant_trade
  [anyone, "trade_requested_weapons", [
  ], "Ah, yes {sir/madam}. These arms are the best you'll find anywhere.", "merchant_trade", [
    (change_screen_trade),
  ]],

  # dlga_trade_requested_armor:merchant_trade
  [anyone, "trade_requested_armor", [
  ], "Of course, {sir/madam}. You won't find better quality armour than these in all Calradia.", "merchant_trade", [
    (change_screen_trade),
  ]],

  # dlga_trade_requested_horse:merchant_trade
  [anyone, "trade_requested_horse", [
  ], "You have a fine eye for horses, {sir/madam}. You won't find better beasts than these anywhere else.", "merchant_trade", [
    (change_screen_trade),
  ]],

  # dlga_merchant_trade:town_merchant_talk
  [anyone, "merchant_trade", [
  ], "Anything else?", "town_merchant_talk", [
  ]],

  # dlga_town_merchant_talk:merchant_gossip
  [anyone|plyr, "town_merchant_talk", [
  ], "Tell me. What are people talking about these days?", "merchant_gossip", [
  ]],

  # dlga_merchant_gossip:town_merchant_talk
  [anyone, "merchant_gossip", [
  ], "Well, nothing new lately. Prices, weather, the war, the same old things.", "town_merchant_talk", [
  ]],

  # dlga_town_merchant_talk:close_window
  [anyone|plyr, "town_merchant_talk", [
  ], "Good-bye.", "close_window", [
  ]],

  # dlga_start:town_dweller_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (is_between, "$g_talk_troop", trp_town_walker_1, trp_infected1walker),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "My {lord/lady}?", "town_dweller_talk", [
    (assign, "$welfare_inquired", 0),
    (assign, "$rumors_inquired", 0),
    (assign, "$info_inquired", 0),
  ]],

  # dlga_start:town_dweller_talk.1
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (is_between, "$g_talk_troop", trp_town_walker_1, trp_infected1walker),
  ], "Good day, {sir/madam}.", "town_dweller_talk", [
    (assign, "$welfare_inquired", 0),
    (assign, "$rumors_inquired", 0),
    (assign, "$info_inquired", 0),
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_fugitive
  [anyone|plyr, "town_dweller_talk", [
    (check_quest_active, "qst_hunt_down_fugitive"),
    (neg|check_quest_concluded, qst_hunt_down_fugitive),
    (quest_slot_eq, qst_hunt_down_fugitive, slot_quest_target_center, "$current_town"),
    (quest_get_slot, ":quest_target_dna", qst_hunt_down_fugitive, slot_quest_target_dna),
    (call_script, "script_get_name_from_dna_to_s50", ":quest_target_dna"),
    (str_store_string, s4, s50),
  ], "I am looking for a man by the name of {s4}. I was told he may be hiding here.", "town_dweller_ask_fugitive", [
  ]],

  # dlga_town_dweller_ask_fugitive:close_window
  [anyone, "town_dweller_ask_fugitive", [
  ], "Strangers come and go to our village, {sir/madam}. If he is hiding here, you will surely find him if you look around.", "close_window", [
  ]],

  # dlga_town_dweller_talk:town_dweller_quest_meet_spy_in_enemy_town_ask_item
  [anyone|plyr, "town_dweller_talk", [
    (eq, 1, 0),
    (check_quest_active, "qst_meet_spy_in_enemy_town"),
    (neg|check_quest_succeeded, qst_meet_spy_in_enemy_town),
    (quest_slot_eq, qst_meet_spy_in_enemy_town, slot_quest_target_center, "$current_town"),
    (str_store_item_name, s5, "$spy_item_worn"),
  ], "Pardon me, but is that a {s5} you're wearing?", "town_dweller_quest_meet_spy_in_enemy_town_ask_item", [
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town_ask_item:town_dweller_talk
  [anyone, "town_dweller_quest_meet_spy_in_enemy_town_ask_item", [
    (str_store_item_name, s5, "$spy_item_worn"),
    (try_begin),
      (troop_has_item_equipped, "$g_talk_troop", "$spy_item_worn"),
      (str_store_string, s6, "@A {s5}? Well... Yes, I suppose it is. What a strange thing to ask."),
    (else_try),
      (str_store_string, s6, "@Eh? No, it most certainly is not a {s5}. I'd start questioning my eyesight if I were you."),
    (try_end),
  ], "{s6}", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_talk:town_dweller_quest_meet_spy_in_enemy_town
  [anyone|plyr|repeat_for_100, "town_dweller_talk", [
    (store_repeat_object, ":repeat_object"),
    (neg|ge, ":repeat_object", 4),
    (check_quest_active, "qst_meet_spy_in_enemy_town"),
    (neg|check_quest_succeeded, qst_meet_spy_in_enemy_town),
    (quest_slot_eq, qst_meet_spy_in_enemy_town, slot_quest_target_center, "$current_town"),
    (store_add, ":sum_val", ":repeat_object", "str_secret_sign_1"),
    (str_store_string, s4, ":sum_val"),
  ], "{s4}", "town_dweller_quest_meet_spy_in_enemy_town", [
    (store_repeat_object, ":repeat_object"),
    (assign, "$temp", ":repeat_object"),
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town:town_dweller_quest_meet_spy_in_enemy_town_know
  [anyone, "town_dweller_quest_meet_spy_in_enemy_town", [
    (call_script, "script_agent_get_town_walker_details", "$g_talk_agent"),
    (assign, ":walker_type", reg0),
    (eq, ":walker_type", walkert_spy),
    (quest_get_slot, ":secret_sign", qst_meet_spy_in_enemy_town, slot_quest_target_amount),
    (val_sub, ":secret_sign", "str_secret_sign_1"),
    (eq, ":secret_sign", "$temp"),
    (store_add, ":countersign", ":secret_sign", "str_countersign_1"),
    (str_store_string, s4, ":countersign"),
  ], "{s4}", "town_dweller_quest_meet_spy_in_enemy_town_know", [
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town:town_dweller_quest_meet_spy_in_enemy_town_dont_know
  [anyone, "town_dweller_quest_meet_spy_in_enemy_town", [
  ], "Eh? What kind of gibberish is that?", "town_dweller_quest_meet_spy_in_enemy_town_dont_know", [
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town_dont_know:close_window
  [anyone|plyr, "town_dweller_quest_meet_spy_in_enemy_town_dont_know", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town_know:town_dweller_quest_meet_spy_in_enemy_town_chat
  [anyone|plyr, "town_dweller_quest_meet_spy_in_enemy_town_know", [
    (quest_get_slot, ":giver_troop", qst_meet_spy_in_enemy_town, slot_quest_giver_troop),
    (str_store_troop_name, s4, ":giver_troop"),
  ], "{s4} sent me to collect your reports. Do you have them with you?", "town_dweller_quest_meet_spy_in_enemy_town_chat", [
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town_chat:town_dweller_quest_meet_spy_in_enemy_town_chat_2
  [anyone, "town_dweller_quest_meet_spy_in_enemy_town_chat", [
    (quest_get_slot, ":giver_troop", qst_meet_spy_in_enemy_town, slot_quest_giver_troop),
    (str_store_troop_name, s4, ":giver_troop"),
  ], "I've been expecting you. Here they are, make sure they reach {s4} intact and without delay.", "town_dweller_quest_meet_spy_in_enemy_town_chat_2", [
    (call_script, "script_succeed_quest", qst_meet_spy_in_enemy_town),
    (call_script, "script_center_remove_walker_type_from_walkers", "$current_town", 3),
  ]],

  # dlga_town_dweller_quest_meet_spy_in_enemy_town_chat_2:close_window
  [anyone|plyr, "town_dweller_quest_meet_spy_in_enemy_town_chat_2", [
  ], "Farewell.", "close_window", [
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_info
  [anyone|plyr, "town_dweller_talk", [
    (party_slot_eq, "$current_town", slot_party_type, spt_village),
    (eq, "$info_inquired", 0),
  ], "What can you tell me about this village?", "town_dweller_ask_info", [
    (assign, "$info_inquired", 1),
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_info.1
  [anyone|plyr, "town_dweller_talk", [
    (party_slot_eq, "$current_town", slot_party_type, spt_town),
    (eq, "$info_inquired", 0),
  ], "What can you tell me about this town?", "town_dweller_ask_info", [
    (assign, "$info_inquired", 1),
  ]],

  # dlga_town_dweller_ask_info:close_window
  [anyone, "town_dweller_ask_info", [
    (str_store_party_name, s5, "$current_town"),
    (assign, reg4, 0),
    (try_begin),
      (party_slot_eq, "$current_town", slot_party_type, spt_town),
      (assign, reg4, 1),
    (try_end),
    (str_store_string, s6, "@This is the {reg4?town:village} of {s5}, {sir/madam}."),
    (str_clear, s10),
    (try_begin),
      (party_slot_eq, "$current_town", slot_town_lord, 0),
      (str_store_string, s10, "@{s6} Our {reg4?town:village} and the surrounding lands belong to you of course, my {lord/lady}."),
    (else_try),
      (party_get_slot, ":town_lord", "$current_town", slot_town_lord),
      (ge, ":town_lord", 0),
      (str_store_troop_name, s7, ":town_lord"),
      (store_troop_faction, ":town_lord_faction", ":town_lord"),
      (str_store_faction_name, s8, ":town_lord_faction"),
      (str_store_string, s10, "@{s6} Our {reg4?town:village} and the surrounding lands belong to {s7} of {s8}."),
    (try_end),
    (str_clear, s5),
    (assign, reg20, 0),
    (try_for_range, ":cur_good", trade_goods_begin, trade_goods_end),
      (store_sub, ":cur_good_slot", ":cur_good", 102),
      (val_add, ":cur_good_slot", slot_town_trade_good_productions_begin),
      (party_get_slot, ":production", "$g_encountered_party", ":cur_good_slot"),
      (ge, ":production", 10),
      (str_store_item_name, s3, ":cur_good"),
      (try_begin),
        (eq, reg20, 0),
        (str_store_string, s5, s3),
      (else_try),
        (eq, reg20, 1),
        (str_store_string, s5, "@{s3} and {s5}"),
      (else_try),
        (str_store_string, s5, "@{s3}, {s5}"),
      (try_end),
      (val_add, reg20, 1),
    (try_end),
    (str_store_string, s11, "@{reg20?We mostly produce {s5} here:We don't produce much here these days}. If you would like to learn more, you can speak with our {reg4?guildmaster:village elder}. He is nearby, right over there."),
  ], "{s10} {s11}", "close_window", [
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_situation
  [anyone|plyr, "town_dweller_talk", [
    (party_slot_eq, "$current_town", slot_party_type, spt_village),
    (eq, "$welfare_inquired", 0),
  ], "How is life here?", "town_dweller_ask_situation", [
    (assign, "$welfare_inquired", 1),
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_situation
  [anyone|plyr, "town_dweller_talk", [
    (party_slot_eq, "$current_town", slot_party_type, spt_town),
    (eq, "$welfare_inquired", 0),
  ], "How is life here?", "town_dweller_ask_situation", [
    (assign, "$welfare_inquired", 1),
  ]],

  # dlga_town_dweller_ask_situation:town_dweller_poor
  [anyone, "town_dweller_ask_situation", [
    (call_script, "script_agent_get_town_walker_details", "$g_talk_agent"),
    (assign, ":walker_type", reg0),
    (eq, ":walker_type", walkert_needs_money),
    (party_slot_eq, "$current_town", slot_party_type, spt_village),
  ], "Disaster has struck my family, {sir/madam}. A pestilence has ruined the crops on our fields, and my poor children lie at home hungry and sick. My neighbours are too poor themselves to help me.", "town_dweller_poor", [
  ]],

  # dlga_town_dweller_ask_situation:town_dweller_poor.1
  [anyone, "town_dweller_ask_situation", [
    (call_script, "script_agent_get_town_walker_details", "$g_talk_agent"),
    (assign, ":reg0_val", reg0),
    (eq, ":reg0_val", 1),
  ], "My life is miserable, {sir/madam}. I haven't been able to find a job for months, and my poor children go to bed hungry each night. My neighbours are too poor themselves to help me.", "town_dweller_poor", [
  ]],

  # dlga_town_dweller_poor:town_dweller_poor_paid
  [anyone|plyr, "town_dweller_poor", [
    (store_troop_gold, ":gold", trp_player),
    (ge, ":gold", 300),
  ], "Then take these 300 denars. I hope this will help you and your family.", "town_dweller_poor_paid", [
    (troop_remove_gold, trp_player, 300),
  ]],

  # dlga_town_dweller_poor:town_dweller_poor_not_paid
  [anyone|plyr, "town_dweller_poor", [
  ], "Then you must work harder and bear your burden without complaining.", "town_dweller_poor_not_paid", [
  ]],

  # dlga_town_dweller_poor_not_paid:close_window
  [anyone, "town_dweller_poor_not_paid", [
  ], "Yes {sir/madam}. I will do as you say.", "close_window", [
  ]],

  # dlga_town_dweller_poor_paid:close_window
  [anyone, "town_dweller_poor_paid", [
  ], "{My lord/My good lady}.  You are so good and generous. I will tell everyone how you helped us.", "close_window", [
    (call_script, "script_change_player_relation_with_center", "$g_encountered_party", 1),
    (call_script, "script_agent_get_town_walker_details", "$g_talk_agent"),
    (assign, ":walker_no", reg2),
    (call_script, "script_center_set_walker_to_type", "$g_encountered_party", ":walker_no", walkert_needs_money_helped),
  ]],

  # dlga_town_dweller_ask_situation:close_window
  [anyone, "town_dweller_ask_situation", [
    (call_script, "script_agent_get_town_walker_details", "$g_talk_agent"),
    (assign, ":reg0_val", reg0),
    (eq, ":reg0_val", 2),
  ], "Thank you for your kindness {sir/madam}. With your help our lives will be better. I will pray for you everyday.", "close_window", [
  ]],

  # dlga_town_dweller_ask_situation:town_dweller_talk
  [anyone, "town_dweller_ask_situation", [
    (neg|party_slot_ge, "$current_town", slot_town_prosperity, 30),
  ], "Times are hard, {sir/madam}. We work hard all day and yet we go to sleep hungry most nights.", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_ask_situation:town_dweller_talk.1
  [anyone, "town_dweller_ask_situation", [
    (neg|party_slot_ge, "$current_town", slot_town_prosperity, 70),
  ], "Times are hard, {sir/madam}. But we must count our blessings.", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_ask_situation:town_dweller_talk.2
  [anyone, "town_dweller_ask_situation", [
  ], "We are not doing too badly {sir/madam}. We must count our blessings.", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_talk:town_dweller_ask_rumor
  [anyone|plyr, "town_dweller_talk", [
    (eq, "$rumors_inquired", 0),
  ], "What is the latest rumor around here?", "town_dweller_ask_rumor", [
    (assign, "$rumors_inquired", 1),
  ]],

  # dlga_town_dweller_ask_rumor:town_dweller_talk
  [anyone, "town_dweller_ask_rumor", [
    (neg|party_slot_ge, "$current_town", slot_center_player_relation, -5),
  ], "I don't know anything that would be of interest to you.", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_ask_rumor:town_dweller_talk.1
  [anyone, "town_dweller_ask_rumor", [
    (store_mul, ":rumor_id", "$current_town", 197),
    (val_add, ":rumor_id", "$g_talk_agent"),
    (call_script, "script_get_rumor_to_s61", ":rumor_id"),
    (gt, reg0, 0),
  ], "{s61}", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_ask_rumor:town_dweller_talk.2
  [anyone, "town_dweller_ask_rumor", [
  ], "I haven't heard anything interesting lately.", "town_dweller_talk", [
  ]],

  # dlga_town_dweller_talk:close_window
  [anyone|plyr, "town_dweller_talk", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_start:player_castle_guard_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (is_between, "$g_talk_troop", trp_novice_fighter, trp_tournament_master),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "Yes {sir/madam}?", "player_castle_guard_talk", [
  ]],

  # dlga_player_castle_guard_talk:player_castle_guard_talk_2
  [anyone|plyr, "player_castle_guard_talk", [
  ], "How goes the watch, soldier?", "player_castle_guard_talk_2", [
  ]],

  # dlga_player_castle_guard_talk_2:player_castle_guard_talk_3
  [anyone, "player_castle_guard_talk_2", [
  ], "All is quiet {sir/madam}. Nothing to report.", "player_castle_guard_talk_3", [
  ]],

  # dlga_player_castle_guard_talk_3:close_window
  [anyone|plyr, "player_castle_guard_talk_3", [
  ], "Good. Keep your eyes open.", "close_window", [
  ]],

  # dlga_start:close_window.88
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (is_between, "$g_talk_troop", trp_novice_fighter, trp_tournament_master),
    (is_between, "$g_encountered_party_faction", 14, 21),
    (eq, "$players_kingdom", "$g_encountered_party_faction"),
    (troop_slot_ge, trp_player, slot_troop_renown, 100),
    (str_store_party_name, s10, "$current_town"),
  ], "Good day, {sir/madam}. It's nice having you here in {s10}.", "close_window", [
  ]],

  # dlga_start:close_window.89
  [anyone, "start", [
    (eq, "$talk_context", tc_town_talk),
    (is_between, "$g_talk_troop", trp_novice_fighter, trp_tournament_master),
    (is_between, "$g_encountered_party_faction", 14, 21),
  ], "Mind your manners within the walls and we'll have no trouble.", "close_window", [
  ]],

  # dlga_start:hall_guard_talk
  [anyone, "start", [
    (eq, "$talk_context", tc_court_talk),
    (is_between, "$g_talk_troop", trp_novice_fighter, trp_tournament_master),
    (is_between, "$g_encountered_party_faction", 14, 21),
    (party_slot_eq, "$current_town", slot_town_lord, 0),
  ], "Your orders, {my lord/my lady}?", "hall_guard_talk", [
  ]],

  # dlga_start:close_window.90
  [anyone, "start", [
    (eq, "$talk_context", tc_court_talk),
    (is_between, "$g_talk_troop", trp_novice_fighter, trp_tournament_master),
    (is_between, "$g_encountered_party_faction", 14, 21),
  ], "We are not supposed to talk while on guard, {sir/madam}.", "close_window", [
  ]],

  # dlga_hall_guard_talk:hall_guard_duty
  [anyone|plyr, "hall_guard_talk", [
  ], "Stay on duty and let me know if anyone comes to see me.", "hall_guard_duty", [
  ]],

  # dlga_hall_guard_duty:close_window
  [anyone, "hall_guard_duty", [
  ], "Yes, {my lord/my lady}. As you wish.", "close_window", [
  ]],

  # dlga_hall_guard_talk:hall_guard_arrest
  [anyone|plyr, "hall_guard_talk", [
  ], "I want you to arrest this man immediately!", "hall_guard_arrest", [
  ]],

  # dlga_hall_guard_arrest:hall_guard_arrest_2
  [anyone, "hall_guard_arrest", [
  ], "Who do you want arrested {sir/madam}?", "hall_guard_arrest_2", [
  ]],

  # dlga_hall_guard_arrest_2:close_window
  [anyone|plyr, "hall_guard_arrest_2", [
  ], "Ah, never mind my high spirits lads.", "close_window", [
  ]],

  # dlga_hall_guard_arrest_2:close_window.1
  [anyone|plyr, "hall_guard_arrest_2", [
  ], "Forget it. I will find another way to deal with this.", "close_window", [
  ]],

  # dlga_enemy_defeated:close_window
  [anyone, "enemy_defeated", [
  ], "Arggh! I hate this.", "close_window", [
  ]],

  # dlga_party_relieved:close_window
  [anyone, "party_relieved", [
  ], "Thank you for helping us against those bastards.", "close_window", [
  ]],

  # dlga_start:battle_reason_stated.1
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (store_encountered_party, reg5),
    (party_get_template_id, reg7, reg5),
    (eq, reg7, 40),
  ], "I will drink from your skull!", "battle_reason_stated", [
    (play_sound, "snd_encounter_sea_raiders"),
  ]],

  # dlga_start:battle_reason_stated.2
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (store_encountered_party, reg5),
    (party_get_template_id, reg7, reg5),
    (eq, reg7, 71),
    (eq, "$spnemesis", 1),
  ], "Back for more, eh? Do your worst! You always did...", "battle_reason_stated", [
  ]],

  # dlga_start:battle_reason_stated.3
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (store_encountered_party, reg5),
    (party_get_template_id, reg7, reg5),
    (eq, reg7, 71),
    (eq, "$spnemesis", 2),
  ], "Cycles of revenge are inescapable, you know! Unless you die. You first. I insist...", "battle_reason_stated", [
  ]],

  # dlga_start:battle_reason_stated.4
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (store_encountered_party, reg5),
    (party_get_template_id, reg7, reg5),
    (eq, reg7, 71),
    (eq, "$spnemesis", 3),
  ], "So it has come to this. We are playing for keeps, this time. It's either you or me, so it has to be you, pal. It has been real. Now die...", "battle_reason_stated", [
  ]],

  # dlga_member_chat:regular_member_talk
  [anyone, "member_chat", [
  ], "Your orders {sir/madam}?", "regular_member_talk", [
  ]],

  # dlga_regular_member_talk:view_regular_char_requested
  [anyone|plyr, "regular_member_talk", [
  ], "Tell me about yourself", "view_regular_char_requested", [
  ]],

  # dlga_view_regular_char_requested:do_regular_member_view_char
  [anyone, "view_regular_char_requested", [
  ], "Aye {sir/madam}. Let me tell you all there is to know about me.", "do_regular_member_view_char", [
    (change_screen_view_character),
  ]],

  # dlga_do_regular_member_view_char:regular_member_talk
  [anyone, "do_regular_member_view_char", [
  ], "Anything else?", "regular_member_talk", [
  ]],

  # dlga_regular_member_talk:member_chrysalis
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_chrysalis),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_coffinnails"),
    (troop_has_item_equipped, "trp_player", "itm_coffinnails"),
  ], "Infect The Chrysalis", "member_chrysalis", [
  ]],

  # dlga_member_chrysalis:close_window
  [anyone, "member_chrysalis", [
  ], "...", "close_window", [
    (jump_to_menu, "mnu_infectchrysalis"),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_bloodengine
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_bloodengine),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_coffinnails"),
    (troop_has_item_equipped, "trp_player", "itm_coffinnails"),
  ], "Infect Blood Engine", "member_bloodengine", [
  ]],

  # dlga_member_bloodengine:close_window
  [anyone, "member_bloodengine", [
  ], "...", "close_window", [
    (remove_troops_from_companions, trp_bloodengine, 1),
    (troop_join, trp_sludgeengine, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_galatea
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_galatea),
    (eq, "$carpetfinished", 1),
  ], "My silk has been going missing recently...", "member_galatea", [
  ]],

  # dlga_member_galatea:close_window
  [anyone, "member_galatea", [
  ], "I must confess it was I... since you have been so generous to me, I made something for you. Something I saw once in my homeland. I hope you like it...", "close_window", [
    (assign, "$carpetfinished", 2),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (try_begin),
      (ge, ":free_cap", 1),
      (troop_add_item, "trp_player", "itm_flyingcarpet"),
    (else_try),
      (neg|ge, ":free_cap", 1),
      (assign, "$mcoverflow", 1),
      (display_message, "@Overflow! See Camp Menu!"),
    (try_end),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:close_window
  [anyone|plyr, "regular_member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 5),
    (eq, "$g_talk_troop", trp_galatea),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Galatea into pieces. But first I must make five inventory spaces...", "close_window", [
  ]],

  # dlga_regular_member_talk:member_chop4
  [anyone|plyr, "regular_member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 5),
    (eq, "$g_talk_troop", trp_galatea),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Galatea into pieces...", "member_chop4", [
  ]],

  # dlga_member_chop4:close_window
  [trp_galatea, "member_chop4", [
  ], "That look in your eye... just like he looked when - NO!", "close_window", [
    (play_sound, "snd_woman_die"),
    (play_sound, "snd_Clatter"),
    (party_remove_members, 0, 126, 1),
    (troop_add_item, "trp_player", "itm_silverhammer"),
    (troop_add_item, "trp_player", "itm_galateahead"),
    (troop_add_item, "trp_player", "itm_galateabody"),
    (troop_add_item, "trp_player", "itm_galateahands"),
    (troop_add_item, "trp_player", "itm_galateafeet"),
    (assign, "$galatea", 3),
  ]],

  # dlga_regular_member_talk:close_window.1
  [anyone|plyr, "regular_member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 1),
    (eq, "$g_talk_troop", trp_woodnymph),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Wood Nymph into pieces. But first I must make one inventory space...", "close_window", [
  ]],

  # dlga_regular_member_talk:member_chop4.1
  [anyone|plyr, "regular_member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 5),
    (eq, "$g_talk_troop", trp_woodnymph),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Wood Nymph into pieces...", "member_chop4", [
  ]],

  # dlga_member_chop4:close_window.1
  [trp_galatea, "member_chop4", [
  ], "Wait... why-", "close_window", [
    (play_sound, "snd_woman_die"),
    (play_sound, "snd_Clatter"),
    (party_remove_members, 0, 128, 1),
    (troop_add_item, "trp_player", "itm_ghostwood"),
  ]],

  # dlga_regular_member_talk:member_promoteerinys
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_sword_sister),
    (eq, "$antihero", 1),
    (player_has_item, "itm_gold"),
  ], "Promote to Erinys", "member_promoteerinys", [
  ]],

  # dlga_member_promoteerinys:close_window
  [anyone, "member_promoteerinys", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_gold"),
    (remove_troops_from_companions, trp_sword_sister, 1),
    (troop_join, trp_erinys, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promoteassassin
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_mercenary_crossbowman),
    (eq, "$background_answer_3", cb3_assassin),
    (player_has_item, "itm_cartridges"),
  ], "Promote to Assassin", "member_promoteassassin", [
  ]],

  # dlga_member_promoteassassin:close_window
  [anyone, "member_promoteassassin", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_cartridges"),
    (remove_troops_from_companions, trp_mercenary_crossbowman, 1),
    (troop_join, trp_assassin, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promotescavenger
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_acolyteleader),
    (ge, "$necrorank", 2),
    (player_has_item, "itm_soil"),
  ], "Promote to Scavenger", "member_promotescavenger", [
  ]],

  # dlga_member_promotescavenger:close_window
  [anyone, "member_promotescavenger", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_soil"),
    (remove_troops_from_companions, trp_acolyteleader, 1),
    (troop_join, trp_scavengerleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promotenecromancer
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_acolyteleader),
    (ge, "$necrorank", 2),
    (player_has_item, "itm_corpse"),
  ], "Promote to Necromancer", "member_promotenecromancer", [
  ]],

  # dlga_member_promotenecromancer:close_window
  [anyone, "member_promotenecromancer", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_corpse"),
    (remove_troops_from_companions, trp_acolyteleader, 1),
    (troop_join, trp_necromancerleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promotefleshburner
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_necromancerleader),
    (ge, "$necrorank", 3),
    (player_has_item, "itm_oil"),
  ], "Promote to Fleshburner", "member_promotefleshburner", [
  ]],

  # dlga_member_promotefleshburner:close_window
  [anyone, "member_promotefleshburner", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_necromancerleader, 1),
    (troop_join, trp_fleshburnerleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promoteplaguedoctor
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_necromancerleader),
    (ge, "$necrorank", 3),
    (player_has_item, "itm_sulphur"),
  ], "Promote to Plaguedoctor", "member_promoteplaguedoctor", [
  ]],

  # dlga_member_promoteplaguedoctor:close_window
  [anyone, "member_promoteplaguedoctor", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_necromancerleader, 1),
    (troop_join, trp_plaguedoctorleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promotebloodpreserver
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_necromancerleader),
    (ge, "$necrorank", 3),
    (player_has_item, "itm_formaldehyde"),
  ], "Promote to Bloodpreserver", "member_promotebloodpreserver", [
  ]],

  # dlga_member_promotebloodpreserver:close_window
  [anyone, "member_promotebloodpreserver", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_necromancerleader, 1),
    (troop_join, trp_bloodpreserverleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promotehellraiser
  [anyone|plyr, "regular_member_talk", [
    (this_or_next|eq, "$g_talk_troop", trp_fleshburnerleader),
    (this_or_next|eq, "$g_talk_troop", trp_plaguedoctorleader),
    (eq, "$g_talk_troop", trp_bloodpreserverleader),
    (ge, "$necrorank", 4),
    (player_has_item, "itm_book_ouijaboard"),
  ], "Promote to Hellraiser", "member_promotehellraiser", [
  ]],

  # dlga_member_promotehellraiser:close_window
  [anyone, "member_promotehellraiser", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_book_ouijaboard"),
    (try_begin),
      (eq, "$g_talk_troop", trp_fleshburnerleader),
      (remove_troops_from_companions, trp_fleshburnerleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_plaguedoctorleader),
      (remove_troops_from_companions, trp_plaguedoctorleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_bloodpreserverleader),
      (remove_troops_from_companions, trp_bloodpreserverleader, 1),
    (try_end),
    (troop_join, trp_hellraiserleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promoteshadowlord
  [anyone|plyr, "regular_member_talk", [
    (this_or_next|eq, "$g_talk_troop", trp_fleshburnerleader),
    (this_or_next|eq, "$g_talk_troop", trp_plaguedoctorleader),
    (eq, "$g_talk_troop", trp_bloodpreserverleader),
    (ge, "$necrorank", 4),
    (player_has_item, "itm_book_evileye"),
  ], "Promote to Shadowlord", "member_promoteshadowlord", [
  ]],

  # dlga_member_promoteshadowlord:close_window
  [anyone, "member_promoteshadowlord", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_book_evileye"),
    (try_begin),
      (eq, "$g_talk_troop", trp_fleshburnerleader),
      (remove_troops_from_companions, trp_fleshburnerleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_plaguedoctorleader),
      (remove_troops_from_companions, trp_plaguedoctorleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_bloodpreserverleader),
      (remove_troops_from_companions, trp_bloodpreserverleader, 1),
    (try_end),
    (troop_join, trp_shadowlordleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_promoteartificer
  [anyone|plyr, "regular_member_talk", [
    (this_or_next|eq, "$g_talk_troop", trp_fleshburnerleader),
    (this_or_next|eq, "$g_talk_troop", trp_plaguedoctorleader),
    (eq, "$g_talk_troop", trp_bloodpreserverleader),
    (ge, "$necrorank", 4),
    (player_has_item, "itm_book_philosopherstone"),
  ], "Promote to Artificer", "member_promoteartificer", [
  ]],

  # dlga_member_promoteartificer:close_window
  [anyone, "member_promoteartificer", [
  ], "I feel stronger!", "close_window", [
    (troop_remove_item, "trp_player", "itm_book_philosopherstone"),
    (try_begin),
      (eq, "$g_talk_troop", trp_fleshburnerleader),
      (remove_troops_from_companions, trp_fleshburnerleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_plaguedoctorleader),
      (remove_troops_from_companions, trp_plaguedoctorleader, 1),
    (else_try),
      (eq, "$g_talk_troop", trp_bloodpreserverleader),
      (remove_troops_from_companions, trp_bloodpreserverleader, 1),
    (try_end),
    (troop_join, trp_artificerleader, 0),
    (finish_mission),
  ]],

  # dlga_regular_member_talk:member_poppetmaster5
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_poppetmaster5),
    (eq, "$poppetsearch", 4),
  ], "Is your collection complete, Andre?", "member_poppetmaster5", [
  ]],

  # dlga_member_poppetmaster5:close_window
  [anyone, "member_poppetmaster5", [
  ], "Yes! And I thank you! I am more grateful than words... I remember... everything... now. But in this world... this spectral undeath is nearly preferable. You have enlightened me and healed me, and in return, I will give you a very special poppet for your own... Rumplestiltskin will function just like a necromancer's Skin Poppet, and he will also allow you to turn three bushels of Wheat into a bar of Gold! Keep him well...", "close_window", [
    (troop_add_item, "trp_player", "itm_book_rumplestiltskin"),
    (assign, "$poppetsearch", 5),
  ]],

  # dlga_regular_member_talk:member_poppetmaster4
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_poppetmaster4),
    (eq, "$poppetsearch", 3),
  ], "And now?", "member_poppetmaster4", [
  ]],

  # dlga_member_poppetmaster4:close_window
  [anyone, "member_poppetmaster4", [
  ], "Karuta... the brave one. The one who protects... so patient. He waits for me... the air is still and musty where he lies. Dust and sand... everywhere... we have looked for all the others first - he may be feeling neglected... take diamonds with you, as a gift to show he was not forgotten, even for a moment...", "close_window", [
    (assign, "$poppetsearch", 4),
  ]],

  # dlga_regular_member_talk:member_poppetmaster3
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_poppetmaster3),
    (eq, "$poppetsearch", 2),
  ], "Where to now?", "member_poppetmaster3", [
  ]],

  # dlga_member_poppetmaster3:close_window
  [anyone, "member_poppetmaster3", [
  ], "Wickerman is my archangel - so warlike and aggressive. He loves fires... and indeed I feel the warmth of a bonfire, through his woven body... and I smell burning flesh! He will not show himself until he smells blood, so bring some with you...", "close_window", [
    (assign, "$poppetsearch", 3),
  ]],

  # dlga_regular_member_talk:member_poppetmaster2
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_poppetmaster2),
    (eq, "$poppetsearch", 1),
  ], "Where shall we search now?", "member_poppetmaster2", [
  ]],

  # dlga_member_poppetmaster2:close_window
  [anyone, "member_poppetmaster2", [
  ], "Shh! I hear Humerus dancing! The clack-clack of his tiny bones... there... in the lands of the Nords. I see a straw hut through his tiny eyesockets... he loves shiny things! Bring some silver with you, to draw him out...", "close_window", [
    (assign, "$poppetsearch", 2),
  ]],

  # dlga_regular_member_talk:member_poppetmaster1
  [anyone|plyr, "regular_member_talk", [
    (eq, "$g_talk_troop", trp_poppetmaster1),
    (eq, "$poppetsearch", 0),
  ], "Who are you?", "member_poppetmaster1", [
  ]],

  # dlga_member_poppetmaster1:member_poppetmaster1a
  [anyone, "member_poppetmaster1", [
  ], "I? Andre... I... I don't remember anything else at the moment. But I remember my poppets! And the terrible war... those evil men... but the poppets are my soul! And they are lost! They were with me when I followed him through... I was alive then... and then that bright light... and then you. And I followed you too... Help me find them? They are all that I have now... I am weak now, but if you help me I will become of greater and greater use to you...", "member_poppetmaster1a", [
  ]],

  # dlga_member_poppetmaster1a:member_poppetmaster1b
  [anyone|plyr, "member_poppetmaster1a", [
  ], "Where should I start?", "member_poppetmaster1b", [
  ]],

  # dlga_member_poppetmaster1b:close_window
  [anyone, "member_poppetmaster1b", [
  ], "Even now I can hear my beloved Porcelain crying... it is all dark where she lies. She was very far away, and to the northeast... I swear I could hear an echo... she could be underground... take candles with you...", "close_window", [
    (assign, "$poppetsearch", 1),
  ]],

  # dlga_regular_member_talk:close_window.2
  [anyone|plyr, "regular_member_talk", [
  ], "Nothing. Keep moving.", "close_window", [
  ]],

  # dlga_start:party_encounter_hostile_attacker
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (gt, "$encountered_party_hostile", 0),
    (encountered_party_is_attacker),
  ], "You have no chance against us. Surrender now or we will kill you all...", "party_encounter_hostile_attacker", [
    (try_begin),
      (eq, "$g_encountered_party_template", 37),
      (play_sound, "snd_encounter_steppe_bandits"),
    (try_end),
  ]],

  # dlga_party_encounter_hostile_attacker:close_window
  [anyone|plyr, "party_encounter_hostile_attacker", [
  ], "Don't attack! We surrender.", "close_window", [
    (assign, "$g_player_surrenders", 1),
  ]],

  # dlga_party_encounter_hostile_attacker:close_window.1
  [anyone|plyr, "party_encounter_hostile_attacker", [
  ], "We will fight you to the end!", "close_window", [
  ]],

  # dlga_start:party_encounter_hostile_defender
  [anyone, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|encountered_party_is_attacker),
  ], "What do you want?", "party_encounter_hostile_defender", [
  ]],

  # dlga_party_encounter_hostile_defender:party_encounter_hostile_ultimatum_surrender
  [anyone|plyr, "party_encounter_hostile_defender", [
  ], "Surrender or die!", "party_encounter_hostile_ultimatum_surrender", [
  ]],

  # dlga_party_encounter_hostile_ultimatum_surrender:close_window
  [anyone, "party_encounter_hostile_ultimatum_surrender", [
  ], "{s43}", "close_window", [
    (call_script, "script_lord_comment_to_s43", "$g_talk_troop", "str_lord_challenged_default"),
  ]],

  # dlga_party_encounter_hostile_defender:close_window
  [anyone|plyr, "party_encounter_hostile_defender", [
  ], "Nothing. We'll leave you in peace.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:battle_reason_stated.5
  [anyone, "start", [
  ], "Surrender or die. Make your choice", "battle_reason_stated", [
  ]],

  # dlga_battle_reason_stated:close_window
  [anyone|plyr, "battle_reason_stated", [
  ], "I am not afraid of you. I will fight.", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:free
  [anyone, "start", [
  ], "Hello. What can I do for you?", "free", [
  ]],

  # dlga_free:view_char_requested
  [anyone|plyr, "free", [
    (neg|in_meta_mission),
  ], "Tell me about yourself", "view_char_requested", [
  ]],

  # dlga_view_char_requested:view_char
  [anyone, "view_char_requested", [
  ], "Very well, listen to this...", "view_char", [
    (change_screen_view_character),
  ]],

  # dlga_view_char:free
  [anyone, "view_char", [
  ], "Anything else?", "free", [
  ]],

  # dlga_end:close_window
  [anyone|plyr, "end", [
  ], "[Done]", "close_window", [
  ]],

  # dlga_start:threaten_1
  [anyone|plyr, "start", [
  ], "Drop your weapons and surrender if you want to live", "threaten_1", [
  ]],

  # dlga_threaten_1:end
  [anyone, "threaten_1", [
  ], "We will fight you first", "end", [
    (encounter_attack),
  ]],

  # dlga_free:close_window
  [anyone|plyr, "free", [
    (in_meta_mission),
  ], " Good-bye.", "close_window", [
  ]],

  # dlga_free:close_window.1
  [anyone|plyr, "free", [
    (neg|in_meta_mission),
  ], " [Leave]", "close_window", [
  ]],
]
