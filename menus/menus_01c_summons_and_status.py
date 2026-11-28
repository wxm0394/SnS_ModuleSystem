# -*- coding: utf-8 -*-
from header_game_menus import *
from header_parties import *
from header_items import *
from header_mission_templates import *
from header_music import *
from header_terrain_types import *
from module_constants import *
from header_common import *
from header_triggers import *
from ID_items import *
from ID_map_icons import *
from ID_meshes import *
from ID_mission_templates import *
from ID_music import *
from ID_parties import *
from ID_quests import *
from ID_scenes import *
from ID_tableau_materials import *
from ID_troops import *
from header_item_modifiers import *
from header_skills import *
from header_troops import *
from ID_skills import *
from ID_factions import *
from ID_party_templates import *


game_menus = [
  ("camp_action_necronomicon_make_chains", 0, "The Necronomicon describes a set of shackles which, once tempered in oil with a human heart and bones, cannot be broken, except by death...^^Make chains of mephistopheles?^^Ingredients: Oil, Heart, Bones, Iron.^^Equipment: None.", "none", [
  ], [
    ("action_make_chains_yes", [
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_heart"),
    (player_has_item, "itm_bones"),
    (player_has_item, "itm_iron"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_chains_continue"),
    ]),
    ("camp_action_necronomicon_make_chains_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon2"),
    ]),
  ]),

  ("camp_action_necronomicon_make_chains_continue", 0, "You boil oil, a human heart and bones together. You then create a set of iron shackles and temper them in the foul mixture.", "none", [
  ], [
    ("action_make_chains_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_heart"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_add_item, "trp_player", "itm_book_chains"),
    (try_begin),
      (eq, "$chainsofmephistophelesonce", 0),
      (assign, "$chainsofmephistophelesonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_poppet", 0, "The Necronomicon explains how a ragdoll, made from the skin of a human being and stuffed with wool, can be pierced with pins to torment and distract your enemy...^^Make a skin poppet?^^Ingredients: Skin, Brain, Wool, Tools.^^Equipment: None.", "none", [
  ], [
    ("action_make_poppet_yes", [
    (player_has_item, "itm_skin"),
    (player_has_item, "itm_brain"),
    (player_has_item, "itm_wool"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_poppet_continue"),
    ]),
    ("camp_action_necronomicon_make_poppet_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon2"),
    ]),
  ]),

  ("camp_action_necronomicon_make_poppet_continue", 0, "You cut human skin into the rough shape of a man, add a bit of brain to the head and stuff it with wool. You then pierce the doll with six pins to set the enchantment in motion.", "none", [
  ], [
    ("action_make_poppet_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_skin"),
    (troop_remove_item, "trp_player", "itm_brain"),
    (troop_remove_item, "trp_player", "itm_wool"),
    (troop_remove_item, "trp_player", "itm_tools"),
    (troop_add_item, "trp_player", "itm_book_poppet"),
    (try_begin),
      (eq, "$skinpoppetonce", 0),
      (assign, "$skinpoppetonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_artillery", 0, "The Necronomicon goes into great detail abour siege warfare - especially the use of pox-laden sheets, brimstone, shards of pottery, and the corpses of horses, as catapult projectiles...^^Make miasmic artillery?^^Ingredients: Horse Corpse, Sulfuric Acid, Pottery, Linen.^^Equipment: None.", "none", [
  ], [
    ("action_make_artillery_yes", [
    (player_has_item, "itm_horsecorpse"),
    (player_has_item, "itm_sulphur"),
    (player_has_item, "itm_pottery"),
    (player_has_item, "itm_linen"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_artillery_continue"),
    ]),
    ("camp_action_necronomicon_make_artillery_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_make_artillery_continue", 0, "You take a bundle of pox-laden sheets, and fill it with the corpse of a horse that died of rabies, and clay jars filled with sulphuric acid.", "none", [
  ], [
    ("action_make_artillery_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_horsecorpse"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_linen"),
    (troop_add_item, "trp_player", "itm_book_artillery"),
    (try_begin),
      (eq, "$plaguedartilleryonce", 0),
      (assign, "$plaguedartilleryonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_shrunken", 0, "The Necronomicon describes the use of shrunken human heads in dramatic rituals of healing and regeneration...^^Make a shrunken head?^^Ingredients: Death Head, Formaldehyde, Salt, Wood.^^Equipment: None.", "none", [
  ], [
    ("action_make_shrunken_yes", [
    (player_has_item, "itm_deathhead"),
    (player_has_item, "itm_formaldehyde"),
    (player_has_item, "itm_salt"),
    (player_has_item, "itm_wood"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_shrunken_continue"),
    ]),
    ("camp_action_necronomicon_make_shrunken_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_make_shrunken_continue", 0, "You place a ball of wood inside the death head, and sew its eyes and mouth shut. You soak the head in formaldehyde, and then dry it in salt - and grimace as it shrinks down to a small size.", "none", [
  ], [
    ("action_make_shrunken_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_deathhead"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_salt"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_book_shrunkenhead"),
    (try_begin),
      (eq, "$shrunkenheadonce", 0),
      (assign, "$shrunkenheadonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_blackring", 0, "The Necronomicon has an entire chapter devoted to the many killing blows and deadly tricks used by the assassins of the east - including the use of black rings, worn on the shield hand, which contain a poisoned needle...^^Make a black ring?^^Ingredients: Death Feet, Oil, Silver, Tools.^^Equipment: None.", "none", [
  ], [
    ("action_make_blackring_yes", [
    (player_has_item, "itm_deathfeet"),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_silver"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_blackring_continue"),
    ]),
    ("camp_action_necronomicon_make_blackring_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_make_blackring_continue", 0, "You boil the death feet in oil and smelt the resulting putrid mixture with silver into a ring. You anoint a needle with the foulest of venoms, and attach it to a spring mechanism in the ring.", "none", [
  ], [
    ("action_make_blackring_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_deathfeet"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_tools"),
    (troop_add_item, "trp_player", "itm_book_blackring"),
    (try_begin),
      (eq, "$blackringonce", 0),
      (assign, "$blackringonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_dummy", 0, "The Necronomicon describes The Underworld, and the great three-headed beast Cerberus who guards the gate. Only the dead may pass - the living will be slain, and their carcasses set on stakes before the gate, as a warning to living trespassers. This gives you an idea for training your new recruits...^^Make a training dummy?^^Ingredients: Death Body, Tools, Wood.^^Equipment: None.", "none", [
  ], [
    ("action_make_gummy_yes", [
    (player_has_item, "itm_deathbody"),
    (player_has_item, "itm_tools"),
    (player_has_item, "itm_wood"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_dummy_continue"),
    ]),
    ("camp_action_necronomicon_make_dummy_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon"),
    ]),
  ]),

  ("camp_action_necronomicon_make_dummy_continue", 0, "You stake a death body to a wooden cross with long iron spikes, facing forward. That should take some punishment from your troops... and dish out a little as well.", "none", [
  ], [
    ("action_make_dummy_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_deathbody"),
    (troop_remove_item, "trp_player", "itm_tools"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_book_dummy"),
    (try_begin),
      (eq, "$trainingdummyonce", 0),
      (assign, "$trainingdummyonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bonebread", 0, "The Necronomicon lists a recipe for Bread of the Dead - a dense bonemeal bread which is served in the underworld. No doubt you could make use of this recipe in the lands of the living...^^Make bread of the dead?^^Ingredients: Bones, Flour.^^Equipment: None.", "none", [
  ], [
    ("action_make_bonebread_yes", [
    (player_has_item, "itm_flour"),
    (player_has_item, "itm_bones"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bonebread_continue"),
    ]),
    ("action_make_bonebread_yes_baker", [
    (eq, "$background_answer_2", cb2_baker),
    (player_has_item, "itm_flour"),
    (player_has_item, "itm_bones"),
    ], "Baker's Helper: Yes. (Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bonebread_continue_baker"),
    ]),
    ("action_make_bonebread_yes_five", [
    (store_item_kind_count, ":item_count", itm_flour, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_bones, trp_player),
    (ge, ":item_count_2", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bonebread_continue_five"),
    ]),
    ("action_make_bonebread_yes_five_baker", [
    (eq, "$background_answer_2", cb2_baker),
    (store_item_kind_count, ":item_count", itm_flour, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_bones, trp_player),
    (ge, ":item_count_2", 5),
    ], "Baker's Helper: Yes. (x10)(Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bonebread_continue_five_baker"),
    ]),
    ("camp_action_necronomicon_make_bonebread_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon"),
    ]),
  ]),

  ("camp_action_necronomicon_make_bonebread_continue", 0, "You grind human bones into a coarse meal and mix it with flour, then use it to bake a loaf of bread. The smell from the oven is... savory, to say the least.", "none", [
  ], [
    ("action_make_bonebread_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (try_begin),
      (eq, "$bonebreadonce", 0),
      (assign, "$bonebreadonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bonebread_continue_baker", 0, "You grind human bones into a fine meal and mix it with flour, for a good yield, then use it to bake two loaves of bread. The smell from the oven is... savory, to say the least.", "none", [
  ], [
    ("action_make_bonebread_continue_baker", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (try_begin),
      (eq, "$bonebreadonce", 0),
      (assign, "$bonebreadonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bonebread_continue_five", 0, "You grind human bones into a coarse meal and mix it with flour, then use it to bake five loaves of bread. The smell from the oven is... savory, to say the least.", "none", [
  ], [
    ("action_make_bonebread_continue_five", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (try_begin),
      (eq, "$bonebreadonce", 0),
      (assign, "$bonebreadonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bonebread_continue_five_baker", 0, "You grind human bones into a fine meal and mix it with flour, for a good yield, then use it to bake ten loaves of bread. The smell from the oven is... savory, to say the least.", "none", [
  ], [
    ("action_make_bonebread_continue_five_baker", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_bones"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_remove_item, "trp_player", "itm_flour"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (troop_add_item, "trp_player", "itm_bonebread"),
    (try_begin),
      (eq, "$bonebreadonce", 0),
      (assign, "$bonebreadonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_philosopherstone", 0, "The Necronomicon describes the grand achievement of the alchemist, an artifact known as the Philosopher Stone - a necessary artifact, and sometimes an ingredient, for advanced necromancy. It gives its owner power over life and death, and for an offering of blood it can transmute iron into gold...^^Make a philosopher stone?^^Ingredients: Heart, Brain, Diamonds, Gold.^^Equipment: None.", "none", [
  ], [
    ("action_make_philosopherstone_yes", [
    (player_has_item, "itm_heart"),
    (player_has_item, "itm_brain"),
    (player_has_item, "itm_gold"),
    (player_has_item, "itm_diamonds"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_philosopherstone_continue"),
    ]),
    ("camp_action_necronomicon_make_philosopherstone_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_make_philosopherstone_continue", 0, "You smelt blood, brains and gold together until the mixture is bubbling, then pour a bag of diamonds in. The liquid starts to swirl faster and faster until it coalesces into a single blood-red gem, sparkling in the bottom of the pot", "none", [
  ], [
    ("action_make_philosopherstone_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_heart"),
    (troop_remove_item, "trp_player", "itm_brain"),
    (troop_remove_item, "trp_player", "itm_gold"),
    (troop_remove_item, "trp_player", "itm_diamonds"),
    (troop_add_item, "trp_player", "itm_book_philosopherstone"),
    (try_begin),
      (eq, "$philosopherstoneonce", 0),
      (assign, "$philosopherstoneonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned", 0, "The Necronomicon describes how, with the aid of a philosopher stone, burning an undead minion or undead mount with oil will increase its overall speed...^^Burn an undead minion or undead mount?^^Ingredients: Oil, Undead Minion/Mount.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_burned_self_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_self_continue"),
    ]),
    ("action_raise_burned_self_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_self_continue"),
    ]),
    ("action_raise_burned_selfb_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_selfb_continue"),
    ]),
    ("action_raise_burned_selfb_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_selfb_continue"),
    ]),
    ("action_raise_burned_zombie_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue"),
    ]),
    ("action_raise_burned_zombie_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue_five"),
    ]),
    ("action_raise_burned_zombie_yes_ten", [
    (eq, "$background_type", cb_chandler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 10),
    ], "Chandler: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue_ten"),
    ]),
    ("action_raise_burned_revenant_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue"),
    ]),
    ("action_raise_burned_revenant_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue_five"),
    ]),
    ("action_raise_burned_revenant_yes_ten", [
    (eq, "$background_type", cb_chandler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 10),
    ], "Chandler: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue_ten"),
    ]),
    ("action_raise_burned_horror_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue"),
    ]),
    ("action_raise_burned_horror_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue_five"),
    ]),
    ("action_raise_burned_horror_yes_ten", [
    (eq, "$background_type", cb_chandler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 10),
    ], "Chandler: Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue_ten"),
    ]),
    ("action_raise_burned_abomination_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue"),
    ]),
    ("action_raise_burned_abomination_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue_five"),
    ]),
    ("action_raise_burned_abomination_yes_ten", [
    (eq, "$background_type", cb_chandler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Chandler: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue_ten"),
    ]),
    ("action_raise_burnedhorse_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue"),
    ]),
    ("action_raise_burnedhorse_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue_five"),
    ]),
    ("action_raise_burnedhorse_yes_ten", [
    (eq, "$background_type", cb_chandler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_oil"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "Chandler: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue_ten"),
    ]),
    ("action_raise_burned_zombie_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue"),
    ]),
    ("action_raise_burned_zombie_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue_five"),
    ]),
    ("action_raise_burned_zombie_yes_infinity_ten", [
    (eq, "$background_type", cb_chandler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Chandler: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_zombie_continue_ten"),
    ]),
    ("action_raise_burned_revenant_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue"),
    ]),
    ("action_raise_burned_revenant_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue_five"),
    ]),
    ("action_raise_burned_revenant_yes_infinity_ten", [
    (eq, "$background_type", cb_chandler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Chandler: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_revenant_continue_ten"),
    ]),
    ("action_raise_burned_horror_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue"),
    ]),
    ("action_raise_burned_horror_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue_five"),
    ]),
    ("action_raise_burned_horror_yes_infinity_ten", [
    (eq, "$background_type", cb_chandler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Chandler: Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_horror_continue_ten"),
    ]),
    ("action_raise_burned_abomination_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue"),
    ]),
    ("action_raise_burned_abomination_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue_five"),
    ]),
    ("action_raise_burned_abomination_yes_infinity_ten", [
    (eq, "$background_type", cb_chandler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Chandler: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burned_abomination_continue_ten"),
    ]),
    ("action_raise_burnedhorse_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue"),
    ]),
    ("action_raise_burnedhorse_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue_five"),
    ]),
    ("action_raise_burnedhorse_yes_infinity_ten", [
    (eq, "$background_type", cb_chandler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "Chandler: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_burnedhorse_continue_ten"),
    ]),
    ("camp_action_necronomicon_raise_burned_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_self_continue", 0, "You douse yourself in oil, set a torch to yourself, and let the fire burn out, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_self_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (assign, "$deathtype", 2),
    (troop_raise_attribute, trp_player, ca_agility, 3),
    (troop_raise_attribute, trp_player, ca_strength, -1),
    (troop_raise_attribute, trp_player, ca_charisma, -3),
    (troop_raise_attribute, trp_player, ca_intelligence, 1),
    (display_message, "@Agility +3! Intelligence +1! Charisma -3! Strength -1!"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_deathhead", 0),
    (troop_remove_item, "trp_player", "itm_deathbody", 0),
    (troop_remove_item, "trp_player", "itm_deathfeet", 0),
    (troop_remove_item, "trp_player", "itm_deathhands", 0),
    (troop_add_item, "trp_player", "itm_burnedhead", 0),
    (troop_add_item, "trp_player", "itm_burnedbody", 0),
    (troop_add_item, "trp_player", "itm_burnedfeet", 0),
    (troop_add_item, "trp_player", "itm_burnedhands", 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_selfb_continue", 0, "You douse yourself in oil, set a torch to yourself, and let the fire burn out, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_selfb_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (assign, "$deathtype", 2),
    (troop_raise_attribute, trp_player, ca_agility, 3),
    (troop_raise_attribute, trp_player, ca_strength, -1),
    (troop_raise_attribute, trp_player, ca_charisma, -3),
    (troop_raise_attribute, trp_player, ca_intelligence, 1),
    (display_message, "@Agility +3! Intelligence +1! Charisma -3! Strength -1!"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_ghasthead", 0),
    (troop_remove_item, "trp_player", "itm_ghastbody", 0),
    (troop_remove_item, "trp_player", "itm_ghastfeet", 0),
    (troop_remove_item, "trp_player", "itm_ghasthands", 0),
    (troop_add_item, "trp_player", "itm_ghastheadburned", 0),
    (troop_add_item, "trp_player", "itm_ghastbodyburned", 0),
    (troop_add_item, "trp_player", "itm_ghastfeetburned", 0),
    (troop_add_item, "trp_player", "itm_ghasthandsburned", 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_zombie_continue", 0, "You douse a zombie in oil, set a torch to it, and let it burn itself out, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_burned1, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_zombie_continue_five", 0, "You douse five zombies in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_zombie_continue_ten", 0, "You douse ten zombies in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (troop_join, trp_burned1, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_revenant_continue", 0, "You douse a revenant in oil, set a torch to it, and let it burn itself out, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_revenant_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_burned2, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_revenant_continue_five", 0, "You douse five revenants in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_revenant_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_revenant_continue_ten", 0, "You douse ten revenants in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_revenant_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (troop_join, trp_burned2, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_horror_continue", 0, "You douse a horror and its mount in oil, set a torch to it, and let it burn itself out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_horror_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_burned3, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_horror_continue_five", 0, "You douse five horrors and their mounts in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_horror_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_horror_continue_ten", 0, "You douse ten horrors and their mounts in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_horror_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (troop_join, trp_burned3, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_abomination_continue", 0, "You douse an abomination in oil, set a torch to it, and let it burn itself out, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_abomination_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationburned, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_abomination_continue_five", 0, "You douse five abominations in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_abomination_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burned_abomination_continue_ten", 0, "You douse ten abominations in oil, set a torch to them, and let them burn out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burned_abomination_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (troop_join, trp_abominationburned, 0),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burnedhorse_continue", 0, "You douse a death horse in oil, set a torch to it, and let it burn itself out, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_burnedhorse_continue", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burnedhorse_continue_five", 0, "You douse five death horses in oil, set a torch to them, and let them burn themselves out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burnedhorse_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_burnedhorse_continue_ten", 0, "You douse ten death horses in oil, set a torch to them, and let them burn themselves out, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_burnedhorse_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Burning"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (troop_add_item, "trp_player", "itm_burnedhorse"),
    (try_begin),
      (eq, "$burnedonce", 0),
      (assign, "$burnedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid", 0, "The Necronomicon describes how, with the aid of a philosopher stone, boiling an undead minion or undead mount in sulfuric acid will increase its overall defense...^^Boil an undead minion or undead mount?^^Ingredients: Sulfuric Acid, Undead Minion/Mount.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_putrid_self_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_self_continue"),
    ]),
    ("action_raise_putrid_self_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_self_continue"),
    ]),
    ("action_raise_putrid_selfb_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_selfb_continue"),
    ]),
    ("action_raise_putrid_selfb_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_selfb_continue"),
    ]),
    ("action_raise_putrid_zombie_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue"),
    ]),
    ("action_raise_putrid_zombie_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue_five"),
    ]),
    ("action_raise_putrid_zombie_yes_ten", [
    (eq, "$background_answer_3", cb3_student),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 10),
    ], "University Student: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue_ten"),
    ]),
    ("action_raise_putrid_revenant_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue"),
    ]),
    ("action_raise_putrid_revenant_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue_five"),
    ]),
    ("action_raise_putrid_revenant_yes_ten", [
    (eq, "$background_answer_3", cb3_student),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "University Student: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue_ten"),
    ]),
    ("action_raise_putrid_horror_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue"),
    ]),
    ("action_raise_putrid_horror_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue_five"),
    ]),
    ("action_raise_putrid_horror_yes_ten", [
    (eq, "$background_answer_3", cb3_student),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 10),
    ], "University Student: Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue_ten"),
    ]),
    ("action_raise_putrid_abomination_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue"),
    ]),
    ("action_raise_putrid_abomination_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue_five"),
    ]),
    ("action_raise_putrid_abomination_yes_ten", [
    (eq, "$background_answer_3", cb3_student),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 10),
    ], "University Student: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue_ten"),
    ]),
    ("action_raise_putridhorse_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue"),
    ]),
    ("action_raise_putridhorse_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue_five"),
    ]),
    ("action_raise_putridhorse_yes_ten", [
    (eq, "$background_answer_3", cb3_student),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_sulphur"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "University Student: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue_ten"),
    ]),
    ("action_raise_putrid_zombie_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue"),
    ]),
    ("action_raise_putrid_zombie_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue_five"),
    ]),
    ("action_raise_putrid_zombie_yes_infinity_ten", [
    (eq, "$background_answer_3", cb3_student),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 10),
    ], "University Student: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_zombie_continue_ten"),
    ]),
    ("action_raise_putrid_revenant_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue"),
    ]),
    ("action_raise_putrid_revenant_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue_five"),
    ]),
    ("action_raise_putrid_revenant_yes_infinity_ten", [
    (eq, "$background_answer_3", cb3_student),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 10),
    ], "University Student: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_revenant_continue_ten"),
    ]),
    ("action_raise_putrid_horror_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue"),
    ]),
    ("action_raise_putrid_horror_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue_five"),
    ]),
    ("action_raise_putrid_horror_yes_infinity_ten", [
    (eq, "$background_answer_3", cb3_student),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 10),
    ], "Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_horror_continue_ten"),
    ]),
    ("action_raise_putrid_abomination_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue"),
    ]),
    ("action_raise_putrid_abomination_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue_five"),
    ]),
    ("action_raise_putrid_abomination_yes_infinity_ten", [
    (eq, "$background_answer_3", cb3_student),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 10),
    ], "University Student: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putrid_abomination_continue_ten"),
    ]),
    ("action_raise_putridhorse_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue"),
    ]),
    ("action_raise_putridhorse_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue_five"),
    ]),
    ("action_raise_putridhorse_yes_infinity_ten", [
    (eq, "$background_answer_3", cb3_student),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "University Student: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_putridhorse_continue_ten"),
    ]),
    ("camp_action_necronomicon_raise_putrid_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_self_continue", 0, "You boil yourself in sulfuric acid until you become thick and flexible, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_self_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (assign, "$deathtype", 3),
    (troop_raise_attribute, trp_player, ca_strength, 3),
    (troop_raise_attribute, trp_player, ca_charisma, -4),
    (troop_raise_attribute, trp_player, ca_intelligence, 1),
    (display_message, "@Strength +3! Intelligence +1! Charisma -4!"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_deathhead", 0),
    (troop_remove_item, "trp_player", "itm_deathbody", 0),
    (troop_remove_item, "trp_player", "itm_deathfeet", 0),
    (troop_remove_item, "trp_player", "itm_deathhands", 0),
    (troop_add_item, "trp_player", "itm_putridhead", 0),
    (troop_add_item, "trp_player", "itm_putridbody", 0),
    (troop_add_item, "trp_player", "itm_putridfeet", 0),
    (troop_add_item, "trp_player", "itm_putridhands", 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_selfb_continue", 0, "You boil yourself in sulfuric acid until you become thick and flexible, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_selfb_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (assign, "$deathtype", 3),
    (troop_raise_attribute, trp_player, ca_strength, 3),
    (troop_raise_attribute, trp_player, ca_charisma, -4),
    (troop_raise_attribute, trp_player, ca_intelligence, 1),
    (display_message, "@Strength +3! Intelligence +1! Charisma -4!"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_ghasthead", 0),
    (troop_remove_item, "trp_player", "itm_ghastbody", 0),
    (troop_remove_item, "trp_player", "itm_ghastfeet", 0),
    (troop_remove_item, "trp_player", "itm_ghasthands", 0),
    (troop_add_item, "trp_player", "itm_ghastheadputrid", 0),
    (troop_add_item, "trp_player", "itm_ghastbodyputrid", 0),
    (troop_add_item, "trp_player", "itm_ghastfeetputrid", 0),
    (troop_add_item, "trp_player", "itm_ghasthandsputrid", 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_zombie_continue", 0, "You boil a zombie in sulfuric acid until it becomes thick and flexible, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_putrid1, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_zombie_continue_five", 0, "You boil five zombies in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_zombie_continue_ten", 0, "You boil ten zombies in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (troop_join, trp_putrid1, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_revenant_continue", 0, "You boil a revenant in sulfuric acid until it becomes thick and flexible, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_revenant_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_putrid2, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_revenant_continue_five", 0, "You boil five revenants in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_revenant_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_revenant_continue_ten", 0, "You boil ten revenants in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_revenant_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (troop_join, trp_putrid2, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_horror_continue", 0, "You boil a horror and its mount in sulfuric acid until it becomes thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_horror_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_putrid3, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_horror_continue_five", 0, "You boil five horrors and their mounts in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_horror_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_horror_continue_ten", 0, "You boil ten horrors and their mounts in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_horror_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (troop_join, trp_putrid3, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_abomination_continue", 0, "You boil an abomination in sulfuric acid until it becomes thick and flexible, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_abomination_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationputrid, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_abomination_continue_five", 0, "You boil five abominations in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_abomination_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putrid_abomination_continue_ten", 0, "You boil ten abominations in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putrid_abomination_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (troop_join, trp_abominationputrid, 0),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putridhorse_continue", 0, "You boil a death horse in sulfuric acid until it becomes thick and flexible, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_putridhorse_continue", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putridhorse_continue_five", 0, "You boil five death horses in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putridhorse_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_putridhorse_continue_ten", 0, "You boil ten death horses in sulfuric acid until they become thick and flexible, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_putridhorse_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Boiling"),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (troop_add_item, "trp_player", "itm_putridhorse"),
    (try_begin),
      (eq, "$putridonce", 0),
      (assign, "$putridonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved", 0, "The Necronomicon describes how, with the aid of a philosopher stone, embalming an undead minion or undead mount with formaldehyde will increase its overall strength...^^Embalm an undead minion or undead mount?^^Ingredients: Formaldehyde, Undead Minion/Mount.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_preserved_self_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_self_continue"),
    ]),
    ("action_raise_preserved_self_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhead"),
    (player_has_item, "itm_deathhead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathbody"),
    (player_has_item, "itm_deathbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathfeet"),
    (player_has_item, "itm_deathfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_deathhands"),
    (player_has_item, "itm_deathhands"),
    ], "Yourself. (Zombie)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_self_continue"),
    ]),
    ("action_raise_preserved_selfb_yes", [
    (neg|eq, "$alteronce", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_selfb_continue"),
    ]),
    ("action_raise_preserved_selfb_infinity_yes", [
    (neg|eq, "$alteronce", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (eq, "$background_answer_4", cb4_undeath),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthead"),
    (player_has_item, "itm_ghasthead"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastbody"),
    (player_has_item, "itm_ghastbody"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghastfeet"),
    (player_has_item, "itm_ghastfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_ghasthands"),
    (player_has_item, "itm_ghasthands"),
    ], "Yourself. (Abomination)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_selfb_continue"),
    ]),
    ("action_raise_preserved_zombie_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue"),
    ]),
    ("action_raise_preserved_zombie_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue_five"),
    ]),
    ("action_raise_preserved_zombie_yes_ten", [
    (eq, "$background_type", cb_mortician),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 10),
    ], "Mortician: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue_ten"),
    ]),
    ("action_raise_preserved_revenant_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue"),
    ]),
    ("action_raise_preserved_revenant_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue_five"),
    ]),
    ("action_raise_preserved_revenant_yes_ten", [
    (eq, "$background_type", cb_mortician),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 10),
    ], "Mortician: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue_ten"),
    ]),
    ("action_raise_preserved_horror_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue"),
    ]),
    ("action_raise_preserved_horror_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue_five"),
    ]),
    ("action_raise_preserved_horror_yes_ten", [
    (eq, "$background_type", cb_mortician),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 10),
    ], "Mortician: Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue_ten"),
    ]),
    ("action_raise_preserved_abomination_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue"),
    ]),
    ("action_raise_preserved_abomination_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue_five"),
    ]),
    ("action_raise_preserved_abomination_yes_ten", [
    (eq, "$background_type", cb_mortician),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 10),
    ], "Mortician: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue_ten"),
    ]),
    ("action_raise_preservedhorse_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue"),
    ]),
    ("action_raise_preservedhorse_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue_five"),
    ]),
    ("action_raise_preservedhorse_yes_ten", [
    (eq, "$background_type", cb_mortician),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_formaldehyde"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "Mortician: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue_ten"),
    ]),
    ("action_raise_preserved_zombie_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 1),
    ], "Zombie.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue"),
    ]),
    ("action_raise_preserved_zombie_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 5),
    ], "Zombie. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue_five"),
    ]),
    ("action_raise_preserved_zombie_yes_infinity_ten", [
    (eq, "$background_type", cb_mortician),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead1),
    (ge, ":member_count", 10),
    ], "Mortician: Zombie. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_zombie_continue_ten"),
    ]),
    ("action_raise_preserved_revenant_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 1),
    ], "Revenant.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue"),
    ]),
    ("action_raise_preserved_revenant_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 5),
    ], "Revenant. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue_five"),
    ]),
    ("action_raise_preserved_revenant_yes_infinity_ten", [
    (eq, "$background_type", cb_mortician),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead2),
    (ge, ":member_count", 10),
    ], "Mortician: Revenant. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_revenant_continue_ten"),
    ]),
    ("action_raise_preserved_horror_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 1),
    ], "Horror.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue"),
    ]),
    ("action_raise_preserved_horror_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 5),
    ], "Horror. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue_five"),
    ]),
    ("action_raise_preserved_horror_yes_infinity_ten", [
    (eq, "$background_type", cb_mortician),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_undead3),
    (ge, ":member_count", 10),
    ], "Mortician: Horror. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_horror_continue_ten"),
    ]),
    ("action_raise_preserved_abomination_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 1),
    ], "Abomination.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue"),
    ]),
    ("action_raise_preserved_abomination_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 5),
    ], "Abomination. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue_five"),
    ]),
    ("action_raise_preserved_abomination_yes_infinity_ten", [
    (eq, "$background_type", cb_mortician),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_abomination),
    (ge, ":member_count", 10),
    ], "Mortician: Abomination. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preserved_abomination_continue_ten"),
    ]),
    ("action_raise_preservedhorse_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (player_has_item, "itm_deathhorse"),
    ], "Death Horse.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue"),
    ]),
    ("action_raise_preservedhorse_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 5),
    ], "Death Horse. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue_five"),
    ]),
    ("action_raise_preservedhorse_yes_infinity_ten", [
    (eq, "$background_type", cb_mortician),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (store_item_kind_count, ":item_count", itm_deathhorse, trp_player),
    (ge, ":item_count", 10),
    ], "Mortician: Death Horse. (x10)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_preservedhorse_continue_ten"),
    ]),
    ("camp_action_necronomicon_raise_preserved_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon3"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_self_continue", 0, "You replace all of the congealed blood in your veins with formaldehyde, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_self_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (assign, "$deathtype", 4),
    (troop_raise_attribute, trp_player, ca_intelligence, 4),
    (troop_raise_attribute, trp_player, ca_agility, -1),
    (troop_raise_attribute, trp_player, ca_charisma, -3),
    (display_message, "@Intelligence +4! Agility -1! Charisma -3!"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_deathhead", 0),
    (troop_remove_item, "trp_player", "itm_deathbody", 0),
    (troop_remove_item, "trp_player", "itm_deathfeet", 0),
    (troop_remove_item, "trp_player", "itm_deathhands", 0),
    (troop_add_item, "trp_player", "itm_preservedhead", 0),
    (troop_add_item, "trp_player", "itm_preservedbody", 0),
    (troop_add_item, "trp_player", "itm_preservedfeet", 0),
    (troop_add_item, "trp_player", "itm_preservedhands", 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_selfb_continue", 0, "You replace all of the congealed blood in your veins with formaldehyde, using the power of the stone to keep yourself alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_selfb_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (assign, "$deathtype", 4),
    (troop_raise_attribute, trp_player, ca_intelligence, 4),
    (troop_raise_attribute, trp_player, ca_agility, -1),
    (troop_raise_attribute, trp_player, ca_charisma, -3),
    (display_message, "@Intelligence +4! Agility -1! Charisma -3!"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_ghasthead", 0),
    (troop_remove_item, "trp_player", "itm_ghastbody", 0),
    (troop_remove_item, "trp_player", "itm_ghastfeet", 0),
    (troop_remove_item, "trp_player", "itm_ghasthands", 0),
    (troop_add_item, "trp_player", "itm_ghastheadpreserved", 0),
    (troop_add_item, "trp_player", "itm_ghastbodypreserved", 0),
    (troop_add_item, "trp_player", "itm_ghastfeetpreserved", 0),
    (troop_add_item, "trp_player", "itm_ghasthandspreserved", 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (assign, "$alteronce", 1),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_zombie_continue", 0, "You replace all of the congealed blood in the veins of a zombie with formaldehyde, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_preserved1, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_zombie_continue_five", 0, "You replace all of the congealed blood in the veins of five zombies with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_zombie_continue_ten", 0, "You replace all of the congealed blood in the veins of ten zombies with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (remove_troops_from_companions, trp_undead1, 1),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (troop_join, trp_preserved1, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_revenant_continue", 0, "You replace all of the congealed blood in the veins of a revenant with formaldehyde, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_revenant_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_preserved2, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_revenant_continue_five", 0, "You replace all of the congealed blood in the veins of five revenants with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_revenant_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_revenant_continue_ten", 0, "You replace all of the congealed blood in the veins of ten revenants with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_revenant_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (remove_troops_from_companions, trp_undead2, 1),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (troop_join, trp_preserved2, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_horror_continue", 0, "You replace all of the congealed blood in the veins of a horror and its mount with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_horror_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_preserved3, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_horror_continue_five", 0, "You replace all of the congealed blood in the veins of five horrors and their mounts with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_horror_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_horror_continue_ten", 0, "You replace all of the congealed blood in the veins of ten horrors and their mounts with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_horror_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (remove_troops_from_companions, trp_undead3, 1),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (troop_join, trp_preserved3, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_abomination_continue", 0, "You replace all of the congealed blood in the veins of an abomination with formaldehyde, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_abomination_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationpreserved, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_abomination_continue_five", 0, "You replace all of the congealed blood in the veins of five abominations with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_abomination_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preserved_abomination_continue_ten", 0, "You replace all of the congealed blood in the veins of ten abominations with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preserved_abomination_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (remove_troops_from_companions, trp_abomination, 1),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (troop_join, trp_abominationpreserved, 0),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preservedhorse_continue", 0, "You replace all of the congealed blood in the veins of a death horse with formaldehyde, using the power of the stone to keep it alive throughout the process.", "none", [
  ], [
    ("action_raise_preservedhorse_continue", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preservedhorse_continue_five", 0, "You replace all of the congealed blood in the veins of five death horses with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preservedhorse_continue_five", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_preservedhorse_continue_ten", 0, "You replace all of the congealed blood in the veins of ten death horses with formaldehyde, using the power of the stone to keep them alive throughout the process.", "none", [
  ], [
    ("action_raise_preservedhorse_continue_ten", [
    ], "Continue...", [
    (play_sound, "snd_Preserving"),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_remove_item, "trp_player", "itm_deathhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (troop_add_item, "trp_player", "itm_preservedhorse"),
    (try_begin),
      (eq, "$preservedonce", 0),
      (assign, "$preservedonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_familiar", 0, "The Necronomicon describes the means of making pacts with lower demon spirits, who take the form of animals, known as familiars. No ouija board is necessary. Only one familiar at a time may be kept. Each familiar takes a random form when summoned, and has two life points that add to one of the necromancer's main attributes. These Familiars require daily feeding of the usual kind... and sometimes of the less than usual kind. If they are not fed, or otherwise cared for - for they are mortal and suffer ills as their mortal counterparts do - they may suffer the loss of life points. If a familiar loses both life points it will die, and the Necromancer will permanently lose a point in the appropriate attribute.^^Summon a familiar?^^Ingredients: Candles, Spice, Horse Corpse.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_make_familiar_yes", [
    (eq, "$Lifepoints", 0),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_horsecorpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_familiar_continue"),
    ]),
    ("action_make_familiar_yes_infinity", [
    (eq, "$Lifepoints", 0),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_horsecorpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_familiar_continue"),
    ]),
    ("camp_action_necronomicon_make_familiar_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon4"),
    ]),
  ]),

  ("camp_action_necronomicon_make_familiar_continue", 0, "You lay out the horse corpse, and stab a lit candle into its eye socket. You then prick your finger with a knife and drop six drops of your blood into the candle flame, while speaking the proper incantations. You reach into a bag of spices, take a handful, and shove them into the mouth of the dead horse, speaking a final word of power. The candle flame suddenly snuffs out, and as you cut your familiar free from the corpse's belly, and it starts to devour its first meal, you feel the power radiating between the two of you...", "none", [
  ], [
    ("action_make_familiar_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_horsecorpse"),
    (troop_remove_item, "trp_player", "itm_candles"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (store_random_in_range, "$Familiartype", 1, 5),
    (assign, ":tmp_val", 0),
    (store_attribute_level, ":attr_level", trp_player, ca_strength),
    (store_attribute_level, ":attr_level_2", trp_player, ca_agility),
    (store_attribute_level, ":attr_level_3", trp_player, ca_intelligence),
    (store_attribute_level, ":attr_level_4", trp_player, ca_charisma),
    (val_add, ":tmp_val", ":attr_level"),
    (val_add, ":tmp_val", ":attr_level_2"),
    (val_add, ":tmp_val", ":attr_level_3"),
    (val_add, ":tmp_val", ":attr_level_4"),
    (try_begin),
      (this_or_next|eq, ":tmp_val", 13),
      (this_or_next|eq, ":tmp_val", 26),
      (this_or_next|eq, ":tmp_val", 39),
      (this_or_next|eq, ":tmp_val", 52),
      (this_or_next|eq, ":tmp_val", 65),
      (this_or_next|eq, ":tmp_val", 78),
      (this_or_next|eq, ":tmp_val", 91),
      (this_or_next|eq, ":tmp_val", 104),
      (this_or_next|eq, ":tmp_val", 117),
      (this_or_next|eq, ":tmp_val", 130),
      (this_or_next|eq, ":tmp_val", 143),
      (this_or_next|eq, ":tmp_val", 156),
      (this_or_next|eq, ":tmp_val", 169),
      (this_or_next|eq, ":tmp_val", 182),
      (this_or_next|eq, ":tmp_val", 195),
      (this_or_next|eq, ":tmp_val", 208),
      (this_or_next|eq, ":tmp_val", 221),
      (this_or_next|eq, ":tmp_val", 234),
      (this_or_next|eq, ":tmp_val", 247),
      (eq, ":tmp_val", 260),
      (assign, "$Familiartype", 13),
    (try_end),
    (try_begin),
      (eq, "$birthday", 175),
      (assign, "$Familiartype", 23),
    (try_end),
    (try_begin),
      (eq, "$Familiartype", 1),
      (troop_add_item, "trp_player", "itm_book_toad"),
      (troop_raise_attribute, trp_player, ca_strength, 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned a Toad Familiar!"),
      (display_message, "@Strength +2!"),
      (play_sound, "snd_Toad"),
    (else_try),
      (eq, "$Familiartype", 2),
      (troop_add_item, "trp_player", "itm_book_snake"),
      (troop_raise_attribute, trp_player, ca_agility, 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned a Snake Familiar!"),
      (display_message, "@Agility +2!"),
      (play_sound, "snd_Snake"),
    (else_try),
      (eq, "$Familiartype", 3),
      (troop_add_item, "trp_player", "itm_book_spider"),
      (troop_raise_attribute, trp_player, ca_intelligence, 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned a Spider Familiar!"),
      (display_message, "@Intelligence +2!"),
      (play_sound, "snd_Spider"),
    (else_try),
      (eq, "$Familiartype", 4),
      (troop_add_item, "trp_player", "itm_book_rat"),
      (troop_raise_attribute, trp_player, ca_charisma, 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned a Rat Familiar!"),
      (display_message, "@Charisma +2!"),
      (play_sound, "snd_Rat"),
    (else_try),
      (eq, "$Familiartype", 23),
      (troop_add_item, "trp_player", "itm_book_littleowl"),
      (store_random_in_range, "$catstat", 0, 4),
      (troop_raise_attribute, trp_player, "$catstat", 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned a White Owl Familiar!"),
      (try_begin),
        (eq, "$catstat", 0),
        (display_message, "@Strength +2!"),
      (else_try),
        (eq, "$catstat", 1),
        (display_message, "@Agility +2!"),
      (else_try),
        (eq, "$catstat", 2),
        (display_message, "@Intelligence +2!"),
      (else_try),
        (eq, "$catstat", 3),
        (display_message, "@Charisma +2!"),
      (try_end),
      (play_sound, "snd_distant_owl"),
    (else_try),
      (eq, "$Familiartype", 13),
      (troop_add_item, "trp_player", "itm_book_blackcat"),
      (store_random_in_range, "$catstat", 0, 4),
      (troop_raise_attribute, trp_player, "$catstat", 2),
      (assign, "$Lifepoints", 2),
      (assign, "$Familiarneeds", 1),
      (display_message, "@You have summoned The Black Cat Familiar!"),
      (try_begin),
        (eq, "$catstat", 0),
        (display_message, "@Strength +2!"),
      (else_try),
        (eq, "$catstat", 1),
        (display_message, "@Agility +2!"),
      (else_try),
        (eq, "$catstat", 2),
        (display_message, "@Intelligence +2!"),
      (else_try),
        (eq, "$catstat", 3),
        (display_message, "@Charisma +2!"),
      (try_end),
      (play_sound, "snd_Cat"),
    (try_end),
    (try_begin),
      (eq, "$familiaronce", 0),
      (assign, "$familiaronce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bloodwine", 0, "The Necronomicon describes the recipe for mixing blood and wine into a potent draught which will drive your minions into a battle frenzy, increasing their morale...^^Make bloodwine?^^Ingredients: Blood, Wine.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_make_bloodwine_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_wine"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue"),
    ]),
    ("action_make_bloodwine_yes_bottler", [
    (eq, "$background_answer_2", cb2_bottler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_wine"),
    ], "Bottler: Yes. (Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_bottler"),
    ]),
    ("action_make_bloodwine_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_wine, trp_player),
    (ge, ":item_count_2", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_five"),
    ]),
    ("action_make_bloodwine_yes_five_bottler", [
    (eq, "$background_answer_2", cb2_bottler),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_wine, trp_player),
    (ge, ":item_count_2", 5),
    ], "Bottler: Yes. (x5)(Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_five_bottler"),
    ]),
    ("action_make_bloodwine_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_wine"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue"),
    ]),
    ("action_make_bloodwine_yes_infinity_bottler", [
    (eq, "$background_answer_2", cb2_bottler),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_wine"),
    ], "Bottler: Yes. (Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_bottler"),
    ]),
    ("action_make_bloodwine_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_wine, trp_player),
    (ge, ":item_count_2", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_five"),
    ]),
    ("action_make_bloodwine_yes_infinity_five_bottler", [
    (eq, "$background_answer_2", cb2_bottler),
    (player_has_item, "itm_book_infinitystone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_wine, trp_player),
    (ge, ":item_count_2", 5),
    ], "Bottler: Yes. (x5)(Double Yield)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_bloodwine_continue_five_bottler"),
    ]),
    ("camp_action_necronomicon_make_bloodwine_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon4"),
    ]),
  ]),

  ("camp_action_necronomicon_make_bloodwine_continue", 0, "You pour blood into a cistern of wine and drop your stone in. You watch the liquid swirl like mad before your eyes, and then you fish out the stone, giving it a lick. Delicious.", "none", [
  ], [
    ("action_make_bloodwine_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (try_begin),
      (eq, "$bloodwineonce", 0),
      (assign, "$bloodwineonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bloodwine_continue_bottler", 0, "You artistically swirl blood into a cistern of wine and drop your stone in. You watch the liquid swirl like mad before your eyes, a fine batch, and then you fish out the stone, giving it a lick. Delicious.", "none", [
  ], [
    ("action_make_bloodwine_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (try_begin),
      (eq, "$bloodwineonce", 0),
      (assign, "$bloodwineonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bloodwine_continue_five", 0, "You pour blood into a cistern of wine and drop your stone in. You watch the liquid swirl like mad before your eyes, and then you fish out the stone, giving it a lick. Delicious.", "none", [
  ], [
    ("action_make_bloodwine_continue_five", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (try_begin),
      (eq, "$bloodwineonce", 0),
      (assign, "$bloodwineonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_bloodwine_continue_five_bottler", 0, "You artistically swirl blood into a cistern of wine and drop your stone in. You watch the liquid swirl like mad before your eyes, a fine batch, and then you fish out the stone, giving it a lick. Delicious.", "none", [
  ], [
    ("action_make_bloodwine_continue_five_bottler", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_remove_item, "trp_player", "itm_wine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (troop_add_item, "trp_player", "itm_bloodwine"),
    (try_begin),
      (eq, "$bloodwineonce", 0),
      (assign, "$bloodwineonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_gold", 0, "In The Necronomicon lies the most coveted recipe known: the turning of iron to gold. With a small offering of blood, a philosopher stone will begin the transutation...^^Turn iron into gold?^^Ingredients: Blood, Iron.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_make_gold_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_iron"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_gold_continue"),
    ]),
    ("action_make_gold_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_iron, trp_player),
    (ge, ":item_count_2", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_gold_continue_five"),
    ]),
    ("action_make_gold_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_blood"),
    (player_has_item, "itm_iron"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_gold_continue"),
    ]),
    ("action_make_gold_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_iron, trp_player),
    (ge, ":item_count_2", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_gold_continue_five"),
    ]),
    ("camp_action_necronomicon_make_gold_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_make_gold_continue", 0, "You place the stone in a bowl of blood and wait until the blood has been completely consumed. You take the stone and strike an iron bar with it, amazed at how quickly it turns into solid gold.", "none", [
  ], [
    ("action_make_gold_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_add_item, "trp_player", "itm_gold"),
    (try_begin),
      (eq, "$goldonce", 0),
      (assign, "$goldonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_gold_continue_five", 0, "You place the stone in a bowl of blood and wait until the blood has been completely consumed. You take the stone and strike an iron bar with it, amazed at how quickly it turns into solid gold.", "none", [
  ], [
    ("action_make_gold_continue_five", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_add_item, "trp_player", "itm_gold"),
    (troop_add_item, "trp_player", "itm_gold"),
    (troop_add_item, "trp_player", "itm_gold"),
    (troop_add_item, "trp_player", "itm_gold"),
    (troop_add_item, "trp_player", "itm_gold"),
    (try_begin),
      (eq, "$goldonce", 0),
      (assign, "$goldonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_demon", 0, "The Necronomicon contains rituals designed to make pacts with demons, so they may do your bidding. A Ouija Board is required, as with most summonings, and the dark magics involved will destroy it...^^Summon three demons?^^Ingredients: Candles, Spice, Human Corpse, Ouija Board.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_demon_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 3),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_demon_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 3),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_demon_continue"),
    ]),
    ("action_raise_demon_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 3),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_demon_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 3),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_demon_continue"),
    ]),
    ("camp_action_necronomicon_raise_demon_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon4"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_demon_continue", 0, "You light candles and burn incense. You lay the corpse on the floor, place the Ouija Board on its chest, and use it to call the demons. A portal forms, and just as three demons finish stepping through, the Ouija Board shatters into several pieces and the corpse turns to dust.", "none", [
  ], [
    ("action_raise_demon_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_candles"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_book_ouijaboard"),
    (troop_join, trp_demon, 0),
    (troop_join, trp_demon, 0),
    (troop_join, trp_demon, 0),
    (try_begin),
      (eq, "$demononce", 0),
      (assign, "$demononce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_homunculus", 0, "The Necronomicon holds the secrets to the creation of Homunculi (singular: Homunculus) - shadow creatures, born of the abyss. All Homunculi are twins, and therefore are created in pairs. The Evil Eye is required to draw them from the shadow realm, and will be destroyed in the process...^^Summon two Homunculi?^^Ingredients: Human Corpse, Silver (x2), Oil, The Evil Eye.^^Equipment: Ouija Board, Philosopher Stone.", "none", [
  ], [
    ("action_raise_homunculus_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 2),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_homunculus_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 2),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_homunculus_continue"),
    ]),
    ("action_raise_homunculus_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 2),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_homunculus_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 2),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_homunculus_continue"),
    ]),
    ("camp_action_necronomicon_raise_homunculus_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon4"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_homunculus_continue", 0, "You melt two silver bars and pour them into the eyesockets of the corpse. Once the silver has cooled, you pry the two pieces out and drop them into the mouth of the corpse. Then you shove The Evil Eye between the corpse's jaws, douse it with oil, and set it on fire. When the body is almost fully burned, two jets of very black smoke begin to pour out of either side of the corpse's mouth, and coalesce into two shadowy Homunculi. Once they are fully formed and awaiting your orders The Evil Eye explodes.", "none", [
  ], [
    ("action_raise_homunculus_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_book_evileye"),
    (troop_join, trp_homunculus, 0),
    (troop_join, trp_homunculus, 0),
    (try_begin),
      (eq, "$homunculusonce", 0),
      (assign, "$homunculusonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_golem", 0, "Inside The Necronomicon are instructions for creating a powerful humanoid construct, known as a clay golem. The Philosopher Stone used to bring it to life will be consumed in the process...^^Create a clay golem?^^Ingredients: Human Corpse, Clay (x3), Tools, Philosopher Stone.^^Equipment: Ouija Board.", "none", [
  ], [
    ("action_raise_golem_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_clay, trp_player),
    (ge, ":item_count", 3),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_golem_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_clay, trp_player),
    (ge, ":item_count", 3),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_golem_continue"),
    ]),
    ("action_raise_golem_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_clay, trp_player),
    (ge, ":item_count", 3),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_golem_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_clay, trp_player),
    (ge, ":item_count", 3),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_golem_continue"),
    ]),
    ("camp_action_necronomicon_raise_golem_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon4"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_golem_continue", 0, "You cut open a corpse, drop the clay inside the body cavity, and mix well with a blade until you have a reddish putty. You fashion the mixture into the rough likeness of a human body. You enclose a Philosopher Stone within its chest, and finish the final sculpting with tools before performing the ritual needed to bring it to life.", "none", [
  ], [
    ("action_raise_golem_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_clay"),
    (troop_remove_item, "trp_player", "itm_clay"),
    (troop_remove_item, "trp_player", "itm_clay"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_tools"),
    (troop_remove_item, "trp_player", "itm_book_philosopherstone"),
    (troop_join, trp_golem, 0),
    (try_begin),
      (eq, "$golemonce", 0),
      (assign, "$golemonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_irongolem", 0, "Inside The Necronomicon are instructions for creating an extremely powerful humanoid construct, known as an iron golem. The Philosopher Stone used to bring it to life will be consumed in the process...^^Create an iron golem?^^Ingredients: Iron (x9), Oil, Tools, Philosopher Stone.^^Equipment: Ouija Board.", "none", [
  ], [
    ("action_raise_irongolem_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (ge, ":item_count", 9),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_irongolem_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (ge, ":item_count", 9),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_irongolem_continue"),
    ]),
    ("action_raise_irongolem_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (ge, ":item_count", 9),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_irongolem_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (ge, ":item_count", 9),
    (player_has_item, "itm_oil"),
    (player_has_item, "itm_tools"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_irongolem_continue"),
    ]),
    ("camp_action_necronomicon_raise_irongolem_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_irongolem_continue", 0, "You heat and pound iron into the rough likeness of a human body, and enclose a Philosopher Stone within its chest, before tempering it in oil, and performing the ritual needed to bring it to life.", "none", [
  ], [
    ("action_raise_irongolem_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_iron"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_tools"),
    (troop_remove_item, "trp_player", "itm_book_philosopherstone"),
    (troop_join, trp_irongolem, 0),
    (try_begin),
      (eq, "$irongolemonce", 0),
      (assign, "$irongolemonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_goldgolem", 0, "Inside The Necronomicon are instructions for creating the most powerful of humanoid constructs, known as a gold golem. You must have an Iron Golem to convert to gold...^^Create a gold golem?^^Ingredients: Iron Golem, Blood (x5)^^Equipment: Philosopher Stone", "none", [
  ], [
    ("action_raise_goldgolem_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_irongolem),
    (ge, ":member_count", 1),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_goldgolem_continue"),
    ]),
    ("action_raise_goldgolem_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (party_count_companions_of_type, ":member_count", p_main_party, trp_irongolem),
    (ge, ":member_count", 1),
    (store_item_kind_count, ":item_count", itm_blood, trp_player),
    (ge, ":item_count", 5),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_goldgolem_continue"),
    ]),
    ("camp_action_necronomicon_raise_goldgolem_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_goldgolem_continue", 0, "You place the stone in a large bowl of blood and wait until the blood has been completely consumed. You take the stone and strike an iron golem with it, amazed at how quickly it turns into solid gold.", "none", [
  ], [
    ("action_raise_irongolem_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (troop_remove_item, "trp_player", "itm_blood"),
    (remove_troops_from_companions, trp_irongolem, 1),
    (troop_join, trp_goldgolem, 0),
    (try_begin),
      (eq, "$goldgolemonce", 0),
      (assign, "$goldgolemonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_brollachan", 0, "The Necronomicon holds the secrets to the creation of Brollachan - sturdy but weak amorphous shadow creatures with glowing red eyes, born of the abyss. Brollachan are the larvae of Homunculi, and are born in litters of four; two sets of twins. The Evil Eye is required to draw them from the shadow realm, and will be destroyed in the process...^^Summon four Brollachan?^^Ingredients: Human Corpse, Silver (x4), Oil, The Evil Eye.^^Equipment: Ouija Board, Philosopher Stone.", "none", [
  ], [
    ("action_raise_brollachan_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 4),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_brollachan_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 4),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_brollachan_continue"),
    ]),
    ("action_raise_brollachan_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 4),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_brollachan_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 4),
    (player_has_item, "itm_book_infinitystone"),
    (this_or_next|player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_rasputinstaff"),
    (store_item_kind_count, ":item_count", itm_silver, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    (player_has_item, "itm_book_evileye"),
    (player_has_item, "itm_oil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_brollachan_continue"),
    ]),
    ("camp_action_necronomicon_raise_brollachan_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_brollachan_continue", 0, "You melt four silver bars and pour them directly into the mouth of the corpse. Then you shove The Evil Eye between the corpse's jaws, douse it with oil, and set it on fire. When the body is almost fully burned, four jets of very black smoke begin to pour out of the corpse's mouth, and coalesce into four shadowy Brollachan. Once they are fully formed and awaiting your orders The Evil Eye explodes.", "none", [
  ], [
    ("action_raise_brollachan_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_silver"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "trp_player", "itm_book_evileye"),
    (troop_join, trp_brollachan, 0),
    (troop_join, trp_brollachan, 0),
    (troop_join, trp_brollachan, 0),
    (troop_join, trp_brollachan, 0),
    (try_begin),
      (eq, "$brollachanonce", 0),
      (assign, "$brollachanonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_keres", 0, "The Necronomicon holds rituals for summoning the dreaded Keres - demonic maidens of death and untimely fate. A Ouija Board is required, as with most summonings, and the dark magics involved will destroy it...^^Summon six keres?^^Ingredients: Candles, Spice (x2), Human Corpse, Ouija Board.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_keres_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 6),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_keres_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 6),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_keres_continue"),
    ]),
    ("action_raise_keres_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 6),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_keres_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 6),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 2),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_keres_continue"),
    ]),
    ("camp_action_necronomicon_raise_keres_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_keres_continue", 0, "You light candles and burn copious amounts of incense. You lay the corpse on the floor, place the Ouija Board on its chest, and use it to call the keres. A portal forms, and just as six keres finish stepping through, the Ouija Board shatters into several pieces and the corpse turns to dust.", "none", [
  ], [
    ("action_raise_keres_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_candles"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_book_ouijaboard"),
    (troop_join, trp_keres, 0),
    (troop_join, trp_keres, 0),
    (troop_join, trp_keres, 0),
    (troop_join, trp_keres, 0),
    (troop_join, trp_keres, 0),
    (troop_join, trp_keres, 0),
    (try_begin),
      (eq, "$keresonce", 0),
      (assign, "$keresonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_raise_hellworm", 0, "The Necronomicon holds rituals for summoning the vile and prolific Hellworm - the female counterpart of the more rare Tormented, the mount often employed by Hellraisers. A Ouija Board is required, as with most summonings, and the dark magics involved will destroy it...^^Summon thirteen hellworms?^^Ingredients: Candles, Spice (x4), Human Corpse, Ouija Board.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_raise_hellworm_yes_no_space", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 13),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_hellworm_yes", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 13),
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_hellworm_continue"),
    ]),
    ("action_raise_hellworm_yes_no_space_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (neg|ge, ":dest_val", 13),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (display_message, "@Party full!"),
    ]),
    ("action_raise_hellworm_yes_infinity", [
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 13),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_ouijaboard"),
    (player_has_item, "itm_candles"),
    (store_item_kind_count, ":item_count", itm_spice, trp_player),
    (ge, ":item_count", 4),
    (player_has_item, "itm_corpse"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_raise_hellworm_continue"),
    ]),
    ("camp_action_necronomicon_raise_hellworm_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_raise_hellworm_continue", 0, "You light candles and burn so much incense it makes you feel euphoria. You lay the corpse on the floor, place the Ouija Board on its chest, and use it to call the hellworms. A portal forms, and just as thirteen hellworms finish slithering through, the Ouija Board shatters into several pieces and the corpse turns to dust.", "none", [
  ], [
    ("action_raise_keres_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_candles"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_corpse"),
    (troop_remove_item, "trp_player", "itm_book_ouijaboard"),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (troop_join, trp_hellworm, 0),
    (try_begin),
      (eq, "$hellwormonce", 0),
      (assign, "$hellwormonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_mumiyo", 0, "The Necronomicon describes the recipe for a regenerative but addictive substance, known as mumiyo, made from human flesh. It is said that this is the chosen food of the subterranean gods, and the proper food for the fully initiated. Mumiyo gives the necromancer a small bonus to all attributes, and also greatly improves troop morale, and counts as a food. But after using it even once, if a little bit is not consumed every day, the necromancer will suffer a withdrawal, giving them a penalty to all attributes. This effect will persist forever until reversed again by more mumiyo...^^Make mumiyo?^^Ingredients: Flesh, Spice, Graveyard Soil.^^Equipment: Philosopher Stone.", "none", [
  ], [
    ("action_make_mumiyo_yes", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_flesh"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_soil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_mumiyo_continue"),
    ]),
    ("action_make_mumiyo_yes_five", [
    (neg|player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_book_philosopherstone"),
    (store_item_kind_count, ":item_count", itm_flesh, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_spice, trp_player),
    (ge, ":item_count_2", 5),
    (store_item_kind_count, ":item_count_3", itm_soil, trp_player),
    (ge, ":item_count_3", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_mumiyo_continue_five"),
    ]),
    ("action_make_mumiyo_yes_infinity", [
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_flesh"),
    (player_has_item, "itm_spice"),
    (player_has_item, "itm_soil"),
    ], "Yes.", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_mumiyo_continue"),
    ]),
    ("action_make_mumiyo_yes_infinity_five", [
    (player_has_item, "itm_book_infinitystone"),
    (store_item_kind_count, ":item_count", itm_flesh, trp_player),
    (ge, ":item_count", 5),
    (store_item_kind_count, ":item_count_2", itm_spice, trp_player),
    (ge, ":item_count_2", 5),
    (store_item_kind_count, ":item_count_3", itm_soil, trp_player),
    (ge, ":item_count_3", 5),
    ], "Yes. (x5)", [
    (jump_to_menu, "mnu_camp_action_necronomicon_make_mumiyo_continue_five"),
    ]),
    ("camp_action_necronomicon_make_mumiyo_back", [
    ], "No.", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon5"),
    ]),
  ]),

  ("camp_action_necronomicon_make_mumiyo_continue", 0, "You take human flesh and cut it into large pieces, sprinkling it with spice, so it will not be too bitter. You then let the pieces dry before crushing them into powder with your stone...", "none", [
  ], [
    ("action_make_mumiyo_continue", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (try_begin),
      (eq, "$mumiyoonce", 0),
      (assign, "$mumiyoonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_necronomicon_make_mumiyo_continue_five", 0, "You take human flesh and cut it into large pieces, sprinkling it with spice, so it will not be too bitter. You then let the pieces dry for a day and a night, before crushing them into powder with your stone...", "none", [
  ], [
    ("action_make_mumiyo_continue_five", [
    ], "Continue...", [
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_flesh"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_spice"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_remove_item, "trp_player", "itm_soil"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (troop_add_item, "trp_player", "itm_mumiyo"),
    (try_begin),
      (eq, "$mumiyoonce", 0),
      (assign, "$mumiyoonce", 1),
    (try_end),
    (change_screen_return),
    ]),
  ]),

  ("camp_action_xstatus0", 0, "As a vampire with an educated history, you realize you may, by means of experimentation, and deductive reasoning, be able to discover the means by which to make more of your own kind. You have a number of theories, and each will take any number of days to play out. ^^Your first theory is in the obvious connection to the biting. You will begin by shackling and biting a prisoner, and observing any changes thereafter.", "none", [
  ], [
    ("camp_action_xstatus0_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus0_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus1", 0, "Experiment One Result: The prisoner was relatively unharmed... but you couldn't have him telling the other prisoners what you were up to, so termination was necessary. You have determined that a simple bite was not sufficient to effect the change. ^^Your second theory involves effecting death first, then biting... vampires are swift in killing, after all. It could well be the bite is administered post-mortem. You will begin this experiment by killing a prisoner, then biting them, and observing any changes thereafter. No shackles required...", "none", [
  ], [
    ("camp_action_xstatus1_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus1_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus2", 0, "Experiment Two Result: The corpse is rotting. Obviously no change is going to occur this way. You have clearly determined that biting alone, pre- or post-mortem is not the key. ^^Your third theory is that you must actually drink the prisoner's blood, exsanguinating them until the point of death. You will begin this experiment by ripping open the prisoner's throat with your fangs, and continue by drinking until their vessels are empty, observing any changes that may occur in the corpse. It is brutal, but effective - and doesn't sound half-bad, actually. You think you might be onto something here...", "none", [
  ], [
    ("camp_action_xstatus2_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus2_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus3", 0, "Experiment Three Result: Tasty. But once again, the corpse is starting to rot. No change in subject, other than death. You believe you are making headway, however. ^^Your fourth theory is somewhat opposite from the third, in that you may simply need to feed the prisoner vampire blood directly - no biting necessary. For now, you will provide your own blood, but this would not be advised in the long run. You will begin this experiment by shackling the prisoner, then slashing your wrist, and you will continue by forcing them to drink your blood, and observing their reaction afterward. Let's hope this works...", "none", [
  ], [
    ("camp_action_xstatus3_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus3_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus4", 0, "Experiment Four Result: You feel slightly weak from blood loss - you could maybe conduct one more experiment with your own blood, but it seems vampires are haemophilic. Subject underwent a long, slow, agonizing death - your blood was too potent and foreign in a large dose. Liver failure, likely. But you think you have the answer, at last. ^^Your fifth theory is a combination of the last two, in that you believe the answer may be to exsanguinate the prisoner, and then feed them vampire blood. You will provide your own blood, once more, but even that is risky. You will begin this experiment by shackling the prisoner, then slashing their throat, and drinking their blood to the point of death, and continuing by opening your wrist, forcing the blood down their throat, and watching carefully for the change. You are almost certain this is it...", "none", [
  ], [
    ("camp_action_xstatus4_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus4_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus5", 0, "Experiment Five Result: Eureka! You feel even weaker than before; almost euphoric - you wouldn't use your own blood again, if your life depended on it. But your condition is forgotten as the vampire's eyes snap open, red as the blood armor that is already rapidly forming around its body. ^^You guess that's one for the textbooks... not that you'll be sharing this little secret...", "none", [
    (assign, "$xprogress", 6),
    (troop_join, trp_vampire, 0),
  ], [
    ("camp_action_xstatus5_wait", [
    ], "Success...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus6", 0, "Create another vampire?", "none", [
  ], [
    ("camp_action_xstatus6_continue", [
    (player_has_item, "itm_vblood"),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Yes...", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_remove_item, "trp_player", "itm_vblood"),
    (troop_join, trp_vampire, 0),
    (change_screen_map),
    ]),
    ("camp_action_xstatus6_wait", [
    ], "Not now...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus0b", 0, "As a werewolf with an educated history, you realize you may, by means of experimentation, and deductive reasoning, be able to discover the means by which to make more of your own kind. You have a number of theories, and each will take any number of days to play out. ^^Your first theory is in the obvious connection to the biting. You will begin by shackling and biting a prisoner, and observing any changes thereafter.", "none", [
  ], [
    ("camp_action_xstatus0b_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus0b_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus1b", 0, "Experiment One Result: The prisoner was relatively unharmed... but you couldn't have him telling the other prisoners what you were up to, so termination was necessary. You have determined that a simple bite was not sufficient to effect the change. ^^Your second theory involves effecting death first, then biting... werewolves are swift in killing, after all. It could well be the bite is administered post-mortem. You will begin this experiment by killing a prisoner, then biting them, and observing any changes thereafter. No shackles required...", "none", [
  ], [
    ("camp_action_xstatus1b_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus1b_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus2b", 0, "Experiment Two Result: The corpse is rotting. Obviously no change is going to occur this way. You have clearly determined that biting alone, pre- or post-mortem is not the key. ^^Your third theory is that you must actually drink the prisoner's blood, exsanguinating them until the point of death. You will begin this experiment by ripping open the prisoner's throat with your fangs, and continue by drinking until their vessels are empty, observing any changes that may occur in the corpse. It is brutal, but effective - and doesn't sound half-bad, actually. You think you might be onto something here...", "none", [
  ], [
    ("camp_action_xstatus2b_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus2b_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus3b", 0, "Experiment Three Result: Tasty. But once again, the corpse is starting to rot. No change in subject, other than death. You believe you are making headway, however. ^^Your fourth theory is somewhat opposite from the third, in that you may simply need to feed the prisoner werewolf blood directly - no biting necessary. For now, you will provide your own blood, but this would not be advised in the long run. You will begin this experiment by shackling the prisoner, then slashing your wrist, and you will continue by forcing them to drink your blood, and observing their reaction afterward. Let's hope this works...", "none", [
  ], [
    ("camp_action_xstatus3b_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus3b_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus4b", 0, "Experiment Four Result: You feel slightly weak from blood loss - you could maybe conduct one more experiment with your own blood, but it seems werewolves are haemophilic. Subject underwent a long, slow, agonizing death - your blood was too potent and foreign in a large dose. Liver failure, likely. But you think you have the answer, at last. ^^Your fifth theory is a combination of the last two, in that you believe the answer may be to exsanguinate the prisoner, and then feed them werewolf blood. You will provide your own blood, once more, but even that is risky. You will begin this experiment by shackling the prisoner, then slashing their throat, and drinking their blood to the point of death, and continuing by opening your wrist, forcing the blood down their throat, and watching carefully for the change. You are almost certain this is it...", "none", [
  ], [
    ("camp_action_xstatus4b_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus4b_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus5b", 0, "Experiment Five Result: Eureka! You feel even weaker than before; almost euphoric - you wouldn't use your own blood again, if your life depended on it. But your condition is forgotten as the werewolf's eyes snap open, yellow as amber, the fur already rapidly forming around its body. ^^You guess that's one for the textbooks... not that you'll be sharing this little secret...", "none", [
    (assign, "$xprogress", 6),
    (troop_join, trp_werewolf, 0),
  ], [
    ("camp_action_xstatus5b_wait", [
    ], "Success...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus6b", 0, "Create another werewolf?", "none", [
  ], [
    ("camp_action_xstatus6b_continue", [
    (player_has_item, "itm_wblood"),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    ], "Yes...", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_remove_item, "trp_player", "itm_wblood"),
    (troop_join, trp_werewolf, 0),
    (change_screen_map),
    ]),
    ("camp_action_xstatus6b_wait", [
    ], "Not now...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus0c", 0, "As a ghoul with an educated history, you realize you may, by means of experimentation, and deductive reasoning, be able to discover the means by which to make more of your own kind. You have a number of theories, and each will take any number of days to play out. ^^Your first theory is in the obvious connection to the biting of plague rats. You will begin by shackling a prisoner, and setting plague rats to bite them, and observing any changes thereafter.", "none", [
  ], [
    ("camp_action_xstatus0c_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (main_party_has_troop, trp_plaguerats),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (remove_troops_from_companions, trp_plaguerats, 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus0c_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus1c", 0, "Experiment One Result: The prisoner was infected with black plague... you swiftly terminated and disposed of the subject, lest the other prisoners find out - and the rats too, for the sake of scientific control, as you will for all further experiments. You have determined that a simple bite was not sufficient to effect the change. ^^Your second theory involves effecting death first, then setting the rats to bite... plague rats are scavengers, after all. It could well be the bite is administered post-mortem. You will begin this experiment by killing a prisoner, then administering the bite via the rats, and observing any changes thereafter. No shackles required...", "none", [
  ], [
    ("camp_action_xstatus1c_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (main_party_has_troop, trp_plaguerats),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (remove_troops_from_companions, trp_plaguerats, 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus1c_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus2c", 0, "Experiment Two Result: The corpse is rotting. The plague rats were fine, pre-termination. Obviously no change is going to occur this way. You have clearly determined that biting alone, pre-mortem is not the key. ^^Your third theory is to have the rats bite a prisoner, and then kill the prisoner. It could be that the change is effected by death iteslf - and being a ghoul, you could easily believe that. You will begin this experiment by shackling a prisoner and administering the bite via the rats. You will continue by killing the prisoner, and observing any changes in the corpse afterward.", "none", [
  ], [
    ("camp_action_xstatus2c_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (main_party_has_troop, trp_plaguerats),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (remove_troops_from_companions, trp_plaguerats, 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus2c_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

  ("camp_action_xstatus3c", 0, "Experiment Three Result: Another rotten corpse. The plague rats were fine, pre-termination. You have clearly determined that biting alone, pre- or post-mortem is not the proper method. There must be something more... ^^Your fourth theory is that you must have the rats bite the prisoner, then force the prisoner to also drink the rats' blood. You will begin this experiment by shackling the prisoner, and setting the rats to bite them. You will continue by cutting the rats' throats, and forcing the prisoner to drink their blood, observing any changes that may occur thereafter. It is brutal and disgusting - and sounds rather interesting, actually. You think you might be onto something here...", "none", [
  ], [
    ("camp_action_xstatus3c_begin", [
    (eq, "$xbegun", 0),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (main_party_has_troop, trp_plaguerats),
    ], "Begin.", [
    (assign, "$xbegun", 1),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (remove_troops_from_companions, trp_plaguerats, 1),
    (change_screen_map),
    ]),
    ("camp_action_xstatus3c_wait", [
    ], "Wait...", [
    (change_screen_map),
    ]),
  ]),

]
