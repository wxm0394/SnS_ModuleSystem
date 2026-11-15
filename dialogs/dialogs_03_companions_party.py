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

  # dlga_candlestickmakertrades:candlestickmakertrades2.2
  [trp_thecandlestickmaker|plyr, "candlestickmakertrades", [
    (player_has_item, "itm_mumiyo"),
  ], "Barter Mumiyo.", "candlestickmakertrades2", [
    (troop_remove_item, "trp_player", "itm_mumiyo"),
  ]],

  # dlga_candlestickmakertrades:candlestickmakertrades2.3
  [trp_thecandlestickmaker|plyr, "candlestickmakertrades", [
    (player_has_item, "itm_wax"),
  ], "Barter Wax.", "candlestickmakertrades2", [
    (troop_remove_item, "trp_player", "itm_wax"),
  ]],

  # dlga_candlestickmakertrades:candlestickmakertrades2.4
  [trp_thecandlestickmaker|plyr, "candlestickmakertrades", [
    (player_has_item, "itm_grapes"),
  ], "Barter Grapes.", "candlestickmakertrades2", [
    (troop_remove_item, "trp_player", "itm_grapes"),
  ]],

  # dlga_candlestickmakertrades:candlestickmakertrades2.5
  [trp_thecandlestickmaker|plyr, "candlestickmakertrades", [
    (player_has_item, "itm_sulphur"),
  ], "Barter Sulfuric Acid.", "candlestickmakertrades2", [
    (troop_remove_item, "trp_player", "itm_sulphur"),
  ]],

  # dlga_candlestickmakertrades2:close_window
  [trp_thecandlestickmaker, "candlestickmakertrades2", [
    (store_random_in_range, ":rand_val", 1, 6),
    (try_begin),
      (eq, ":rand_val", 1),
      (troop_add_item, "trp_player", "itm_candles"),
    (else_try),
      (eq, ":rand_val", 2),
      (troop_add_item, "trp_player", "itm_salt"),
    (else_try),
      (eq, ":rand_val", 3),
      (troop_add_item, "trp_player", "itm_tools"),
    (else_try),
      (eq, ":rand_val", 4),
      (troop_add_item, "trp_player", "itm_soil"),
    (else_try),
      (eq, ":rand_val", 5),
      (troop_add_item, "trp_player", "itm_mulberries"),
    (try_end),
  ], "That should put some sparkle in your life! Tread lightly, friend...", "close_window", [
  ]],

  # dlga_start:close_window.24
  [trp_thepiper, "start", [
    (this_or_next|player_has_item, "itm_iron"),
    (this_or_next|player_has_item, "itm_dartgun"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_dartgun"),
    (this_or_next|player_has_item, "itm_sanguineblade"),
    (troop_has_item_equipped, "trp_player", "itm_sanguineblade"),
  ], "Hey! Are you alright? I think you're having a bad trip! And such a long way to come, too...", "close_window", [
  ]],

  # dlga_start:pipertrades
  [trp_thepiper, "start", [
    (eq, "$tradestart", 1),
    (this_or_next|player_has_item, "itm_flesh"),
    (this_or_next|player_has_item, "itm_blood"),
    (this_or_next|player_has_item, "itm_nog"),
    (this_or_next|player_has_item, "itm_soil"),
    (this_or_next|player_has_item, "itm_honey"),
    (this_or_next|player_has_item, "itm_apples"),
    (this_or_next|player_has_item, "itm_grain"),
    (this_or_next|player_has_item, "itm_grapes"),
    (this_or_next|player_has_item, "itm_crocus"),
    (this_or_next|player_has_item, "itm_mulberries"),
    (player_has_item, "itm_linen"),
  ], "If beauty lies in the eye of the beholder, then what of the mind? Seeing is believing when darkness is absolute. This is your brain pan... any questions? A little dab'll do ya: Ale, Wine, Bloodwine or Mumiyo - come barter for a trip back to yourself.", "pipertrades", [
  ]],

  # dlga_start:close_window.25
  [trp_thepiper, "start", [
  ], "You shouldn't ask questions when you already know the answer. Go listen to the wind...", "close_window", [
  ]],

  # dlga_pipertrades:pipertrades2
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_flesh"),
  ], "Barter Flesh.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_flesh"),
  ]],

  # dlga_pipertrades:pipertrades2.1
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_blood"),
  ], "Barter Blood.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_blood"),
  ]],

  # dlga_pipertrades:pipertrades2.2
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_nog"),
  ], "Barter Nog.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_nog"),
  ]],

  # dlga_pipertrades:pipertrades2.3
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_soil"),
  ], "Barter Graveyard Soil.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_soil"),
  ]],

  # dlga_pipertrades:pipertrades2.4
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_honey"),
  ], "Barter Honey.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_honey"),
  ]],

  # dlga_pipertrades:pipertrades2.5
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_apples"),
  ], "Barter Apples.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_apples"),
  ]],

  # dlga_pipertrades:pipertrades2.6
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_grain"),
  ], "Barter Wheat.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_grain"),
  ]],

  # dlga_pipertrades:pipertrades2.7
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_grapes"),
  ], "Barter Grapes.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_grapes"),
  ]],

  # dlga_pipertrades:pipertrades2.8
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_crocus"),
  ], "Barter Crocuses.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_crocus"),
  ]],

  # dlga_pipertrades:pipertrades2.9
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_linen"),
  ], "Barter Linen.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_linen"),
  ]],

  # dlga_pipertrades:pipertrades2.10
  [trp_thepiper|plyr, "pipertrades", [
    (player_has_item, "itm_mulberries"),
  ], "Barter Mulberries.", "pipertrades2", [
    (troop_remove_item, "trp_player", "itm_mulberries"),
  ]],

  # dlga_pipertrades2:close_window
  [trp_thepiper, "pipertrades2", [
    (store_random_in_range, ":rand_val", 1, 6),
    (try_begin),
      (eq, ":rand_val", 1),
      (troop_add_item, "trp_player", "itm_ale"),
    (else_try),
      (eq, ":rand_val", 2),
      (troop_add_item, "trp_player", "itm_wine"),
    (else_try),
      (eq, ":rand_val", 3),
      (troop_add_item, "trp_player", "itm_bloodwine"),
    (else_try),
      (eq, ":rand_val", 4),
      (troop_add_item, "trp_player", "itm_mumiyo"),
    (else_try),
      (eq, ":rand_val", 5),
      (troop_add_item, "trp_player", "itm_glogg"),
    (try_end),
  ], "You dropped this... safe travels, friend! Or welcome home...", "close_window", [
  ]],

  # dlga_start:close_window.26
  [trp_thehuntsman, "start", [
    (this_or_next|player_has_item, "itm_iron"),
    (this_or_next|player_has_item, "itm_dartgun"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_dartgun"),
    (this_or_next|player_has_item, "itm_sanguineblade"),
    (troop_has_item_equipped, "trp_player", "itm_sanguineblade"),
  ], "Devil me? Devil you! Begone or begotten!", "close_window", [
  ]],

  # dlga_start:huntsmantrades
  [trp_thehuntsman, "start", [
    (eq, "$tradestart", 1),
    (this_or_next|player_has_item, "itm_blood"),
    (this_or_next|player_has_item, "itm_bloodpudding"),
    (this_or_next|player_has_item, "itm_bloodwine"),
    (this_or_next|player_has_item, "itm_soil"),
    (this_or_next|player_has_item, "itm_grain"),
    (player_has_item, "itm_formaldehyde"),
  ], "A cap a day'll do ya. Or a cap of what they brew ya. But I have Human Corpses; the spoils of war - and Wax and Honey from the hive, aplenty. Apples too, iff'n yer still a thirsty soul. Barter, Laddie?", "huntsmantrades", [
  ]],

  # dlga_start:close_window.27
  [trp_thehuntsman, "start", [
  ], "My cap is off to ya, Laddie! But meh pick is sharp! Bring trades or ya may become one!", "close_window", [
  ]],

  # dlga_huntsmantrades:huntsmantrades2
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_blood"),
  ], "Barter Blood.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_blood"),
  ]],

  # dlga_huntsmantrades:huntsmantrades2.1
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_bloodpudding"),
  ], "Barter Bloodpudding.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_bloodpudding"),
  ]],

  # dlga_huntsmantrades:huntsmantrades2.2
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_bloodwine"),
  ], "Barter Bloodwine.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_bloodwine"),
  ]],

  # dlga_huntsmantrades:huntsmantrades2.3
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_soil"),
  ], "Barter Graveyard Soil.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_soil"),
  ]],

  # dlga_huntsmantrades:huntsmantrades2.4
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_grain"),
  ], "Barter Wheat.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_grain"),
  ]],

  # dlga_huntsmantrades:huntsmantrades2.5
  [trp_thehuntsman|plyr, "huntsmantrades", [
    (player_has_item, "itm_formaldehyde"),
  ], "Barter Formaldehyde.", "huntsmantrades2", [
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
  ]],

  # dlga_huntsmantrades2:close_window
  [trp_thehuntsman, "huntsmantrades2", [
    (store_random_in_range, ":rand_val", 1, 5),
    (try_begin),
      (eq, ":rand_val", 1),
      (troop_add_item, "trp_player", "itm_corpse"),
    (else_try),
      (eq, ":rand_val", 2),
      (troop_add_item, "trp_player", "itm_wax"),
    (else_try),
      (eq, ":rand_val", 3),
      (troop_add_item, "trp_player", "itm_honey"),
    (else_try),
      (eq, ":rand_val", 4),
      (troop_add_item, "trp_player", "itm_apples"),
    (try_end),
  ], "Here's what ya were lookin' for, Laddie! Have a good'n and stay outta trouble, y'hear?", "close_window", [
  ]],

  # dlga_start:close_window.28
  [trp_thefarmer, "start", [
    (this_or_next|player_has_item, "itm_iron"),
    (this_or_next|player_has_item, "itm_dartgun"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_dartgun"),
    (this_or_next|player_has_item, "itm_sanguineblade"),
    (troop_has_item_equipped, "trp_player", "itm_sanguineblade"),
  ], "Look at that! Tramplng my crops! Mud to you!", "close_window", [
  ]],

  # dlga_start:farmertrades
  [trp_thefarmer, "start", [
    (eq, "$tradestart", 1),
    (this_or_next|player_has_item, "itm_blood"),
    (this_or_next|player_has_item, "itm_bread"),
    (this_or_next|player_has_item, "itm_nog"),
    (this_or_next|player_has_item, "itm_candles"),
    (this_or_next|player_has_item, "itm_tools"),
    (this_or_next|player_has_item, "itm_ale"),
    (this_or_next|player_has_item, "itm_wine"),
    (this_or_next|player_has_item, "itm_honey"),
    (this_or_next|player_has_item, "itm_glogg"),
    (player_has_item, "itm_linen"),
  ], "Hey, don't the weather be grand and clear, now? Looks to be no rain - me crops be thirsty! Such an arid place for a farm... yet I have Wheat and Milk to spare, and Grapes and Crocuses a'growin'! Do ye care to barter?", "farmertrades", [
  ]],

  # dlga_start:close_window.29
  [trp_thefarmer, "start", [
  ], "Well'n ye better seek shelter - I felt a drop for me crops! Those clouds be a'loomin'... ", "close_window", [
  ]],

  # dlga_farmertrades:farmertrades2
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_blood"),
  ], "Barter Blood.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_blood"),
  ]],

  # dlga_farmertrades:farmertrades2.1
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_bread"),
  ], "Barter Bread.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_bread"),
  ]],

  # dlga_farmertrades:farmertrades2.2
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_nog"),
  ], "Barter Nog.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_nog"),
  ]],

  # dlga_farmertrades:farmertrades2.3
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_candles"),
  ], "Barter Candles.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_candles"),
  ]],

  # dlga_farmertrades:farmertrades2.4
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_tools"),
  ], "Barter Tools.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_tools"),
  ]],

  # dlga_farmertrades:farmertrades2.5
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_ale"),
  ], "Barter Ale.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_ale"),
  ]],

  # dlga_farmertrades:farmertrades2.6
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_wine"),
  ], "Barter Wine.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_wine"),
  ]],

  # dlga_farmertrades:farmertrades2.7
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_honey"),
  ], "Barter Honey.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_honey"),
  ]],

  # dlga_farmertrades:farmertrades2.8
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_linen"),
  ], "Barter Linen.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_linen"),
  ]],

  # dlga_farmertrades:farmertrades2.9
  [trp_thefarmer|plyr, "farmertrades", [
    (player_has_item, "itm_glogg"),
  ], "Barter Glogg.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_glogg"),
  ]],

  # dlga_farmertrades2:close_window
  [trp_thefarmer, "farmertrades2", [
    (store_random_in_range, ":rand_val", 1, 8),
    (try_begin),
      (eq, ":rand_val", 1),
      (troop_add_item, "trp_player", "itm_grain"),
    (else_try),
      (eq, ":rand_val", 2),
      (troop_add_item, "trp_player", "itm_milk"),
    (else_try),
      (eq, ":rand_val", 3),
      (troop_add_item, "trp_player", "itm_grapes"),
    (else_try),
      (eq, ":rand_val", 4),
      (troop_add_item, "trp_player", "itm_crocus"),
    (else_try),
      (eq, ":rand_val", 5),
      (troop_add_item, "trp_player", "itm_eggs"),
    (else_try),
      (eq, ":rand_val", 6),
      (troop_add_item, "trp_player", "itm_coffee"),
    (else_try),
      (eq, ":rand_val", 7),
      (troop_add_item, "trp_player", "itm_tea"),
    (try_end),
  ], "Just what ye wanted! Best be quick about yer pace, now! A storm be a'brewin'... I can smell it...", "close_window", [
  ]],

  # dlga_start:close_window.30
  [trp_threeblindmice, "start", [
    (this_or_next|player_has_item, "itm_iron"),
    (this_or_next|player_has_item, "itm_dartgun"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_dartgun"),
    (this_or_next|player_has_item, "itm_sanguineblade"),
    (troop_has_item_equipped, "trp_player", "itm_sanguineblade"),
  ], "Is that the plague? I can't help you! Go find a doctor!", "close_window", [
  ]],

  # dlga_start:farmertrades.1
  [trp_threeblindmice, "start", [
    (eq, "$tradestart", 1),
    (this_or_next|player_has_item, "itm_blood"),
    (this_or_next|player_has_item, "itm_bonebread"),
    (this_or_next|player_has_item, "itm_tools"),
    (this_or_next|player_has_item, "itm_bloodwine"),
    (this_or_next|player_has_item, "itm_corpse"),
    (player_has_item, "itm_crocus"),
  ], "You travel far. You seek nepenthe in a land where the spirit of death is everywhere. Linen will comfort the body, and Oil will calm the soul. Formaldehyde will cure the heart, and Sulfuric Acid will kill the disease. But will you barter for your respite?", "farmertrades", [
  ]],

  # dlga_start:close_window.31
  [trp_threeblindmice, "start", [
  ], "Doctors have patients... but I am running out of mine. You look deeply unwell...", "close_window", [
  ]],

  # dlga_farmertrades:farmertrades2
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_blood"),
  ], "Barter Blood.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_blood"),
  ]],

  # dlga_farmertrades:farmertrades2.10
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_bonebread"),
  ], "Barter Bread of the Dead.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_bonebread"),
  ]],

  # dlga_farmertrades:farmertrades2.11
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_tools"),
  ], "Barter Tools.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_tools"),
  ]],

  # dlga_farmertrades:farmertrades2.12
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_bloodwine"),
  ], "Barter Bloodwine.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_bloodwine"),
  ]],

  # dlga_farmertrades:farmertrades2.13
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_corpse"),
  ], "Barter Human Corpse.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_corpse"),
  ]],

  # dlga_farmertrades:farmertrades2.14
  [trp_threeblindmice|plyr, "farmertrades", [
    (player_has_item, "itm_crocus"),
  ], "Barter Crocuses.", "farmertrades2", [
    (troop_remove_item, "trp_player", "itm_crocus"),
  ]],

  # dlga_farmertrades2:close_window.1
  [trp_threeblindmice, "farmertrades2", [
    (store_random_in_range, ":rand_val", 1, 5),
    (try_begin),
      (eq, ":rand_val", 1),
      (troop_add_item, "trp_player", "itm_linen"),
    (else_try),
      (eq, ":rand_val", 2),
      (troop_add_item, "trp_player", "itm_oil"),
    (else_try),
      (eq, ":rand_val", 3),
      (troop_add_item, "trp_player", "itm_formaldehyde"),
    (else_try),
      (eq, ":rand_val", 4),
      (troop_add_item, "trp_player", "itm_sulphur"),
    (try_end),
  ], "This may help. Do not grow sick of questions. It can become an illness...", "close_window", [
  ]],

  # dlga_start:close_window.32
  [trp_theking, "start", [
    (assign, ":tmp_val", 0),
    (try_begin),
      (eq, "$royaltywants", 1),
      (player_has_item, "itm_blood"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 2),
      (player_has_item, "itm_bones"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 3),
      (player_has_item, "itm_flesh"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 4),
      (player_has_item, "itm_dried_meat"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 5),
      (player_has_item, "itm_bread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 6),
      (player_has_item, "itm_bonebread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 7),
      (player_has_item, "itm_bloodpudding"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 8),
      (player_has_item, "itm_nog"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 9),
      (player_has_item, "itm_candles"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 10),
      (player_has_item, "itm_salt"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 11),
      (player_has_item, "itm_tools"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 12),
      (player_has_item, "itm_soil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 13),
      (player_has_item, "itm_ale"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 14),
      (player_has_item, "itm_wine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 15),
      (player_has_item, "itm_bloodwine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 16),
      (player_has_item, "itm_mumiyo"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 17),
      (player_has_item, "itm_corpse"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 18),
      (player_has_item, "itm_wax"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 19),
      (player_has_item, "itm_honey"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 20),
      (player_has_item, "itm_apples"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 21),
      (player_has_item, "itm_grain"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 22),
      (player_has_item, "itm_milk"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 23),
      (player_has_item, "itm_grapes"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 24),
      (player_has_item, "itm_crocus"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 25),
      (player_has_item, "itm_linen"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 26),
      (player_has_item, "itm_oil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 27),
      (player_has_item, "itm_formaldehyde"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 28),
      (player_has_item, "itm_sulphur"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 29),
      (player_has_item, "itm_eggs"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 30),
      (player_has_item, "itm_mulberries"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 31),
      (player_has_item, "itm_glogg"),
      (assign, ":tmp_val", 1),
    (try_end),
    (eq, ":tmp_val", 1),
    (eq, "$tradestart", 1),
    (eq, "$hadorper", 1),
  ], "Oho! Exactly as I ordered! You have pleased me greatly - go now quickly to Thyself once more, and then leave this place! Perhaps we will meet again, Myself!", "close_window", [
    (assign, "$tradestart", 2),
  ]],

  # dlga_start:close_window.33
  [trp_theking, "start", [
  ], "How terribly rude! I feel less merry! Guards! Cast them forth from this place! Never to return! Laugh at that! Oho!", "close_window", [
    (assign, "$tradestart", 19),
    (troop_remove_item, "trp_player", "itm_book_sunstone"),
    (assign, "$leavingfaire", 1),
    (finish_mission),
  ]],

  # dlga_start:close_window.34
  [trp_thequeen, "start", [
    (assign, ":tmp_val", 0),
    (try_begin),
      (eq, "$royaltywants", 1),
      (player_has_item, "itm_blood"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 2),
      (player_has_item, "itm_bones"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 3),
      (player_has_item, "itm_flesh"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 4),
      (player_has_item, "itm_dried_meat"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 5),
      (player_has_item, "itm_bread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 6),
      (player_has_item, "itm_bonebread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 7),
      (player_has_item, "itm_bloodpudding"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 8),
      (player_has_item, "itm_nog"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 9),
      (player_has_item, "itm_candles"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 10),
      (player_has_item, "itm_salt"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 11),
      (player_has_item, "itm_tools"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 12),
      (player_has_item, "itm_soil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 13),
      (player_has_item, "itm_ale"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 14),
      (player_has_item, "itm_wine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 15),
      (player_has_item, "itm_bloodwine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 16),
      (player_has_item, "itm_mumiyo"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 17),
      (player_has_item, "itm_corpse"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 18),
      (player_has_item, "itm_wax"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 19),
      (player_has_item, "itm_honey"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 20),
      (player_has_item, "itm_apples"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 21),
      (player_has_item, "itm_grain"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 22),
      (player_has_item, "itm_milk"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 23),
      (player_has_item, "itm_grapes"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 24),
      (player_has_item, "itm_crocus"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 25),
      (player_has_item, "itm_linen"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 26),
      (player_has_item, "itm_oil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 27),
      (player_has_item, "itm_formaldehyde"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 28),
      (player_has_item, "itm_sulphur"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 29),
      (player_has_item, "itm_eggs"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 30),
      (player_has_item, "itm_mulberries"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 31),
      (player_has_item, "itm_glogg"),
      (assign, ":tmp_val", 1),
    (try_end),
    (eq, ":tmp_val", 1),
    (eq, "$tradestart", 1),
    (eq, "$hadorper", 2),
    (eq, "$character_gender", 1),
    (neg|eq, "$dressgiven", 1),
  ], "Elegeantly done, my dear! Your beauty is remarkable - take this! Surely it will become you! Go now quickly to Thyself once more, and then leave this place! Perhaps we will meet again, Myself!", "close_window", [
    (assign, "$tradestart", 2),
    (assign, "$dressgiven", 1),
    (troop_add_item, "trp_player", "itm_bride_dress"),
  ]],

  # dlga_start:close_window.35
  [trp_thequeen, "start", [
    (assign, ":tmp_val", 0),
    (try_begin),
      (eq, "$royaltywants", 1),
      (player_has_item, "itm_blood"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 2),
      (player_has_item, "itm_bones"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 3),
      (player_has_item, "itm_flesh"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 4),
      (player_has_item, "itm_dried_meat"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 5),
      (player_has_item, "itm_bread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 6),
      (player_has_item, "itm_bonebread"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 7),
      (player_has_item, "itm_bloodpudding"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 8),
      (player_has_item, "itm_nog"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 9),
      (player_has_item, "itm_candles"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 10),
      (player_has_item, "itm_salt"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 11),
      (player_has_item, "itm_tools"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 12),
      (player_has_item, "itm_soil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 13),
      (player_has_item, "itm_ale"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 14),
      (player_has_item, "itm_wine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 15),
      (player_has_item, "itm_bloodwine"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 16),
      (player_has_item, "itm_mumiyo"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 17),
      (player_has_item, "itm_corpse"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 18),
      (player_has_item, "itm_wax"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 19),
      (player_has_item, "itm_honey"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 20),
      (player_has_item, "itm_apples"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 21),
      (player_has_item, "itm_grain"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 22),
      (player_has_item, "itm_milk"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 23),
      (player_has_item, "itm_grapes"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 24),
      (player_has_item, "itm_crocus"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 25),
      (player_has_item, "itm_linen"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 26),
      (player_has_item, "itm_oil"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 27),
      (player_has_item, "itm_formaldehyde"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 28),
      (player_has_item, "itm_sulphur"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 29),
      (player_has_item, "itm_eggs"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 30),
      (player_has_item, "itm_mulberries"),
      (assign, ":tmp_val", 1),
    (else_try),
      (eq, "$royaltywants", 31),
      (player_has_item, "itm_glogg"),
      (assign, ":tmp_val", 1),
    (try_end),
    (eq, ":tmp_val", 1),
    (eq, "$tradestart", 1),
    (eq, "$hadorper", 2),
  ], "Precisely, and as expected! You honor me - go now quickly to Thyself once more, and then leave this place! Perhaps we will meet again, Myself!", "close_window", [
    (assign, "$tradestart", 2),
  ]],

  # dlga_start:close_window.36
  [trp_thequeen, "start", [
  ], "How terribly rude! Cards! Off with their heads! Cast them forth from this place! Never to return! The nerve! Bah!", "close_window", [
    (assign, "$tradestart", 19),
    (troop_remove_item, "trp_player", "itm_book_sunstone"),
    (assign, "$leavingfaire", 1),
    (finish_mission),
  ]],

  # dlga_start:close_window.37
  [trp_thyself, "start", [
    (eq, "$tradestart", 2),
    (troop_add_item, "trp_player", "itm_book_sunstone"),
    (assign, "$tradestart", 0),
    (assign, "$fairyfog", 202),
  ], "I see you have returned to Thyself at last... take this. It is the Sunstone - you may use it to return here, but you must forfeit it to try the sport again, to win it back. Happy Faire!", "close_window", [
    (try_begin),
      (eq, "$nymph", 1),
      (assign, "$nymph", 2),
    (try_end),
    (val_add, "$PhoenixFire", 1),
    (assign, "$leavingfaire", 1),
    (finish_mission),
  ]],

  # dlga_start:close_window.38
  [trp_thyself, "start", [
    (eq, "$tradestart", 1),
  ], "Don't talk to Thyself. They'll think you're mad...", "close_window", [
  ]],

  # dlga_start:talktothyself
  [trp_thyself, "start", [
    (eq, "$tradestart", 0),
    (assign, "$tradestart", 1),
    (troop_remove_item, "trp_player", "itm_book_sunstone"),
    (store_random_in_range, "$givengift", 1, 32),
    (store_random_in_range, "$royaltywants", 1, 32),
    (store_random_in_range, "$hadorper", 1, 3),
    (try_begin),
      (eq, "$royaltywants", "$givengift"),
      (val_sub, "$givengift", 1),
    (try_end),
    (try_begin),
      (neg|gt, "$givengift", 1),
      (troop_add_item, "trp_player", "itm_blood"),
    (else_try),
      (eq, "$givengift", 2),
      (troop_add_item, "trp_player", "itm_bones"),
    (else_try),
      (eq, "$givengift", 3),
      (troop_add_item, "trp_player", "itm_flesh"),
    (else_try),
      (eq, "$givengift", 4),
      (troop_add_item, "trp_player", "itm_dried_meat"),
    (else_try),
      (eq, "$givengift", 5),
      (troop_add_item, "trp_player", "itm_bread"),
    (else_try),
      (eq, "$givengift", 6),
      (troop_add_item, "trp_player", "itm_bonebread"),
    (else_try),
      (eq, "$givengift", 7),
      (troop_add_item, "trp_player", "itm_bloodpudding"),
    (else_try),
      (eq, "$givengift", 8),
      (troop_add_item, "trp_player", "itm_nog"),
    (else_try),
      (eq, "$givengift", 9),
      (troop_add_item, "trp_player", "itm_candles"),
    (else_try),
      (eq, "$givengift", 10),
      (troop_add_item, "trp_player", "itm_salt"),
    (else_try),
      (eq, "$givengift", 11),
      (troop_add_item, "trp_player", "itm_tools"),
    (else_try),
      (eq, "$givengift", 12),
      (troop_add_item, "trp_player", "itm_soil"),
    (else_try),
      (eq, "$givengift", 13),
      (troop_add_item, "trp_player", "itm_ale"),
    (else_try),
      (eq, "$givengift", 14),
      (troop_add_item, "trp_player", "itm_wine"),
    (else_try),
      (eq, "$givengift", 15),
      (troop_add_item, "trp_player", "itm_bloodwine"),
    (else_try),
      (eq, "$givengift", 16),
      (troop_add_item, "trp_player", "itm_mumiyo"),
    (else_try),
      (eq, "$givengift", 17),
      (troop_add_item, "trp_player", "itm_corpse"),
    (else_try),
      (eq, "$givengift", 18),
      (troop_add_item, "trp_player", "itm_wax"),
    (else_try),
      (eq, "$givengift", 19),
      (troop_add_item, "trp_player", "itm_honey"),
    (else_try),
      (eq, "$givengift", 20),
      (troop_add_item, "trp_player", "itm_apples"),
    (else_try),
      (eq, "$givengift", 21),
      (troop_add_item, "trp_player", "itm_grain"),
    (else_try),
      (eq, "$givengift", 22),
      (troop_add_item, "trp_player", "itm_milk"),
    (else_try),
      (eq, "$givengift", 23),
      (troop_add_item, "trp_player", "itm_grapes"),
    (else_try),
      (eq, "$givengift", 24),
      (troop_add_item, "trp_player", "itm_crocus"),
    (else_try),
      (eq, "$givengift", 25),
      (troop_add_item, "trp_player", "itm_linen"),
    (else_try),
      (eq, "$givengift", 26),
      (troop_add_item, "trp_player", "itm_oil"),
    (else_try),
      (eq, "$givengift", 27),
      (troop_add_item, "trp_player", "itm_formaldehyde"),
    (else_try),
      (eq, "$givengift", 28),
      (troop_add_item, "trp_player", "itm_sulphur"),
    (else_try),
      (eq, "$givengift", 29),
      (troop_add_item, "trp_player", "itm_eggs"),
    (else_try),
      (eq, "$givengift", 30),
      (troop_add_item, "trp_player", "itm_mulberries"),
    (else_try),
      (eq, "$givengift", 31),
      (troop_add_item, "trp_player", "itm_glogg"),
    (try_end),
    (try_begin),
      (eq, "$hadorper", 1),
      (str_store_string, s61, "@Old King Cole "),
    (else_try),
      (eq, "$hadorper", 2),
      (str_store_string, s61, "@The Queen of Hearts "),
    (try_end),
    (try_begin),
      (eq, "$royaltywants", 1),
      (str_store_string, s62, "@Blood "),
    (else_try),
      (eq, "$royaltywants", 2),
      (str_store_string, s62, "@Bones "),
    (else_try),
      (eq, "$royaltywants", 3),
      (str_store_string, s62, "@Flesh "),
    (else_try),
      (eq, "$royaltywants", 4),
      (str_store_string, s62, "@Dried Meat "),
    (else_try),
      (eq, "$royaltywants", 5),
      (str_store_string, s62, "@Bread "),
    (else_try),
      (eq, "$royaltywants", 6),
      (str_store_string, s62, "@Bread of the Dead "),
    (else_try),
      (eq, "$royaltywants", 7),
      (str_store_string, s62, "@Blood Pudding "),
    (else_try),
      (eq, "$royaltywants", 8),
      (str_store_string, s62, "@Nog "),
    (else_try),
      (eq, "$royaltywants", 9),
      (str_store_string, s62, "@Candles "),
    (else_try),
      (eq, "$royaltywants", 10),
      (str_store_string, s62, "@Salt "),
    (else_try),
      (eq, "$royaltywants", 11),
      (str_store_string, s62, "@Tools "),
    (else_try),
      (eq, "$royaltywants", 12),
      (str_store_string, s62, "@Graveyard Soil "),
    (else_try),
      (eq, "$royaltywants", 13),
      (str_store_string, s62, "@Ale "),
    (else_try),
      (eq, "$royaltywants", 14),
      (str_store_string, s62, "@Wine "),
    (else_try),
      (eq, "$royaltywants", 15),
      (str_store_string, s62, "@Bloodwine "),
    (else_try),
      (eq, "$royaltywants", 16),
      (str_store_string, s62, "@Mumiyo "),
    (else_try),
      (eq, "$royaltywants", 17),
      (str_store_string, s62, "@Human Corpse "),
    (else_try),
      (eq, "$royaltywants", 18),
      (str_store_string, s62, "@Wax "),
    (else_try),
      (eq, "$royaltywants", 19),
      (str_store_string, s62, "@Honey "),
    (else_try),
      (eq, "$royaltywants", 20),
      (str_store_string, s62, "@Apples "),
    (else_try),
      (eq, "$royaltywants", 21),
      (str_store_string, s62, "@Wheat "),
    (else_try),
      (eq, "$royaltywants", 22),
      (str_store_string, s62, "@Milk "),
    (else_try),
      (eq, "$royaltywants", 23),
      (str_store_string, s62, "@Grapes "),
    (else_try),
      (eq, "$royaltywants", 24),
      (str_store_string, s62, "@Crocuses "),
    (else_try),
      (eq, "$royaltywants", 25),
      (str_store_string, s62, "@Linen "),
    (else_try),
      (eq, "$royaltywants", 26),
      (str_store_string, s62, "@Oil "),
    (else_try),
      (eq, "$royaltywants", 27),
      (str_store_string, s62, "@Formaldehyde "),
    (else_try),
      (eq, "$royaltywants", 28),
      (str_store_string, s62, "@Sulfuric Acid "),
    (else_try),
      (eq, "$royaltywants", 29),
      (str_store_string, s62, "@Eggs "),
    (else_try),
      (eq, "$royaltywants", 30),
      (str_store_string, s62, "@Mulberries "),
    (else_try),
      (eq, "$royaltywants", 31),
      (str_store_string, s62, "@Glogg "),
    (try_end),
  ], "Hello, Myself. You seem a little lost... but welcome to the Faire! Here is a gift for bartering...", "talktothyself", [
  ]],

  # dlga_talktothyself:talktothyself2
  [trp_thyself|plyr, "talktothyself", [
  ], "What?", "talktothyself2", [
  ]],

  # dlga_talktothyself2:close_window
  [trp_thyself, "talktothyself2", [
  ], "{s61}calls for {s62}tonight... I wouldn't wait around. This land will soon be moving on, and nice as it is, we don't want to live here forever. Let the games begin...", "close_window", [
  ]],

  # dlga_start:close_window.39
  [trp_gretel, "start", [
  ], "Got any bread? I've run out!", "close_window", [
    (player_has_item, "itm_bread"),
    (troop_remove_item, "trp_player", "itm_bread"),
  ]],

  # dlga_start:close_window.40
  [trp_hansel, "start", [
  ], "My tummy hurts! I need some milk!", "close_window", [
    (player_has_item, "itm_milk"),
    (troop_remove_item, "trp_player", "itm_milk"),
  ]],

  # dlga_start:close_window.41
  [trp_jabberwock, "start", [
  ], "Beware the Jubjub bird, and shun the frumious Bandersnatch!!", "close_window", [
    (troop_remove_item, "trp_player", "itm_book_sunstone"),
    (assign, "$leavingfaire", 1),
    (finish_mission),
  ]],

  # dlga_start:close_window.42
  [trp_bandersnatch, "start", [
  ], "Beware the Jabberwock, my son! The jaws that bite, the claws that catch!!", "close_window", [
    (troop_remove_item, "trp_player", "itm_book_sunstone"),
    (assign, "$leavingfaire", 1),
    (finish_mission),
  ]],

  # dlga_start:close_window.43
  [trp_truth, "start", [
    (eq, "$hadorper", 2),
  ], "Are you happy to see me? The Queen will be so happy to see you!", "close_window", [
  ]],

  # dlga_start:close_window.44
  [trp_truth, "start", [
    (eq, "$hadorper", 1),
  ], "Are you happy to see me? The King will be so happy to see you!", "close_window", [
  ]],

  # dlga_start:close_window.45
  [trp_lies, "start", [
    (eq, "$hadorper", 1),
  ], "Are you happy to see me? The Queen will be so happy to see you!", "close_window", [
  ]],

  # dlga_start:close_window.46
  [trp_lies, "start", [
    (eq, "$hadorper", 2),
  ], "Are you happy to see me? The King will be so happy to see you!", "close_window", [
  ]],

  # dlga_start:dum1
  [trp_tweedledum, "start", [
  ], "Hello! How nice to meet you! Are you enjoying the Faire?", "dum1", [
  ]],

  # dlga_dum1:dum2
  [trp_tweedledum|plyr, "dum1", [
  ], "Nice to meet you too! I am! Are you?", "dum2", [
  ]],

  # dlga_dum1:close_window
  [trp_tweedledum|plyr, "dum1", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_dum2:dum3
  [trp_tweedledum, "dum2", [
  ], "Why, yes I am! Thank you for asking! Is this your first time visiting?", "dum3", [
  ]],

  # dlga_dum3:dum4
  [trp_tweedledum|plyr, "dum3", [
  ], "Why, yes it is! Is it your first time? It's amazing!", "dum4", [
  ]],

  # dlga_dum3:close_window
  [trp_tweedledum|plyr, "dum3", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_dum4:dum5
  [trp_tweedledum, "dum4", [
  ], "Yes it is! It's so beautiful, isn't it? So many friendly faces to talk to!", "dum5", [
  ]],

  # dlga_dum5:start
  [trp_tweedledum|plyr, "dum5", [
  ], "I know, right? I can't believe I never came here before! Who are you again?", "start", [
  ]],

  # dlga_dum5:close_window
  [trp_tweedledum|plyr, "dum5", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_start:dee1
  [trp_tweedledee, "start", [
  ], "Hello! How nice to meet you! Are you enjoying the Faire?", "dee1", [
  ]],

  # dlga_dee1:dee2
  [trp_tweedledee|plyr, "dee1", [
  ], "Nice to meet you too! I am! Are you?", "dee2", [
  ]],

  # dlga_dee1:close_window
  [trp_tweedledee|plyr, "dee1", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_dee2:dee3
  [trp_tweedledee, "dee2", [
  ], "Why, yes I am! Thank you for asking! Is this your first time visiting?", "dee3", [
  ]],

  # dlga_dee3:dee4
  [trp_tweedledee|plyr, "dee3", [
  ], "Why, yes it is! Is it your first time? It's amazing!", "dee4", [
  ]],

  # dlga_dee3:close_window
  [trp_tweedledee|plyr, "dee3", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_dee4:dee5
  [trp_tweedledee, "dee4", [
  ], "Yes it is! It's so beautiful, isn't it? So many friendly faces to talk to!", "dee5", [
  ]],

  # dlga_dee5:start
  [trp_tweedledee|plyr, "dee5", [
  ], "I know, right? I can't believe I never came here before! Who are you again?", "start", [
  ]],

  # dlga_dee5:close_window
  [trp_tweedledee|plyr, "dee5", [
  ], "Please take this money and enjoy the Faire.", "close_window", [
    (troop_remove_gold, trp_player, 420),
  ]],

  # dlga_start:close_window.47
  [trp_rustmonster, "start", [
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (neg|ge, ":item_count", 1),
  ], "METAL???", "close_window", [
  ]],

  # dlga_start:close_window.48
  [trp_rustmonster, "start", [
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (ge, ":item_count", 1),
  ], "METAL!!!", "close_window", [
    (store_item_kind_count, ":item_count", itm_iron, trp_player),
    (troop_remove_items, 0, 148, ":item_count"),
  ]],

  # dlga_start:close_window.49
  [trp_mamad, "start", [
    (this_or_next|player_has_item, "itm_iron"),
    (this_or_next|player_has_item, "itm_dartgun"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_dartgun"),
    (this_or_next|player_has_item, "itm_sanguineblade"),
    (troop_has_item_equipped, "trp_player", "itm_sanguineblade"),
  ], "I cannot bear the irony...", "close_window", [
  ]],

  # dlga_start:close_window.50
  [trp_mamad, "start", [
    (store_item_kind_count, ":item_count", itm_coffee, trp_player),
    (store_item_kind_count, ":item_count_2", itm_tea, trp_player),
    (neg|ge, ":item_count", 1),
    (neg|ge, ":item_count_2", 1),
  ], "Welcome home.", "close_window", [
  ]],

  # dlga_start:close_window.51
  [trp_mamad, "start", [
    (store_item_kind_count, ":item_count", itm_coffee, trp_player),
    (ge, ":item_count", 1),
  ], "You look like you could use some coffee...", "close_window", [
    (troop_remove_item, "trp_player", "itm_coffee"),
    (store_random_in_range, ":rand_val", 0, 2),
    (try_begin),
      (eq, ":rand_val", 0),
      (assign, "$fairyfog", 202),
      (set_fog_distance, 9999999, 0xFF40664D),
    (else_try),
      (eq, ":rand_val", 1),
      (assign, "$leavingfaire", 1),
      (finish_mission),
    (try_end),
  ]],

  # dlga_start:close_window.52
  [trp_mamad, "start", [
    (store_item_kind_count, ":item_count", itm_tea, trp_player),
    (ge, ":item_count", 1),
  ], "You look like you could use some tea...", "close_window", [
    (troop_remove_item, "trp_player", "itm_tea"),
    (store_random_in_range, ":rand_val", 0, 2),
    (try_begin),
      (eq, ":rand_val", 0),
      (assign, "$fairyfog", 202),
      (set_fog_distance, 9999999, 0xFF40664D),
    (else_try),
      (eq, ":rand_val", 1),
      (assign, "$leavingfaire", 1),
      (finish_mission),
    (try_end),
  ]],

  # dlga_start:close_window.53
  [trp_akhadthell, "start", [
  ], "Surprise!", "close_window", [
    (modify_visitors_at_site, "scn_whalebelly"),
    (reset_visitors),
    (set_visitor, 2, "trp_player"),
    (set_visitor, 1, "trp_akhadthell"),
    (set_visitors, 3, "trp_styxpirate", 13),
    (set_visitors, 4, "trp_styxpirate", 9),
    (set_visitors, 5, "trp_styxpirate", 5),
    (set_visitors, 6, "trp_styxpirate", 1),
    (set_jump_mission, mst_whalebelly),
    (jump_to_scene, "scn_whalebelly"),
    (change_screen_mission),
  ]],

  # dlga_start:robinghost2a
  [trp_robinghost, "start", [
  ], "All is truly lost now. I am sorry to drag you through this, friend. But it could be that we are all cursed... perhaps Tuck was right. They cannot see me like this... they would be stricken in their hearts and minds. They have no will to see this through, now. Nevertheless, you and I must push on. We will fight the Sheriff of Nothing directly, you and I alone. Make ready, and we will ride. This... horse... will carry us both without burden. To put this terrible curse to rest...", "robinghost2a", [
    (assign, "$horsemanrm", 1),
  ]],

  # dlga_robinghost2a:close_window
  [trp_robinghost|plyr, "robinghost2a", [
  ], "I am ready. Let us go, then.", "close_window", [
    (jump_to_menu, "mnu_robinrushghost"),
    (finish_mission),
    (change_screen_map),
  ]],

  # dlga_robinghost2a:close_window.1
  [trp_robinghost|plyr, "robinghost2a", [
  ], "Not yet...", "close_window", [
  ]],

  # dlga_start:robinmariandead
  [trp_robin, "start", [
    (eq, "$mariandead", 42),
    (neg|eq, "$mariandone", 1),
  ], "Oh Marian... not my Marian... I cannot speak on it. I must fight on. I swore to her on her dying breath. I must fight on... poor Alan. My poor Marian...", "robinmariandead", [
  ]],

  # dlga_robinmariandead:close_window
  [trp_robin|plyr, "robinmariandead", [
  ], "Such pain...", "close_window", [
    (assign, "$mariandone", 1),
  ]],

  # dlga_start:robinmuchdead
  [trp_robin, "start", [
    (eq, "$muchdead", 42),
    (neg|eq, "$muchdone", 1),
  ], "Oh no, Much! Such a steadfast friend and companion! He and I fought with a grand King, in a noble crusade for many years. We saved each other's lives many times... we are most certainly cursed, if he could fall like this. When we were at war there were times I felt sure that some god's hand was protecting us. And now he lies beneath the wood's peat...", "robinmuchdead", [
  ]],

  # dlga_robinmuchdead:close_window
  [trp_robin|plyr, "robinmuchdead", [
  ], "Tragedy...", "close_window", [
    (assign, "$muchdone", 1),
  ]],

  # dlga_start:robinjohndead
  [trp_robin, "start", [
    (eq, "$johndead", 42),
    (neg|eq, "$johndone", 1),
  ], "Poor John. He gave his life selflessly - from the beginning, to the very end. Something wasn't right in his head, though... all death haunted him. Even just death. He was too fragile a man for such a stout form, and such dark times. Let him only ever be spoken of in reverence.", "robinjohndead", [
  ]],

  # dlga_robinjohndead:close_window
  [trp_robin|plyr, "robinjohndead", [
  ], "Indeed...", "close_window", [
    (assign, "$johndone", 1),
  ]],

  # dlga_start:robintuckdead
  [trp_robin, "start", [
    (eq, "$tuckdead", 42),
    (neg|eq, "$tuckdone", 1),
  ], "Tuck will be missed. While he was not exactly the moral pillar of the community he proclaimed himself to be, his tenacity certainly inspired us all. May his words of strength earn him a few strong drinks in the afterlife. Farewell, Tuck.", "robintuckdead", [
  ]],

  # dlga_robintuckdead:close_window
  [trp_robin|plyr, "robintuckdead", [
  ], "Farewell.", "close_window", [
    (assign, "$tuckdone", 1),
  ]],

  # dlga_start:robinalandead
  [trp_robin, "start", [
    (eq, "$alandead", 42),
    (neg|eq, "$alandone", 1),
  ], "Sad to see Alan pass like that - I saved his hand, and therefore his music career, from the Sheriff's butchers. Upon escaping I - and the guards - found that he was no less bloodthirsty than they. But it was he and I who started this merry band of desperate men. He meant well, and he adored my Marian for her love of me. Let him be remembered so, and may the afterlife be merciful to him...", "robinalandead", [
  ]],

  # dlga_robinalandead:close_window
  [trp_robin|plyr, "robinalandead", [
  ], "May it be so.", "close_window", [
    (assign, "$alandone", 1),
  ]],

  # dlga_start:robinwilldead
  [trp_robin, "start", [
    (eq, "$willdead", 42),
    (neg|eq, "$willdone", 1),
  ], "Awful. But not a terrible loss. For in fact, I knew that our Will Scarlet, my half-brother, was indeed a double-agent of the Sheriff. After the Sheriff was slain, Will had no choice but to fall in with us, the only family he ever had - for he was the bastard son of a prostitute. My father had little discretion, it seems. Will also fell to even deeper brooding than normal, after our lawman's dreaded reappearance, and I wonder now what might have been on his mind and what folly I might have lead us into...", "robinwilldead", [
  ]],

  # dlga_robinwilldead:close_window
  [trp_robin|plyr, "robinwilldead", [
  ], "A mystery...", "close_window", [
    (assign, "$willdone", 1),
  ]],

  # dlga_robinrush:robinrush2
  [trp_robin, "robinrush", [
  ], "Alright. It's now or never. May our aim be true, and may our hearts be hard as steel! Let Usherwood and Nomar be rid of this curse, and the legend of Robin Hood and his Merry Men never be forgotten! To arms!", "robinrush2", [
  ]],

  # dlga_robinrush2:close_window
  [trp_robin|plyr, "robinrush2", [
  ], "To arms!", "close_window", [
    (jump_to_menu, "mnu_robinrush"),
    (finish_mission),
    (change_screen_map),
  ]],

  # dlga_robinrush2:close_window.1
  [trp_robin|plyr, "robinrush2", [
  ], "Hold...", "close_window", [
  ]],

  # dlga_robindistract:robinrush
  [trp_robin, "robindistract", [
    (eq, "$mariansay", 7),
    (ge, "$sadmen", 2),
  ], "Sorry, friend... I've never seen Marian like this before. She will have it no other way. Prepare yourself for battle... may this not be our last!", "robinrush", [
  ]],

  # dlga_robindistract:robindistract2
  [trp_robin, "robindistract", [
  ], "Alan is indeed quite the madman... but I have seen him run like a deer. I think he is perfect for the job. Alright then, I'll set him to - oh, well there he goes already! Alright, when I give the signal, we will all rush around the righthand side of this house, across the square, and up the front steps of the opposite building, where I will personally kick in the door. Then we pour in, screaming! Hopefully, Alan will join battle with us against the Sheriff, inside... we need all the help we can get! Ready? On my mark...", "robindistract2", [
  ]],

  # dlga_robindistract2:close_window
  [trp_robin|plyr, "robindistract2", [
  ], "Ready!", "close_window", [
    (jump_to_menu, "mnu_alandistract"),
    (finish_mission),
    (change_screen_map),
  ]],

  # dlga_robindistract2:close_window.1
  [trp_robin|plyr, "robindistract2", [
  ], "Wait.", "close_window", [
  ]],

  # dlga_robindistractme:robinrush
  [trp_robin, "robindistractme", [
    (eq, "$mariansay", 7),
    (ge, "$sadmen", 2),
  ], "Sorry, friend... I've never seen Marian like this before. She will have it no other way. Prepare yourself for battle... may this not be our last!", "robinrush", [
  ]],

  # dlga_robindistractme:robindistractme2
  [trp_robin, "robindistractme", [
  ], "You are brave, my friend... I hope you can run like a deer. You are... perfect for the job. Alright then, go and make some noise. May the Gods favor you...", "robindistractme2", [
  ]],

  # dlga_robindistractme2:close_window
  [trp_robin|plyr, "robindistractme2", [
  ], "May they indeed...", "close_window", [
    (jump_to_menu, "mnu_playerdistract"),
    (finish_mission),
    (change_screen_map),
  ]],

  # dlga_robindistractme2:close_window.1
  [trp_robin|plyr, "robindistractme2", [
  ], "Wait.", "close_window", [
  ]],

  # dlga_start:robin2ff
  [trp_robin, "start", [
    (eq, "$robinsay", 7),
    (eq, "$mariandead", 42),
  ], "Do you have an ideas for a distraction? Or shall we simply kick in the door? I wonder what Marian would have wanted...", "robin2ff", [
  ]],

  # dlga_robin2ff:robinrush
  [trp_robin|plyr, "robin2ff", [
  ], "Let's rush the door!", "robinrush", [
  ]],

  # dlga_robin2ff:robindistractme
  [trp_robin|plyr, "robin2ff", [
  ], "I will make a distraction, then come in through the back while you storm the front.", "robindistractme", [
  ]],

  # dlga_start:close_window.54
  [trp_robin, "start", [
    (eq, "$robinsay", 7),
    (neg|eq, "$mariandead", 42),
    (neg|eq, "$mariansay", 7),
  ], "Discuss our plan further with the others first...", "close_window", [
  ]],

  # dlga_start:close_window.55
  [trp_robin, "start", [
    (eq, "$robinsay", 7),
    (neg|eq, "$mariandead", 42),
    (neg|eq, "$alandead", 42),
    (neg|eq, "$alansay", 7),
  ], "Discuss our plan further with the others first...", "close_window", [
  ]],

  # dlga_start:robin2f
  [trp_robin, "start", [
    (eq, "$robinsay", 7),
    (this_or_next|eq, "$mariansay", 7),
    (eq, "$mariandead", 42),
    (this_or_next|eq, "$alansay", 7),
    (eq, "$alandead", 42),
  ], "Do you have an ideas for a distraction? Or shall we simply kick in the door?", "robin2f", [
  ]],

  # dlga_robin2f:robinrush
  [trp_robin|plyr, "robin2f", [
  ], "Let's rush the door!", "robinrush", [
  ]],

  # dlga_robin2f:robindistract
  [trp_robin|plyr, "robin2f", [
    (eq, "$alansay", 7),
  ], "Alan wants to make a distraction, then come in through the back while we storm the front.", "robindistract", [
  ]],

  # dlga_robin2f:robindistractme
  [trp_robin|plyr, "robin2f", [
  ], "I will make a distraction, then come in through the back while you storm the front.", "robindistractme", [
  ]],

  # dlga_start:robin2e
  [trp_robin, "start", [
    (eq, "$robinsay", 6),
    (play_sound, "snd_Ravens"),
  ], "Well it seems the gods will be merciful... to we few, at least. For it surely cannot be a crime to kill that which is already dead. That bastard has done some unspeakable witchery to the bodies of the townspeople. His townhouse is across the square, and we must take the battle to him... but he is bound to have a personal guard. We could use a distraction. See if you can dig something up... so to speak...", "robin2e", [
  ]],

  # dlga_robin2e:close_window
  [trp_robin|plyr, "robin2e", [
  ], "Aye, Robin.", "close_window", [
    (assign, "$robinsay", 7),
  ]],

  # dlga_robinsword:robinsword2
  [trp_robin, "robinsword", [
  ], "The dirty work. That's what this is... harden your heart. Sometimes good men must do terrible things in the name of good. You could say righteousness is history's greatest lie. Everyone who wins comes up with a perfectly good excuse for every move they made on the chessboard, when the historians peek around the corner. Are you armed and well healed, friend? We will be outnumbered. When you have found your warrior's heart, we will go.", "robinsword2", [
  ]],

  # dlga_robinsword2:close_window
  [trp_robin|plyr, "robinsword2", [
  ], "I am prepared.", "close_window", [
    (party_relocate_near_party, p_main_party, p_village_4, 1),
    (modify_visitors_at_site, "scn_village_4_usherwood"),
    (reset_visitors),
    (set_visitor, 0, "trp_player"),
    (try_begin),
      (neg|eq, "$robindead", 42),
      (set_visitor, 5, "trp_robin"),
    (try_end),
    (try_begin),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 3, "trp_marian"),
    (try_end),
    (try_begin),
      (neg|eq, "$muchdead", 42),
      (set_visitor, 6, "trp_much"),
    (try_end),
    (try_begin),
      (neg|eq, "$tuckdead", 42),
      (neg|ge, "$sadmen", 2),
      (set_visitor, 4, "trp_tuck"),
    (try_end),
    (try_begin),
      (neg|eq, "$johndead", 42),
      (set_visitor, 2, "trp_john"),
    (try_end),
    (try_begin),
      (neg|eq, "$alandead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 1, "trp_alan"),
    (try_end),
    (try_begin),
      (neg|eq, "$circedead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 7, "trp_circe"),
    (try_end),
    (set_visitors, 9, "trp_patchwork", 13),
    (set_jump_mission, mst_nomar_solid_and_shade),
    (jump_to_scene, "scn_village_4_usherwood"),
    (change_screen_mission),
    (assign, "$robinsay", 6),
    (assign, "$mariansay", 6),
    (assign, "$muchsay", 6),
    (assign, "$tucksay", 6),
    (assign, "$johnsay", 6),
    (assign, "$alansay", 6),
    (assign, "$willsay", 6),
    (assign, "$johnsaves", 0),
    (assign, "$mariansaves", 0),
  ]],

  # dlga_robinsword2:close_window.1
  [trp_robin|plyr, "robinsword2", [
  ], "Not yet...", "close_window", [
  ]],

  # dlga_robindagger:robinsword
  [trp_robin, "robindagger", [
    (eq, "$mariansay", 5),
    (ge, "$sadmen", 2),
  ], "That does seem the proper course of action - but look how incensed Marian is! In spite of the tragedy that brought this out in her, I cannot deny the fierceness of her resolve. We will take Nomar head-on. May the Gods forgive us...", "robinsword", [
  ]],

  # dlga_robindagger:robindagger2
  [trp_robin, "robindagger", [
  ], "Good old Much! I knew he would bring something brilliant to the table! I'll have him construct this raft swiftly, and we will be off before food becomes an issue again... thank you for your help friend. You may have just saved an entire village their lives. Dress warmly. The Tarn River is not known for it's hospitality. Are you ready then?", "robindagger2", [
  ]],

  # dlga_robindagger2:close_window
  [trp_robin|plyr, "robindagger2", [
  ], "As I will ever be.", "close_window", [
    (try_begin),
      (eq, "$willdead", 42),
      (jump_to_menu, "mnu_boatsuccess"),
    (else_try),
      (neg|eq, "$willdead", 42),
      (eq, "$circedead", 42),
      (jump_to_menu, "mnu_boatcapsize"),
    (else_try),
      (neg|eq, "$willdead", 42),
      (neg|eq, "$circedead", 42),
      (jump_to_menu, "mnu_boatcircesaves"),
    (try_end),
    (finish_mission),
  ]],

  # dlga_robindagger2:close_window.1
  [trp_robin|plyr, "robindagger2", [
  ], "No...", "close_window", [
  ]],

  # dlga_start:close_window.56
  [trp_robin, "start", [
    (eq, "$robinsay", 5),
    (neg|eq, "$mariandead", 42),
    (neg|eq, "$mariansay", 5),
  ], "Discuss our plan further with the others first...", "close_window", [
  ]],

  # dlga_start:close_window.57
  [trp_robin, "start", [
    (eq, "$robinsay", 5),
    (neg|eq, "$muchdead", 42),
    (neg|eq, "$muchsay", 5),
  ], "Discuss our plan further with the others first...", "close_window", [
  ]],

  # dlga_start:robin2d
  [trp_robin, "start", [
    (eq, "$robinsay", 5),
    (this_or_next|eq, "$mariansay", 5),
    (eq, "$mariandead", 42),
    (this_or_next|eq, "$muchsay", 5),
    (eq, "$muchdead", 42),
  ], "What say you? Shall it be the sword or the dagger?", "robin2d", [
  ]],

  # dlga_robin2d:robinsword
  [trp_robin|plyr, "robin2d", [
  ], "The sword... Let us assault Nomar directly.", "robinsword", [
  ]],

  # dlga_robin2d:robindagger
  [trp_robin|plyr, "robin2d", [
    (eq, "$muchsay", 5),
  ], "The dagger... Much has suggested using a raft, and the river.", "robindagger", [
  ]],

  # dlga_start:robin2c
  [trp_robin, "start", [
    (eq, "$robinsay", 4),
    (play_sound, "snd_Ravens"),
  ], "Gods... will it ever stop? As I was saying, we should confront the Sheriff on his own territory. This time I personally dumped his wretched corpse, on the road outside the forest. Nomar was his base of operations in life, and I am certain he is there now, plotting his further vengeance upon us. We will fight him to the last one of us, and put an end to this curse! Who is with me?", "robin2c", [
  ]],

  # dlga_robin2c:robin3c
  [trp_robin|plyr, "robin2c", [
  ], "Hear, Hear!", "robin3c", [
  ]],

  # dlga_robin3c:robin4c
  [trp_robin, "robin3c", [
  ], "Glad you're aboard! Alan was right, you're a fighter. Now obviously, we can make a frontal assault, but the villagers are bound to respond to what they will believe is an outlaw raid... maybe there is a better, less bloody way. Let us do this democratically, as true free men and outlaws do. See if you can come up with a better plan, then come back and discuss it with me.", "robin4c", [
  ]],

  # dlga_robin4c:close_window
  [trp_robin|plyr, "robin4c", [
  ], "Alright, Robin.", "close_window", [
    (assign, "$robinsay", 5),
  ]],

  # dlga_start:close_window.58
  [trp_robin, "start", [
    (eq, "$robinsay", 3),
  ], "As you can see, morale is a bit low. You seem a realistic sort, so I feel I can confide to you that I feel a sense of impending horror. That thing... it certainly seemed dead. The second time. But I have my suspicions that it was an arrow I found in that ruin over yonder - the shaft dilapidated; the tip rusty; I added the new raven fins myself... it must have borne the curse upon it. That very same arrow I put through the Sheriff's skull. We should - hang on... hooves! We are set upon again!", "close_window", [
    (modify_visitors_at_site, "scn_sherwood"),
    (reset_visitors),
    (set_visitor, 9, "trp_player"),
    (try_begin),
      (neg|eq, "$robindead", 42),
      (set_visitor, 5, "trp_robin"),
    (try_end),
    (try_begin),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 3, "trp_marian"),
    (try_end),
    (try_begin),
      (neg|eq, "$muchdead", 42),
      (set_visitor, 6, "trp_much"),
    (try_end),
    (try_begin),
      (neg|eq, "$tuckdead", 42),
      (neg|ge, "$sadmen", 2),
      (set_visitor, 4, "trp_tuck"),
    (try_end),
    (try_begin),
      (neg|eq, "$johndead", 42),
      (set_visitor, 2, "trp_john"),
    (try_end),
    (try_begin),
      (neg|eq, "$willdead", 42),
      (set_visitor, 8, "trp_will"),
    (try_end),
    (try_begin),
      (neg|eq, "$alandead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 1, "trp_alan"),
    (try_end),
    (try_begin),
      (neg|eq, "$circedead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 7, "trp_circe"),
    (try_end),
    (set_visitor, 0, "trp_sheriff2"),
    (set_jump_mission, mst_usherwood_solid_and_shade),
    (jump_to_scene, "scn_sherwood"),
    (change_screen_mission),
    (assign, "$robinsay", 4),
    (assign, "$mariansay", 4),
    (assign, "$muchsay", 4),
    (assign, "$tucksay", 4),
    (assign, "$johnsay", 4),
    (assign, "$alansay", 4),
    (assign, "$willsay", 4),
    (assign, "$johnsaves", 0),
    (assign, "$mariansaves", 0),
  ]],

  # dlga_start:robin2b
  [trp_robin, "start", [
    (eq, "$robinsay", 2),
    (play_sound, "snd_Ravens"),
  ], "Good to see you friend, I thought we lost you in the fog. Are you alright? It seems I spoke, in jest, too quickly. We are shaken, but we will survive - we have for this long. Your eyes did not deceive you - that thing was our late Sheriff. I don't know what manner of sorcery brought him out of that ruined basement... but I no longer trust this fog... or these ravens. That is certain...", "robin2b", [
  ]],

  # dlga_robin2b:robin3b
  [trp_robin|plyr, "robin2b", [
  ], "What of the others?", "robin3b", [
  ]],

  # dlga_robin3b:robin4b
  [trp_robin, "robin3b", [
  ], "Some of them are.... very superstitious. They suspect you are the cause. Haha! I can see in your eyes, that you at least have no idea what is going on. I am inclined to believe that if there was a harbinger of doom, it was myself. I slew The Sheriff... I have enough knowledge of the dark arts to know that if anyone here is cursed, it is I...", "robin4b", [
  ]],

  # dlga_robin4b:close_window
  [trp_robin|plyr, "robin4b", [
  ], "We shall see...", "close_window", [
    (assign, "$robinsay", 3),
  ]],

  # dlga_start:close_window.59
  [trp_robin, "start", [
    (eq, "$robinsay", 1),
  ], "Hopefully you've met everybody... perhaps you might stay with us longer than the night? It is a perilous job, robbing the rich to feed ourselves, and the poor. You have the night to think on it, and if you choose to go your way - wait! Shhh... someone outside the clearing! To arms, men! We are under attack! Perhaps it is the Sheriff's cousin, here to avenge his lover's demise! Haha!", "close_window", [
    (modify_visitors_at_site, "scn_sherwood"),
    (reset_visitors),
    (set_visitor, 9, "trp_player"),
    (try_begin),
      (neg|eq, "$robindead", 42),
      (set_visitor, 5, "trp_robin"),
    (try_end),
    (try_begin),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 3, "trp_marian"),
    (try_end),
    (try_begin),
      (neg|eq, "$muchdead", 42),
      (set_visitor, 6, "trp_much"),
    (try_end),
    (try_begin),
      (neg|eq, "$tuckdead", 42),
      (neg|ge, "$sadmen", 2),
      (set_visitor, 4, "trp_tuck"),
    (try_end),
    (try_begin),
      (neg|eq, "$johndead", 42),
      (set_visitor, 2, "trp_john"),
    (try_end),
    (try_begin),
      (neg|eq, "$willdead", 42),
      (set_visitor, 8, "trp_will"),
    (try_end),
    (try_begin),
      (neg|eq, "$alandead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 1, "trp_alan"),
    (try_end),
    (try_begin),
      (neg|eq, "$circedead", 42),
      (neg|eq, "$mariandead", 42),
      (set_visitor, 7, "trp_circe"),
    (try_end),
    (set_visitor, 10, "trp_sheriff1"),
    (set_jump_mission, mst_usherwood_solid_and_shade),
    (jump_to_scene, "scn_sherwood"),
    (change_screen_mission),
    (assign, "$robinsay", 2),
    (assign, "$mariansay", 2),
    (assign, "$muchsay", 2),
    (assign, "$tucksay", 2),
    (assign, "$johnsay", 2),
    (assign, "$alansay", 2),
    (assign, "$willsay", 2),
    (assign, "$johnsaves", 0),
    (assign, "$mariansaves", 0),
  ]],

  # dlga_start:robin2a
  [trp_robin, "start", [
    (eq, "$robinsay", 0),
    (play_sound, "snd_Ravens"),
  ], "You are in luck, my friend! Ordinarily, Robin Hood and his band of Merry Men might have your coffers for our own - if you were an uncommon type. But you clearly have little to offer an entire band of outlaws, and nevertheless, it is an uncommon night! Warm yourself by the fire! There shall be no tax on warmth today - for The Sheriff is dead, curse his ruddy name...", "robin2a", [
  ]],

  # dlga_robin2a:robin3a
  [trp_robin|plyr, "robin2a", [
  ], "Was he an unjust man?", "robin3a", [
  ]],

  # dlga_robin3a:robin4a
  [trp_robin, "robin3a", [
  ], "Of the foulest kind. Murder, extortion... some crimes too abominable to be named... nothing was beneath him. The worm... but he tried to burn us out, as you can see in the ground and the air. I shot his eye out myself, and we buried his corpse in a ruin not far from here. He reigned for a bloody thirteen years, to be felled by an arrow I made myself. It was glorious! And now we are all free! Well met, friend!", "robin4a", [
  ]],

  # dlga_robin4a:close_window
  [trp_robin|plyr, "robin4a", [
  ], "Well met, mister Hood.", "close_window", [
    (assign, "$robinsay", 1),
  ]],

  # dlga_start:marianrobindead
  [trp_marian, "start", [
    (eq, "$robindead", 42),
  ], "No... not Robin... nooooo...", "marianrobindead", [
  ]],

  # dlga_marianrobindead:close_window
  [trp_marian|plyr, "marianrobindead", [
  ], "I am sorry...", "close_window", [
  ]],

  # dlga_start:mariancircedead
  [trp_marian, "start", [
    (eq, "$circedead", 42),
    (neg|eq, "$circedone", 1),
  ], "My poor Circe... raised her from a chick, I did. She taught me hawking, and I taught her friendship. She fought bravely to the last. Perhaps she was the better friend...", "mariancircedead", [
  ]],

  # dlga_mariancircedead:close_window
  [trp_marian|plyr, "mariancircedead", [
  ], "My condolences.", "close_window", [
    (assign, "$circedone", 1),
  ]],

  # dlga_start:marian2dveto
  [trp_marian, "start", [
    (this_or_next|eq, "$mariansay", 6),
    (eq, "$mariansay", 7),
    (ge, "$sadmen", 2),
  ], "We made it! The Sheriff's mansion is just on the other side of the square. Casualties may occur, but this is war, and we have already lost several of our number! We MUST rush the door - screaming! It is the only way!", "marian2dveto", [
  ]],

  # dlga_marian2dveto:close_window
  [trp_marian|plyr, "marian2dveto", [
  ], "As you wish.", "close_window", [
    (assign, "$mariansay", 7),
  ]],

  # dlga_start:marian2d
  [trp_marian, "start", [
    (this_or_next|eq, "$mariansay", 6),
    (eq, "$mariansay", 7),
    (neg|ge, "$sadmen", 2),
  ], "We made it! The Sheriff's mansion is just on the other side of the square. We have gotten this far, relatively safely. I advise we further play it safe. The real target is the Sheriff... so we need to distract his personal guard. All we need is a volunteer.", "marian2d", [
  ]],

  # dlga_marian2d:close_window
  [trp_marian|plyr, "marian2d", [
  ], "As you wish.", "close_window", [
    (assign, "$mariansay", 7),
  ]],

  # dlga_start:marian2cveto
  [trp_marian, "start", [
    (this_or_next|eq, "$mariansay", 4),
    (eq, "$mariansay", 5),
    (ge, "$sadmen", 2),
  ], "Not again! Gods and goddesses this is too much... I know robin wants to cloak and dagger this, but we must make our strike now! You saw - it had better weaponry than last time, and look what happened! Before that thing can gather further resources we must take it down. Beak and claw! Even if we have to burn the whole village! Let's go...", "marian2cveto", [
  ]],

  # dlga_marian2cveto:close_window
  [trp_marian|plyr, "marian2cveto", [
  ], "Aye, Marian.", "close_window", [
    (assign, "$mariansay", 5),
  ]],

  # dlga_start:marian2c
  [trp_marian, "start", [
    (this_or_next|eq, "$mariansay", 4),
    (eq, "$mariansay", 5),
    (neg|ge, "$sadmen", 2),
  ], "Not again! Gods and goddesses this is too much... a frontal assault might get someone killed. But the river goes just past Nomar, as you know. I suggest sneaking into the village, via the riverside fields...", "marian2c", [
  ]],

  # dlga_marian2c:close_window
  [trp_marian|plyr, "marian2c", [
  ], "Aye, Marian.", "close_window", [
    (assign, "$mariansay", 5),
  ]],

  # dlga_start:marian2b
  [trp_marian, "start", [
    (eq, "$mariansay", 2),
  ], "Well that was dreadful... but I suppose we got to celebrate that snake's demise twice now! Strange happenings, friend. I am glad you were there to see it. My cousin will never believe me when I write her about it... are you unhurt? Better rest a bit in any case.", "marian2b", [
  ]],

  # dlga_marian2b:close_window
  [trp_marian|plyr, "marian2b", [
  ], "Thank you, Marian.", "close_window", [
  ]],

  # dlga_start:marian2a
  [trp_marian, "start", [
    (eq, "$mariansay", 0),
  ], "At last, that bastard is dead... shot my poor Robin... it was a pleasure to hear him scream for his mother. For all the motherless children and childless mothers he left behind. He deserved what he got, and then some! Whew, I'd better sit a minute. Stay right there, Circe, I am just fine...", "marian2a", [
  ]],

  # dlga_marian2a:marian3a
  [trp_marian|plyr, "marian2a", [
  ], "Been a long day?", "marian3a", [
  ]],

  # dlga_marian3a:marian4a
  [trp_marian, "marian3a", [
  ], "It's been a long life! And the last five years... he burned people who didn't pay his taxes... locked them in their homes... and burned them! Well certain ones among us believe that burning is fit only for royalty, and only if done ceremoniously. So we unceremoniously threw him in an open pit of a basement up there, and let the ravens do their worst. Circe... she wouldn't even go near him. 'Course, she doesn't care for the ravens either. So many of them around lately...", "marian4a", [
  ]],

  # dlga_marian4a:close_window
  [trp_marian|plyr, "marian4a", [
  ], "Indeed, there are, aren't there...", "close_window", [
  ]],

  # dlga_start:tucktwodeaths
  [trp_tuck, "start", [
    (this_or_next|ge, "$sadmen", 2),
    (eq, "$robindead", 42),
  ], "Alright... ya got me, oh powers that be. Hic! I've drunk far too much ale to raise a fist... much less another tankard. I'm useless. This war on this blasphemous thing is pointless. We'll all die anyway... rather be too drunk to look into those empty sockets again. Gods forgive my wicked tongue...", "tucktwodeaths", [
  ]],

  # dlga_tucktwodeaths:close_window
  [trp_tuck|plyr, "tucktwodeaths", [
  ], "Take it easy, Friar...", "close_window", [
  ]],

  # dlga_start:close_window.60
  [trp_tuck, "start", [
    (eq, "$tucksay", 6),
  ], "Ugh! Gods, I'm gonna be sick... ugh. Okay. That's over now, anyway. Robin is right - and such dark magic I have never laid eyes on before this day. The villagers... milling about, dead as posts... I did not bring a large enough barrel of ale. Let's finish this before I sober up...", "close_window", [
  ]],

  # dlga_start:tuck2c
  [trp_tuck, "start", [
    (eq, "$tucksay", 4),
  ], "Last night I had a vision in my dreams... an old raven, worn of feathers atop its head, like me own, perched upon a gravestone... and as I looked, I beheld that it had Robin's name engraved therupon! The great black bird croaked but one word: 'Nevermore!' Suddenly an arrow struck it in the eye, pinning it to the stone! It started screaming... like a man screams...", "tuck2c", [
  ]],

  # dlga_tuck2c:tuck3c
  [trp_tuck|plyr, "tuck2c", [
  ], "How terrifying...", "tuck3c", [
  ]],

  # dlga_tuck3c:tuck4c
  [trp_tuck, "tuck3c", [
  ], "It was! And as I turned around, I see it was the Sheriff who fired that arrow - leveling another at me own eyes... and he lets fly the shaft! And that was when I awoke, screaming and drowning in cold sweat! 'Twas an omen, I say! That blasted antique arrow Robin found in that ruin up the hill must have been cursed! And then he shed blood with it... on this ground. We can only kill the Sheriff elsewhere... this land will make him rise again every time...", "tuck4c", [
  ]],

  # dlga_tuck4c:close_window
  [trp_tuck|plyr, "tuck4c", [
  ], "Good counsel, Friar...", "close_window", [
  ]],

  # dlga_start:tuck2b
  [trp_tuck, "start", [
    (eq, "$tucksay", 2),
  ], "Stay back! I may not be much of a seer, and I might've done my fair share of wickedness, but all I know is... you showed up, and suddenly the dead are rising from the grave! I haven't enough ale for this...", "tuck2b", [
  ]],

  # dlga_tuck2b:tuck3b
  [trp_tuck|plyr, "tuck2b", [
  ], "This was not my doing. Clearly Robin shot The Sheriff.", "tuck3b", [
  ]],

  # dlga_tuck3b:tuck4b
  [trp_tuck, "tuck3b", [
  ], "Ye don't require consent to be cursed, fool! If there be a dark charm upon you, how would you know? You look as green as the leaves on the trees were, before that twice-dead cadaver set fire to the grass! Maybe we're all cursed! This fog is bewitched, I tell you... now be off! I must collect my thoughts... and my tankard...", "tuck4b", [
  ]],

  # dlga_tuck4b:close_window
  [trp_tuck|plyr, "tuck4b", [
  ], "As you wish, Tuck...", "close_window", [
  ]],

  # dlga_start:tuck2a
  [trp_tuck, "start", [
    (eq, "$tucksay", 0),
  ], "Gods damn the birds... we put out some bread, in the hopes they stop making off with our bloody coins! It's enough to drive a man to drink - if I needed any other reason to raise a pint tonight, but that no-good Sheriff's demise! Was that a good shot! That man Robin Hood - could blind a sparrow halfway around the world I'd wager!", "tuck2a", [
  ]],

  # dlga_tuck2a:tuck3a
  [trp_tuck|plyr, "tuck2a", [
  ], "You would bet on such a thing?", "tuck3a", [
  ]],

  # dlga_tuck3a:tuck4a
  [trp_tuck, "tuck3a", [
  ], "Aye surely! And I abhor gambling friend, and the corruption and men who follow in its wake, like the late Sheriff. He tried to tax the temple coffers! And when I rebuked him for it, I barely got out with my life! Burned my temple to the ground, curse him! May his soul wallow forever, in whatever ghastly purgatory the darkest gods see fit... cheers!", "tuck4a", [
  ]],

  # dlga_tuck4a:close_window
  [trp_tuck|plyr, "tuck4a", [
  ], "Dark times.", "close_window", [
  ]],

  # dlga_start:willrobindead
  [trp_will, "start", [
    (eq, "$robindead", 42),
  ], "That escalated quickly...", "willrobindead", [
  ]],

  # dlga_willrobindead:close_window
  [trp_will|plyr, "willrobindead", [
  ], "Terrible...", "close_window", [
  ]],

  # dlga_start:will2c
  [trp_will, "start", [
    (eq, "$willsay", 4),
  ], "Necromancy. I knew it... this land is tainted with some rotting presence. Something in the air tonight... the fear is palpable. Is it not thrilling?", "will2c", [
  ]],

  # dlga_will2c:close_window
  [trp_will|plyr, "will2c", [
  ], "It is not...", "close_window", [
  ]],

  # dlga_start:will2b
  [trp_will, "start", [
    (eq, "$willsay", 2),
  ], "Strange happenings, indeed. Something very old and evil is at work here...", "will2b", [
  ]],

  # dlga_will2b:close_window
  [trp_will|plyr, "will2b", [
  ], "It certainly seems so...", "close_window", [
  ]],

  # dlga_start:will2a
  [trp_will, "start", [
    (eq, "$willsay", 0),
  ], "Evening. Don't have too much fun, now...", "will2a", [
  ]],

  # dlga_will2a:close_window
  [trp_will|plyr, "will2a", [
  ], "I wont. Will.", "close_window", [
  ]],

  # dlga_start:johnrobindead
  [trp_john, "start", [
    (eq, "$robindead", 42),
  ], "Oh, Robin... don't know if I can go on anymore. The ale just wont touch make it go away...", "johnrobindead", [
  ]],

  # dlga_johnrobindead:close_window
  [trp_john|plyr, "johnrobindead", [
  ], "Hang in there, John...", "close_window", [
  ]],

  # dlga_start:johncircedead
  [trp_john, "start", [
    (eq, "$circedead", 42),
    (neg|eq, "$circedonej", 1),
  ], "Marian's bird... I coulda saved her somehow, I just know it. Damn it John... look at Marian... curse me... ", "johncircedead", [
  ]],

  # dlga_johncircedead:close_window
  [trp_john|plyr, "johncircedead", [
  ], "Sad.", "close_window", [
    (assign, "$circedonej", 1),
  ]],

  # dlga_start:close_window.61
  [trp_john, "start", [
    (eq, "$johnsay", 6),
  ], "Such sorcery... glad you made it this far, mate. Now for the fun part, aye? Haha! Sorry, you're right. Tis no time for jest. I'll keep me big mouth shut, I will...", "close_window", [
  ]],

  # dlga_start:john2c
  [trp_john, "start", [
    (eq, "$johnsay", 4),
  ], "Did ya see that? Gods forsaken! Darkness upon us! I can't take it! I need another drink... or a slap! Did ya see that? Gods help us... Shove on, then! Can't ya tell when a man is having anxiety? Go talk to Robin... or someone else! Sorry...", "john2c", [
  ]],

  # dlga_john2c:close_window
  [trp_john|plyr, "john2c", [
  ], "Yes John...", "close_window", [
  ]],

  # dlga_start:john2b
  [trp_john, "start", [
    (eq, "$johnsay", 2),
  ], "Ya see? I knew something was a-brewin'! Now, I'm not saying you had anything to do with it... but if you didn't, you must have the worst luck in Calradia to show up on this night! Or one of us does... someone's gonna die, I just know it... Gods, I need a drink...", "john2b", [
  ]],

  # dlga_john2b:close_window
  [trp_john|plyr, "john2b", [
  ], "I think we could all use one, John.", "close_window", [
  ]],

  # dlga_start:john2a
  [trp_john, "start", [
    (eq, "$johnsay", 0),
  ], "Hm? Oh hey there stranger! I see Robin has given you quarter tonight, and well that he should! All men should be free tonight... but I don't know. Maybe I had too much to drink, or something... I should be happy, but it's the way The Sheriff died. 'Twas not fast, and Tuck... he said some things. Cruel things... things ya don't say when a man is dyin', even if he's yer enemy. I got a bad feelin', deep down in my gut... somethin' aint right...", "john2a", [
  ]],

  # dlga_john2a:close_window
  [trp_john|plyr, "john2a", [
  ], "Heavy, John...", "close_window", [
  ]],

  # dlga_start:muchrobindead
  [trp_much, "start", [
    (eq, "$robindead", 42),
  ], "I can't even... I wont believe it! Robin? Dead? No...", "muchrobindead", [
  ]],

  # dlga_muchrobindead:close_window
  [trp_much|plyr, "muchrobindead", [
  ], "Alas, it is true...", "close_window", [
  ]],

  # dlga_start:muchonedeath
  [trp_much, "start", [
    (neg|eq, "$mariandead", 42),
    (ge, "$sadmen", 1),
    (neg|eq, "$muchnoheal", 1),
  ], "You see? Someone dead now! She did nothing! Don't look at me like that! I'll not let that witch near me, even if I'm dying! Y'hear me? Even if I'm DYING!!", "muchonedeath", [
  ]],

  # dlga_muchonedeath:close_window
  [trp_much|plyr, "muchonedeath", [
  ], "You are hysterical, Much...", "close_window", [
    (assign, "$muchnoheal", 1),
  ]],

  # dlga_start:much2d
  [trp_much, "start", [
    (eq, "$muchsay", 6),
  ], "Success. Course, I knew it would be! My good man Robin over there has quite the head on his shoulders, ya see. Got us through many a scrape, he has. We killed a dragon once, you know... looked more like an ugly log with teeth to me! What a fight it put up! Never did find it's treasure... but after the things I've seen, I'm not sure the fairy tales got it all right in the end anyway...", "much2d", [
  ]],

  # dlga_much2d:close_window
  [trp_much|plyr, "much2d", [
  ], "And they lived happily ever after...", "close_window", [
  ]],

  # dlga_start:much2c
  [trp_much, "start", [
    (this_or_next|eq, "$muchsay", 4),
    (eq, "$muchsay", 5),
  ], "Of all the wicked... hm. Well, I daresay Robin is right, as usual. And there just has to be a better way in... say! I suppose I could make some kind of raft! As a matter of fact, there are some dead cottonwoods in a swamp inlet on the near bank of the river. Nice hollow trunks, some scrap board, and some sturdy nails should do it... but I shouldn't get ahead of myself. 'Tis up to Robin, of course.", "much2c", [
  ]],

  # dlga_much2c:close_window
  [trp_much|plyr, "much2c", [
  ], "Good thinking, Much...", "close_window", [
    (assign, "$muchsay", 5),
  ]],

  # dlga_start:much2b
  [trp_much, "start", [
    (eq, "$muchsay", 2),
  ], "Dear gods, I never saw anything like that in my life - not even during those bloody wars! And did you see her, practically standing there like a damsel... a liability, I tell ya! But forget I said anything. So long as Robin is happy and alive, I'm happy too.", "much2b", [
  ]],

  # dlga_much2b:much3b
  [trp_much|plyr, "much2b", [
  ], "You're turning green, Much.", "much3b", [
  ]],

  # dlga_much3b:close_window
  [trp_much, "much3b", [
  ], "Am I? Of all the odd... hey now! Not funny...", "close_window", [
  ]],

  # dlga_start:much2a
  [trp_much, "start", [
    (eq, "$muchsay", 0),
  ], "Pretty wont win wars! We went through all that crusading, and he nearly gets himself killed, saving her! Hmph! Now don't look at me like that... Robin is gold in my book - saved me head and shoulders many times, he has. An' I had plenty o' the drink tonight... seen men die plenty, but that one took the cake...", "much2a", [
  ]],

  # dlga_much2a:much3a
  [trp_much|plyr, "much2a", [
  ], "Brutal, was it?", "much3a", [
  ]],

  # dlga_much3a:much4a
  [trp_much, "much3a", [
  ], "Aye and then some... but what shook me was Robin getting wounded. An inch to the right and he'd have been done fer! Took down The Sheriff a blink later, with the arrow still stuck right through him! That Marian... well she did remove it, and he's fine now, bless him. Curse that Sheriff... but it's all better now. Nobody getting hurt anymore - I just had a little too much drink, is all. Don't mind me...", "much4a", [
  ]],

  # dlga_much4a:close_window
  [trp_much|plyr, "much4a", [
  ], "I wont mind Much.", "close_window", [
  ]],

  # dlga_start:circerobindead
  [trp_circe, "start", [
    (eq, "$robindead", 42),
  ], "Scree...", "circerobindead", [
  ]],

  # dlga_circerobindead:close_window
  [trp_circe|plyr, "circerobindead", [
  ], "I know...", "close_window", [
  ]],

  # dlga_start:circemariandead
  [trp_circe, "start", [
    (eq, "$mariandead", 42),
  ], "SCREE!", "circemariandead", [
  ]],

  # dlga_circemariandead:close_window
  [trp_circe|plyr, "circemariandead", [
  ], "Ow! She bit me! She's gone feral...", "close_window", [
  ]],

  # dlga_start:circe2a
  [trp_circe, "start", [
  ], "Scree!!!", "circe2a", [
  ]],

  # dlga_circe2a:close_window
  [trp_circe|plyr, "circe2a", [
  ], "Hello Circe.", "close_window", [
  ]],

  # dlga_start:alanrobindead
  [trp_alan, "start", [
    (eq, "$robindead", 42),
  ], "N-no... no, NO!!! NO!!! I can't!!! I NEED to... But the words wont come! Leave me be! He is GONE!!! All is LOST!!!", "alanrobindead", [
  ]],

  # dlga_alanrobindead:close_window
  [trp_alan|plyr, "alanrobindead", [
  ], "Oh my.", "close_window", [
  ]],

  # dlga_start:alanmariandead
  [trp_alan, "start", [
    (eq, "$mariandead", 42),
  ], "N-no... no, NO!!! NO!!! I can't!!! I NEED to... But the words wont come! Leave me be! She is GONE!!! All is LOST!!!", "alanmariandead", [
  ]],

  # dlga_alanmariandead:close_window
  [trp_alan|plyr, "alanmariandead", [
  ], "Oh my.", "close_window", [
  ]],

  # dlga_start:alan2d
  [trp_alan, "start", [
    (this_or_next|eq, "$alansay", 6),
    (eq, "$alansay", 7),
  ], "Glory be to ya, sir! I tell you, I don't like rivers. Good to have me legs on firm land, friend. So the Sheriff's place is just over there, yep. Be a shame if it was full of beautiful and deadly assassin concubines, born and raised on the streets of Narra... hey that would be a good song, wouldn't it? I think I might wander over to the vineyard there, and make water from me wine, as I sing loudly of the Good Sheriff's demise. Then I might sneak around back, as you take the front, and slit that lizard's wizard... I can run like the wind my friend. Iffn' Robin allows, of course.", "alan2d", [
  ]],

  # dlga_alan2d:close_window
  [trp_alan|plyr, "alan2d", [
  ], "I will take that into consideration...", "close_window", [
    (assign, "$alansay", 7),
  ]],

  # dlga_start:close_window.62
  [trp_alan, "start", [
    (eq, "$alansay", 4),
  ], "Holy Hades! Nearly lost my head there! Gonna have to get me one of those coachguns... I really shouldn't be having so much fun, should I? Everyone else looks oh-so-serious. I'll just be over here, writing war chanties and drinking to that Nothing's demise... hahaha...", "close_window", [
  ]],

  # dlga_start:alan2b
  [trp_alan, "start", [
    (eq, "$alansay", 2),
  ], "Well, then. That battle will make quite an addition to the song... you fought well. Maybe we can trust you. Maybe not. Got my eye on you. That was no small trick, that - and whoever did it is gonna pay, for frightening Marian. She don't show it, but I saw the look on her face when she saw the body of that thing... threw it in the river, we did. It should be waving farewell to the fields of Nomar as we speak...", "alan2b", [
  ]],

  # dlga_alan2b:close_window
  [trp_alan|plyr, "alan2b", [
  ], "Good riddance.", "close_window", [
  ]],

  # dlga_start:alan2a
  [trp_alan, "start", [
    (eq, "$alansay", 0),
  ], "No, no... no more music! How else am I to have time to write the ballad of - oh it's you... you lucky... well today is everyone's lucky day isn't it? Like the day I met Sir Hood, there. The Sheriff had a mind to cut off my hand, for writing a tune about a love affair between him and his cousin - no sense of humor, you see. Well Robin knows good music when he hears it, and made us both outlaws for rescuing me that day. I owe him my life. So do you, today...", "alan2a", [
  ]],

  # dlga_alan2a:alan3a
  [trp_alan|plyr, "alan2a", [
  ], "Meaning?", "alan3a", [
  ]],

  # dlga_alan3a:alan4a
  [trp_alan, "alan3a", [
  ], "Curse that Sheriff! But he's gone now! Haha! And meaning, friend, that you look like a fighter - and I'm the one who puts the fighters down quick. Old Betsy makes sure its fast. After all... standing against us is standing with The Sheriff. And until today, that was a perilous position to be in, friend. Aren't we fortunate? Enjoy the fire. I'll be enjoying the demise of The Sheriff of Nothing!", "alan4a", [
  ]],

  # dlga_alan4a:close_window
  [trp_alan|plyr, "alan4a", [
  ], "Alright, Alan...", "close_window", [
  ]],

  # dlga_start:manhunter_talk_b
  [pt_manhunters|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|eq, "$background_answer_4", cb4_convict),
  ], "Hey, you there! You seen any outlaws around here?", "manhunter_talk_b", [
  ]],

  # dlga_manhunter_talk_b:manhunter_talk_b1
  [pt_manhunters|plyr|party_tpl, "manhunter_talk_b", [
  ], "Yes, they went this way about an hour ago.", "manhunter_talk_b1", [
  ]],

  # dlga_manhunter_talk_b1:close_window
  [pt_manhunters|party_tpl, "manhunter_talk_b1", [
  ], "I knew it! Come on, lads, lets go get these bastards! Thanks a lot, friend.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_manhunter_talk_b:manhunter_talk_b2
  [pt_manhunters|plyr|party_tpl, "manhunter_talk_b", [
  ], "No, haven't seen any outlaws lately.", "manhunter_talk_b2", [
  ]],

  # dlga_manhunter_talk_b2:close_window
  [pt_manhunters|party_tpl, "manhunter_talk_b2", [
  ], "Bah. They're holed up in this country like rats, but we'll smoke them out yet. Sooner or later.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:manhunter_talk_c
  [pt_manhunters|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$background_answer_4", cb4_convict),
  ], "Hey, you there! Thought you could get away with it did you? The artist could have done better - but that is your face on the poster alright - Wanted: Dead or alive - For the heinous killing of the Halmar Chief of Mining. So we can do this the easy way, or the hard way...", "manhunter_talk_c", [
  ]],

  # dlga_manhunter_talk_c:manhunter_talk_c1
  [pt_manhunters|plyr|party_tpl, "manhunter_talk_c", [
  ], "I'll go quietly... take me prisoner.", "manhunter_talk_c1", [
  ]],

  # dlga_manhunter_talk_c1:close_window
  [pt_manhunters|party_tpl, "manhunter_talk_c1", [
  ], "And here I was looking forward to a struggle. Oh well, your execution should prove entertaining enough...", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (try_begin),
      (neg|eq, "$headlesscurse", 1),
      (neg|eq, "$infected", 1),
      (neg|eq, "$infected", 2),
      (neg|eq, "$infected", 3),
      (neg|eq, "$infected", 4),
      (neg|eq, "$infected", 5),
      (neg|eq, "$lichdom", 1),
      (neg|eq, "$deathitself", 1),
      (store_random_in_range, ":rand_val", 1, 6),
      (try_begin),
        (eq, ":rand_val", 1),
        (jump_to_menu, "mnu_convictexecution1"),
      (else_try),
        (eq, ":rand_val", 2),
        (jump_to_menu, "mnu_convictexecution2"),
      (else_try),
        (eq, ":rand_val", 3),
        (jump_to_menu, "mnu_convictexecution3"),
      (else_try),
        (eq, ":rand_val", 4),
        (jump_to_menu, "mnu_convictexecution4"),
      (else_try),
        (eq, ":rand_val", 5),
        (jump_to_menu, "mnu_convictexecution5"),
      (try_end),
    (else_try),
      (jump_to_menu, "mnu_convictexecution6"),
    (try_end),
  ]],

  # dlga_manhunter_talk_c:manhunter_talk_c2
  [pt_manhunters|plyr|party_tpl, "manhunter_talk_c", [
  ], "I'll never surrender!", "manhunter_talk_c2", [
  ]],

  # dlga_manhunter_talk_c2:close_window
  [pt_manhunters|party_tpl, "manhunter_talk_c2", [
  ], "Time for some fun, men...", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:alchemist_talk_b
  [pt_alchemists|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|eq, "$background_answer_4", cb4_convict),
  ], "Hey, you there! You seen any evil around here?", "alchemist_talk_b", [
  ]],

  # dlga_alchemist_talk_b:alchemist_talk_b1
  [pt_alchemists|plyr|party_tpl, "alchemist_talk_b", [
  ], "Define evil.", "alchemist_talk_b1", [
  ]],

  # dlga_alchemist_talk_b1:close_window
  [pt_alchemists|party_tpl, "alchemist_talk_b1", [
  ], "That which consumes humanity to survive, friend. Disease, undeath and cannibalism. That town at the foot of the mountain is the very citadel of the dark arts - and we watch its comings and goings closely, mind you... beware its walls, and farewell! Onward men! The hunt continues!", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_alchemist_talk_b:alchemist_talk_b2
  [pt_alchemists|plyr|party_tpl, "alchemist_talk_b", [
  ], "I have seen nothing.", "alchemist_talk_b2", [
  ]],

  # dlga_alchemist_talk_b2:close_window
  [pt_alchemists|party_tpl, "alchemist_talk_b2", [
  ], "Bah. You're blind then. Or maybe you're a sympathizer. Either way, we'll destroy something fouler than you before the night is done.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:alchemist_talk_c
  [pt_alchemists|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$background_answer_4", cb4_convict),
  ], "Hey, you there! Thought you could get away with it did you? The artist could have done better - but that is your face on the poster alright - Wanted: Dead or alive - For the heinous killing of the Halmar Chief of Mining. So we can do this the easy way, or the hard way...", "alchemist_talk_c", [
  ]],

  # dlga_alchemist_talk_c:alchemist_talk_c1
  [pt_alchemists|plyr|party_tpl, "alchemist_talk_c", [
  ], "I'll go quietly... take me prisoner.", "alchemist_talk_c1", [
  ]],

  # dlga_alchemist_talk_c1:close_window
  [pt_alchemists|party_tpl, "alchemist_talk_c1", [
  ], "And here I was looking forward to a struggle. Oh well, your execution should prove entertaining enough...", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (try_begin),
      (neg|eq, "$headlesscurse", 1),
      (neg|eq, "$infected", 1),
      (neg|eq, "$infected", 2),
      (neg|eq, "$infected", 3),
      (neg|eq, "$infected", 4),
      (neg|eq, "$infected", 5),
      (neg|eq, "$lichdom", 1),
      (neg|eq, "$deathitself", 1),
      (store_random_in_range, ":rand_val", 1, 6),
      (try_begin),
        (eq, ":rand_val", 1),
        (jump_to_menu, "mnu_convictexecution1"),
      (else_try),
        (eq, ":rand_val", 2),
        (jump_to_menu, "mnu_convictexecution2"),
      (else_try),
        (eq, ":rand_val", 3),
        (jump_to_menu, "mnu_convictexecution3"),
      (else_try),
        (eq, ":rand_val", 4),
        (jump_to_menu, "mnu_convictexecution4"),
      (else_try),
        (eq, ":rand_val", 5),
        (jump_to_menu, "mnu_convictexecution5"),
      (try_end),
    (else_try),
      (jump_to_menu, "mnu_convictexecution6"),
    (try_end),
  ]],

  # dlga_alchemist_talk_c:alchemist_talk_c2
  [pt_alchemists|plyr|party_tpl, "alchemist_talk_c", [
  ], "I'll never surrender!", "alchemist_talk_c2", [
  ]],

  # dlga_alchemist_talk_c2:close_window
  [pt_alchemists|party_tpl, "alchemist_talk_c2", [
  ], "Time for some fun, men...", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:slayer_talk_b
  [pt_slayers|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (neg|eq, "$background_answer_4", cb4_convict),
  ], "You there! Have you seen any evil around here?", "slayer_talk_b", [
  ]],

  # dlga_slayer_talk_b:slayer_talk_b1
  [pt_slayers|plyr|party_tpl, "slayer_talk_b", [
  ], "Define evil.", "slayer_talk_b1", [
  ]],

  # dlga_slayer_talk_b1:close_window
  [pt_slayers|party_tpl, "slayer_talk_b1", [
  ], "That which consumes humanity to survive, friend. Disease, undeath and cannibalism. That town at the foot of the mountain is the very citadel of the dark arts - and we watch its comings and goings closely, mind you... beware its walls, and farewell! Onward men! The hunt continues!", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_slayer_talk_b:slayer_talk_b2
  [pt_slayers|plyr|party_tpl, "slayer_talk_b", [
  ], "I have seen nothing.", "slayer_talk_b2", [
  ]],

  # dlga_slayer_talk_b2:close_window
  [pt_slayers|party_tpl, "slayer_talk_b2", [
  ], "Bah. You're blind then. Or maybe you're a sympathizer. Either way, we'll destroy something fouler than you before the night is done.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_slayer_talk_b:slayer_talk_b3
  [pt_slayers|plyr|party_tpl, "slayer_talk_b", [
    (eq, "$curespoken", 1),
  ], "Yes! I require a talisman against Evil!", "slayer_talk_b3", [
  ]],

  # dlga_slayer_talk_b3:close_window
  [pt_slayers|party_tpl, "slayer_talk_b3", [
  ], "Alas! I have but one Amulet with me... but you look like you need it more than I, friend. Take it, and God speed!", "close_window", [
    (troop_add_item, "trp_player", "itm_book_slayeramulet"),
    (assign, "$curespoken", 2),
    (store_current_hours, ":cur_hours"),
    (val_add, ":cur_hours", 72),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, ":cur_hours"),
    (party_ignore_player, "$g_encountered_party", 72),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:slayer_talk_c
  [pt_slayers|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (eq, "$background_answer_4", cb4_convict),
  ], "Hey, you there! Thought you could get away with it did you? The artist could have done better - but that is your face on the poster alright - Wanted: Dead or alive - For the heinous killing of the Halmar Chief of Mining. So we can do this the easy way, or the hard way...", "slayer_talk_c", [
  ]],

  # dlga_slayer_talk_c:slayer_talk_c1
  [pt_slayers|plyr|party_tpl, "slayer_talk_c", [
  ], "I'll go quietly... take me prisoner.", "slayer_talk_c1", [
  ]],

  # dlga_slayer_talk_c1:close_window
  [pt_slayers|party_tpl, "slayer_talk_c1", [
  ], "And here I was looking forward to a struggle. Oh well, your execution should prove entertaining enough...", "close_window", [
    (assign, "$g_leave_encounter", 1),
    (try_begin),
      (neg|eq, "$headlesscurse", 1),
      (neg|eq, "$infected", 1),
      (neg|eq, "$infected", 2),
      (neg|eq, "$infected", 3),
      (neg|eq, "$infected", 4),
      (neg|eq, "$infected", 5),
      (neg|eq, "$lichdom", 1),
      (neg|eq, "$deathitself", 1),
      (store_random_in_range, ":rand_val", 1, 6),
      (try_begin),
        (eq, ":rand_val", 1),
        (jump_to_menu, "mnu_convictexecution1"),
      (else_try),
        (eq, ":rand_val", 2),
        (jump_to_menu, "mnu_convictexecution2"),
      (else_try),
        (eq, ":rand_val", 3),
        (jump_to_menu, "mnu_convictexecution3"),
      (else_try),
        (eq, ":rand_val", 4),
        (jump_to_menu, "mnu_convictexecution4"),
      (else_try),
        (eq, ":rand_val", 5),
        (jump_to_menu, "mnu_convictexecution5"),
      (try_end),
    (else_try),
      (jump_to_menu, "mnu_convictexecution6"),
    (try_end),
  ]],

  # dlga_slayer_talk_c:slayer_talk_c2
  [pt_slayers|plyr|party_tpl, "slayer_talk_c", [
  ], "I'll never surrender!", "slayer_talk_c2", [
  ]],

  # dlga_slayer_talk_c2:close_window
  [pt_slayers|party_tpl, "slayer_talk_c2", [
  ], "Time for some fun, men...", "close_window", [
    (encounter_attack),
  ]],

  # dlga_slayer_talk_c:slayer_talk_c3
  [pt_slayers|plyr|party_tpl, "slayer_talk_c", [
    (eq, "$curespoken", 1),
  ], "Stop! I require a talisman against Evil!", "slayer_talk_c3", [
  ]],

  # dlga_slayer_talk_c3:close_window
  [pt_slayers|party_tpl, "slayer_talk_c3", [
  ], "Alas! I have but one Amulet with me... but you look like you need it more than I, friend. Take it, and God speed! Next time we meet it will be a different story!", "close_window", [
    (troop_add_item, "trp_player", "itm_book_slayeramulet"),
    (assign, "$curespoken", 2),
    (store_current_hours, ":cur_hours"),
    (val_add, ":cur_hours", 72),
    (party_set_slot, "$g_encountered_party", slot_party_ignore_player_until, ":cur_hours"),
    (party_ignore_player, "$g_encountered_party", 72),
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:looters_1
  [pt_looters|party_tpl|auto_proceed, "start", [
    (eq, "$talk_context", tc_party_encounter),
  ], "Warning: This line should never be displayed.", "looters_1", [
    (str_store_string, s11, "@It's your money or your life, {mate/girlie}. No sudden moves or we'll run you through."),
    (str_store_string, s12, "@Lucky for you, you caught me in a good mood. Give us all your coin and I might just let you live."),
    (str_store_string, s13, "@This a robbery, eh? I givin' you one chance to hand over everythin' you got, or me and my mates'll kill you. Understand?"),
    (store_random_in_range, ":random", 11, 14),
    (str_store_string_reg, s4, ":random"),
    (play_sound, "snd_encounter_looters"),
  ]],

  # dlga_looters_1:looters_2
  [pt_looters|party_tpl, "looters_1", [
  ], "{s4}", "looters_2", [
  ]],

  # dlga_looters_2:close_window
  [pt_looters|plyr|party_tpl, "looters_2", [
    (store_character_level, reg1, trp_player),
    (neg|ge, reg1, 4),
  ], "I'm not afraid of you lot. Fight me if you dare!", "close_window", [
    (encounter_attack),
  ]],

  # dlga_looters_2:close_window.1
  [pt_looters|plyr|party_tpl, "looters_2", [
    (store_character_level, reg1, trp_player),
    (ge, reg1, 4),
  ], "You'll have nothing of mine but cold steel, scum.", "close_window", [
    (encounter_attack),
  ]],

  # dlga_start:village_farmer_talk
  [pt_village_farmers|party_tpl, "start", [
    (eq, "$talk_context", tc_party_encounter),
    (agent_play_sound, "$g_talk_agent", snd_encounter_farmers),
  ], " My {lord/lady}, we're only poor farmers from the village of {s11}. {reg1?We are taking our products to the market at {s12}.:We are returning from the market at {s12} back to our village.}", "village_farmer_talk", [
    (party_get_slot, ":target_center", "$g_encountered_party", slot_party_ai_object),
    (party_get_slot, ":home_center", "$g_encountered_party", slot_party_home_center),
    (party_get_slot, ":market_town", ":home_center", slot_village_market_town),
    (str_store_party_name, s11, ":home_center"),
    (str_store_party_name, s12, ":market_town"),
    (assign, reg1, 1),
    (try_begin),
      (party_slot_eq, ":target_center", slot_party_type, spt_village),
      (assign, reg1, 0),
    (try_end),
  ]],

  # dlga_village_farmer_talk:close_window
  [anyone|plyr, "village_farmer_talk", [
  ], "We'll see how poor you are after I take what you've got!", "close_window", [
    (party_get_slot, ":home_center", "$g_encountered_party", slot_party_home_center),
    (party_get_slot, ":market_town", ":home_center", slot_village_market_town),
    (party_get_slot, ":village_owner", ":home_center", slot_town_lord),
    (call_script, "script_change_player_relation_with_center", ":home_center", -4),
    (call_script, "script_change_player_relation_with_center", ":market_town", -2),
    (call_script, "script_change_player_relation_with_troop", ":village_owner", -2),
    (store_relation, ":rel", "$g_encountered_party_faction", "fac_player_supporters_faction"),
    (try_begin),
      (gt, ":rel", 0),
      (val_sub, ":rel", 5),
    (try_end),
    (val_sub, ":rel", 3),
    (call_script, "script_set_player_relation_with_faction", "$g_encountered_party_faction", ":rel"),
  ]],

  # dlga_village_farmer_talk:close_window.1
  [anyone|plyr, "village_farmer_talk", [
  ], "Carry on, then. Farewell.", "close_window", [
    (assign, "$g_leave_encounter", 1),
  ]],

  # dlga_start:member_castellan_talk
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_player_companion),
    (party_slot_eq, "$g_encountered_party", slot_party_type, spt_castle),
    (party_get_num_companion_stacks, ":num_stacks", "$g_encountered_party"),
    (ge, ":num_stacks", 1),
    (party_stack_get_troop_id, ":castle_leader", "$g_encountered_party", 0),
    (eq, ":castle_leader", "$g_talk_troop"),
    (eq, "$talk_context", tc_town_talk),
  ], "Yes, {playername}? What can I do for you?", "member_castellan_talk", [
  ]],

  # dlga_member_castellan_pretalk:member_castellan_talk
  [anyone, "member_castellan_pretalk", [
  ], "Anything else?", "member_castellan_talk", [
  ]],

  # dlga_member_castellan_talk:member_review_castle_garrison
  [anyone|plyr, "member_castellan_talk", [
  ], "I want to review the castle garrison.", "member_review_castle_garrison", [
  ]],

  # dlga_member_review_castle_garrison:member_castellan_pretalk
  [anyone, "member_review_castle_garrison", [
  ], "Of course. Here are our lists, let me know of any changes you require...", "member_castellan_pretalk", [
    (change_screen_exchange_members, 0),
  ]],

  # dlga_member_castellan_talk:member_review_castellan_equipment
  [anyone|plyr, "member_castellan_talk", [
  ], "Let me see your equipment.", "member_review_castellan_equipment", [
  ]],

  # dlga_member_review_castellan_equipment:close_window
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc28),
  ], "...", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.1
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc29),
  ], "DO NOT TOUCH ME!!!", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.2
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc27),
  ], "NEVERMORE!!!", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.3
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc24),
  ], "I am what you see. Keep your distance, necromancer...", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.4
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_kingdom_6_pretender),
  ], "I think not...", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.5
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc33),
  ], "You will touch me only when I tell you to... are we clear?", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:close_window.6
  [anyone, "member_review_castellan_equipment", [
    (eq, "$g_talk_troop", trp_npc34),
  ], "Do not dishonor me...", "close_window", [
  ]],

  # dlga_member_review_castellan_equipment:member_castellan_pretalk
  [anyone, "member_review_castellan_equipment", [
    (neg|eq, "$g_talk_troop", trp_npc28),
    (neg|eq, "$g_talk_troop", trp_npc29),
    (neg|eq, "$g_talk_troop", trp_npc27),
    (neg|eq, "$g_talk_troop", trp_npc24),
    (neg|eq, "$g_talk_troop", trp_kingdom_6_pretender),
    (neg|eq, "$g_talk_troop", trp_npc33),
    (neg|eq, "$g_talk_troop", trp_npc34),
  ], "Very well, it's all here...", "member_castellan_pretalk", [
    (change_screen_equip_other),
  ]],

  # dlga_member_castellan_talk:member_castellan_join
  [anyone|plyr, "member_castellan_talk", [
  ], "I want you to abandon the castle and join my party.", "member_castellan_join", [
  ]],

  # dlga_member_castellan_join:close_window
  [anyone, "member_castellan_join", [
    (party_can_join_party, "$g_encountered_party", 0),
  ], "I've grown quite fond of the place... But if it is your wish, {playername}, I'll come with you.", "close_window", [
    (assign, "$g_move_heroes", 1),
    (call_script, "script_party_add_party", 0, "$g_encountered_party"),
    (party_clear, "$g_encountered_party"),
  ]],

  # dlga_member_castellan_join:member_castellan_pretalk
  [anyone, "member_castellan_join", [
  ], "And where would we sleep? You're dragging a whole army with you, {playername}, there's no more room for all of us.", "member_castellan_pretalk", [
  ]],

  # dlga_member_castellan_talk:close_window
  [anyone|plyr, "member_castellan_talk", [
  ], "[Leave]", "close_window", [
  ]],

  # dlga_start:companion_rehire.wilderness
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_player_companion),
    (neg|main_party_has_troop, "$g_talk_troop"),
    (eq, "$talk_context", tc_party_encounter),
  ], "Do you want me to rejoin you?", "companion_rehire", [
  ]],

  # dlga_start:companion_rehire.inn
  [anyone, "start", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_player_companion),
    (neg|main_party_has_troop, "$g_talk_troop"),
    (eq, "$g_encountered_party", p_four_ways_inn),
  ], "Do you want me to rejoin you?", "companion_rehire", [
  ]],

  # dlga_member_chat:kidnapped_girl_chat_1
  [trp_kidnapped_girl, "member_chat", [
  ], "Are we home yet?", "kidnapped_girl_chat_1", [
  ]],

  # dlga_kidnapped_girl_chat_1:kidnapped_girl_chat_2
  [trp_kidnapped_girl|plyr, "kidnapped_girl_chat_1", [
  ], "Not yet.", "kidnapped_girl_chat_2", [
  ]],

  # dlga_kidnapped_girl_chat_2:close_window
  [trp_kidnapped_girl, "kidnapped_girl_chat_2", [
  ], "I can't wait to get back. I've missed my family so much, I'd give anything to see them again.", "close_window", [
  ]],

  # dlga_member_chat:member_lady_1
  [anyone, "member_chat", [
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_lady),
  ], "{playername}, when do you think we can reach our destination?", "member_lady_1", [
  ]],

  # dlga_member_lady_1:member_lady_2a
  [anyone|plyr, "member_lady_1", [
  ], "We still have a long way ahead of us.", "member_lady_2a", [
  ]],

  # dlga_member_lady_1:member_lady_2b
  [anyone|plyr, "member_lady_1", [
  ], "Very soon. We're almost there.", "member_lady_2b", [
  ]],

  # dlga_member_lady_2a:close_window
  [anyone, "member_lady_2a", [
  ], "Ah, I am going to enjoy the road for a while longer then. I won't complain. I find riding out in the open so much more pleasant than sitting in the castle all day. You know, I envy you. You can live like this all the time.", "close_window", [
  ]],

  # dlga_member_lady_2b:close_window
  [anyone, "member_lady_2b", [
  ], "That's good news. Not that I don't like your company, but I did miss my little luxuries. Still I am sorry that I'll leave you soon. You must promise me, you'll come visit me when you can.", "close_window", [
  ]],

  # dlga_member_chat:supported_pretender_talk
  [anyone, "member_chat", [
    (is_between, "$g_talk_troop", trp_kingdom_1_pretender, trp_knight_1_1_wife),
  ], "Greetings, {playername}, my first and foremost vassal. I await your counsel.", "supported_pretender_talk", [
  ]],

  # dlga_supported_pretender_pretalk:supported_pretender_talk
  [anyone, "supported_pretender_pretalk", [
  ], "Anything else?", "supported_pretender_talk", [
  ]],

  # dlga_supported_pretender_talk:pretender_progress
  [anyone|plyr, "supported_pretender_talk", [
  ], "What do you think about our progress so far?", "pretender_progress", [
  ]],

  # dlga_pretender_progress:pretender_progress_2
  [anyone, "pretender_progress", [
    (assign, reg11, 0),
    (assign, reg13, 0),
    (assign, reg14, 0),
    (assign, reg15, 0),
    (assign, reg21, 0),
    (assign, reg23, 0),
    (assign, reg24, 0),
    (assign, reg25, 0),
    (try_for_range, ":troop_no", trp_kingdom_1_lord, trp_knight_1_1_wife),
      (store_troop_faction, ":troop_faction", ":troop_no"),
      (try_begin),
        (eq, ":troop_faction", fac_player_supporters_faction),
        (neg|eq, ":troop_no", 0),
        (neg|eq, ":troop_no", "$supported_pretender"),
        (val_add, reg11, 1),
      (else_try),
        (eq, ":troop_faction", "$supported_pretender_old_faction"),
        (neg|faction_slot_eq, "$supported_pretender_old_faction", slot_faction_leader, ":troop_no"),
        (val_add, reg21, 1),
      (try_end),
    (try_end),
    (try_for_range, ":center_no", p_town_1, p_salt_mine),
      (store_faction_of_party, ":center_faction", ":center_no"),
      (try_begin),
        (eq, ":center_faction", fac_player_supporters_faction),
        (try_begin),
          (party_slot_eq, ":center_no", slot_party_type, spt_town),
          (val_add, reg13, 1),
        (else_try),
          (party_slot_eq, ":center_no", slot_party_type, spt_castle),
          (val_add, reg14, 1),
        (else_try),
          (party_slot_eq, ":center_no", slot_party_type, spt_village),
          (val_add, reg15, 1),
        (try_end),
      (else_try),
        (eq, ":center_faction", "$supported_pretender_old_faction"),
        (try_begin),
          (party_slot_eq, ":center_no", slot_party_type, spt_town),
          (val_add, reg23, 1),
        (else_try),
          (party_slot_eq, ":center_no", slot_party_type, spt_castle),
          (val_add, reg24, 1),
        (else_try),
          (party_slot_eq, ":center_no", slot_party_type, spt_village),
          (val_add, reg25, 1),
        (try_end),
      (try_end),
    (try_end),
    (store_add, reg19, reg13, reg14),
    (val_add, reg19, reg15),
    (store_add, reg29, reg23, reg24),
    (val_add, reg29, reg25),
    (store_add, ":our_score", reg13, reg14),
    (val_add, ":our_score", reg11),
    (store_add, ":their_score", reg23, reg24),
    (val_add, ":their_score", reg21),
    (store_add, ":total_score", ":our_score", ":their_score"),
    (val_mul, ":our_score", 100),
    (store_div, ":our_ratio", ":our_score", ":total_score"),
    (try_begin),
      (neg|ge, ":our_ratio", 10),
      (str_store_string, s30, "@we have made very little progress so far"),
    (else_try),
      (neg|ge, ":our_ratio", 30),
      (str_store_string, s30, "@we have suceeded in gaining some ground, but we still have a long way to go"),
    (else_try),
      (neg|ge, ":our_ratio", 50),
      (str_store_string, s30, "@we have become a significant force, and we have an even chance of victory"),
    (else_try),
      (neg|ge, ":our_ratio", 75),
      (str_store_string, s30, "@we are winning the war, but our enemies are still holding on."),
    (else_try),
      (str_store_string, s30, "@we are on the verge of victory. The remaining enemies pose no threat, but we still need to hunt them down."),
    (try_end),
    (faction_get_slot, ":enemy_king", "$supported_pretender_old_faction", slot_faction_leader),
    (str_store_troop_name, s9, ":enemy_king"),
  ], "{reg11?We have {reg11} lords on our side:We have no lord with us yet}, whereas {reg21?{s9} still has {reg21} lords supporting him:{s9} has no loyal lords left}. {reg19?We control {reg13?{reg13} towns:} {reg14?{reg14} castles:} {reg15?and {reg15} villages:}:We don't control any settlements}, while {reg29?they have {reg23?{reg23} towns:} {reg24?{reg24} castles:} {reg25?and {reg25} villages:}:they have no remaining settlements}. Overall, {s30}.", "pretender_progress_2", [
  ]],

  # dlga_pretender_progress_2:member_bb2
  [anyone|plyr, "pretender_progress_2", [
    (eq, "$g_talk_troop", trp_kingdom_6_pretender),
    (eq, "$gotshovel", 3),
    (player_has_item, "itm_boneshovel"),
  ], "He traded for an Artificer's Mancatcher...", "member_bb2", [
  ]],

  # dlga_member_bb2:close_window
  [anyone, "member_bb2", [
  ], "A Mancatcher? That is all he wanted? Haha! Well they do say that genius breeds fools... you will be rewarded well - take this: the Ghost Machine! With it, you may turn your prisoners into hideous ghostly Slimes to do your bidding... may they serve you well in our conquest! Now, onward! To the death of Typhon, Father of all Monsters!", "close_window", [
    (troop_remove_item, "trp_player", "itm_boneshovel"),
    (troop_add_item, "trp_kingdom_6_pretender", "itm_boneshovel"),
    (troop_add_item, "trp_player", "itm_book_ghostmachine"),
    (assign, "$gotshovel", 4),
    (finish_mission),
  ]],

  # dlga_pretender_progress_2:member_bb
  [anyone|plyr, "pretender_progress_2", [
    (eq, "$g_talk_troop", trp_kingdom_6_pretender),
    (eq, "$gotshovel", 0),
    (neg|eq, "$background_answer_4", cb4_futurist),
  ], "You need a better weapon, oh Baron...", "member_bb", [
  ]],

  # dlga_member_bb:close_window
  [anyone, "member_bb", [
  ], "I know of only one weapon I would choose over my trusty morningstar... the Gravemaster at Kulum holds a powerful shovel, made from human bones. It would be a fitting symbol of my rebellion... the bones that would bury Typhon! Haha! No doubt the Gravemaster will be loathe to part with it...", "close_window", [
    (assign, "$gotshovel", 1),
    (finish_mission),
  ]],

  # dlga_pretender_progress_2:supported_pretender_pretalk
  [anyone|plyr, "pretender_progress_2", [
  ], "Then, we must keep fighting and rally our supporters!", "supported_pretender_pretalk", [
  ]],

  # dlga_pretender_progress_2:pretender_quit_rebel_confirm
  [anyone|plyr, "pretender_progress_2", [
  ], "It seems this rebellion is not going anywhere. We must give up.", "pretender_quit_rebel_confirm", [
  ]],

  # dlga_pretender_quit_rebel_confirm:pretender_quit_rebel_confirm_2
  [anyone, "pretender_quit_rebel_confirm", [
  ], "{playername}, you can't abandon me now. Are you serious?", "pretender_quit_rebel_confirm_2", [
  ]],

  # dlga_pretender_quit_rebel_confirm_2:pretender_quit_rebel_confirm_3
  [anyone|plyr, "pretender_quit_rebel_confirm_2", [
  ], "Indeed, I am. I can't support you any longer.", "pretender_quit_rebel_confirm_3", [
  ]],

  # dlga_pretender_quit_rebel_confirm_2:supported_pretender_pretalk
  [anyone|plyr, "pretender_quit_rebel_confirm_2", [
  ], "I was jesting. I will fight for you until we succeed.", "supported_pretender_pretalk", [
  ]],

  # dlga_pretender_quit_rebel_confirm_3:pretender_quit_rebel_confirm_4
  [anyone, "pretender_quit_rebel_confirm_3", [
  ], "Are you absolutely sure? I will never forgive you if you abandon my cause.", "pretender_quit_rebel_confirm_4", [
  ]],

  # dlga_pretender_quit_rebel_confirm_4:pretender_quit_rebel
  [anyone|plyr, "pretender_quit_rebel_confirm_4", [
  ], "I am sure.", "pretender_quit_rebel", [
  ]],

  # dlga_pretender_quit_rebel_confirm_4:supported_pretender_pretalk
  [anyone|plyr, "pretender_quit_rebel_confirm_4", [
  ], "Let me think about this some more.", "supported_pretender_pretalk", [
  ]],

  # dlga_pretender_quit_rebel:close_window
  [anyone, "pretender_quit_rebel", [
  ], "So be it. Then my cause is lost. There is only one thing to do for me now. I will go from Calradia and never come back.", "close_window", [
    (troop_get_slot, ":original_faction", "$g_talk_troop", slot_troop_original_faction),
    (try_for_range, ":cur_troop", trp_npc1, trp_knight_1_1_wife),
      (neg|eq, "$supported_pretender", ":cur_troop"),
      (store_troop_faction, ":cur_faction", ":cur_troop"),
      (eq, ":cur_faction", fac_player_supporters_faction),
      (call_script, "script_change_troop_faction", ":cur_troop", ":original_faction"),
    (try_end),
    (troop_set_faction, "$g_talk_troop", "fac_neutral"),
    (faction_set_slot, "fac_player_supporters_faction", slot_faction_leader, 0),
    (assign, ":has_center", 0),
    (try_for_range, ":cur_center", p_town_1, p_salt_mine),
      (store_faction_of_party, ":cur_faction", ":cur_center"),
      (eq, ":cur_faction", fac_player_supporters_faction),
      (assign, ":has_center", 1),
      (neg|party_slot_eq, ":cur_center", slot_town_lord, 0),
      (call_script, "script_give_center_to_lord", ":cur_center", "trp_player", 0),
    (try_end),
    (party_remove_members, 0, "$supported_pretender", 1),
    (faction_set_slot, ":original_faction", slot_faction_has_rebellion_chance, 0),
    (assign, "$supported_pretender", 0),
    (try_begin),
      (eq, ":has_center", 1),
      (faction_set_color, "fac_player_supporters_faction", 0xAAAAAA),
    (else_try),
      (call_script, "script_activate_deactivate_player_faction", -1),
    (try_end),
    (call_script, "script_change_player_honor", -20),
    (call_script, "script_fail_quest", qst_rebel_against_kingdom),
    (call_script, "script_end_quest", qst_rebel_against_kingdom),
  ]],

  # dlga_supported_pretender_talk:supported_pretender_equip
  [anyone|plyr, "supported_pretender_talk", [
  ], "{reg65?My lady:My lord}, would you allow me to check out your equipment?", "supported_pretender_equip", [
  ]],

  # dlga_supported_pretender_equip:close_window
  [anyone, "supported_pretender_equip", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_baron_helmet"),
  ], "I think not...", "close_window", [
  ]],

  # dlga_supported_pretender_equip:supported_pretender_pretalk
  [anyone, "supported_pretender_equip", [
  ], "Very well, it's all here...", "supported_pretender_pretalk", [
    (change_screen_equip_other),
  ]],

  # dlga_supported_pretender_talk:pretneder_view_char_requested
  [anyone|plyr, "supported_pretender_talk", [
  ], "If it would please you, can you tell me about your skills?", "pretneder_view_char_requested", [
  ]],

  # dlga_pretneder_view_char_requested:supported_pretender_pretalk
  [anyone, "pretneder_view_char_requested", [
  ], "Well, all right.", "supported_pretender_pretalk", [
    (change_screen_view_character),
  ]],

  # dlga_supported_pretender_talk:close_window
  [anyone|plyr, "supported_pretender_talk", [
  ], "Let us keep going, {reg65?my lady:sir}.", "close_window", [
  ]],

  # dlga_do_member_trade:member_talk
  [anyone, "do_member_trade", [
  ], "Anything else?", "member_talk", [
  ]],

  # dlga_member_chat:member_talk
  [anyone, "member_chat", [
    (store_conversation_troop, "$g_talk_troop"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (troop_is_hero, "$g_talk_troop"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "{s5}", "member_talk", [
  ]],

  # dlga_member_chat:member_talk.1
  [anyone, "member_chat", [
    (store_conversation_troop, "$g_talk_troop"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (troop_is_hero, "$g_talk_troop"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "{s5}?", "member_talk", [
  ]],

  # dlga_member_chat:member_talk.2
  [anyone, "member_chat", [
    (store_conversation_troop, "$g_talk_troop"),
    (troop_is_hero, "$g_talk_troop"),
    (troop_get_slot, ":honorific", "$g_talk_troop", slot_troop_honorific),
    (str_store_string, s5, ":honorific"),
  ], "Yes, {s5}?", "member_talk", [
  ]],

  # dlga_member_talk:member_trade
  [anyone|plyr, "member_talk", [
  ], "Let me see your equipment.", "member_trade", [
  ]],

  # dlga_member_trade:close_window
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc29),
  ], "DO NOT TOUCH ME!!!", "close_window", [
  ]],

  # dlga_member_trade:close_window.1
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_kingdom_6_pretender),
  ], "I do not think so.", "close_window", [
  ]],

  # dlga_member_trade:close_window.2
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc28),
  ], "...", "close_window", [
  ]],

  # dlga_member_trade:close_window.3
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc27),
  ], "NEVERMORE!!!", "close_window", [
  ]],

  # dlga_member_trade:close_window.4
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc24),
  ], "I am what you see. Keep your distance, necromancer...", "close_window", [
  ]],

  # dlga_member_trade:close_window.5
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc33),
  ], "You will touch me only when I tell you to... are we clear?", "close_window", [
  ]],

  # dlga_member_trade:close_window.6
  [anyone, "member_trade", [
    (eq, "$g_talk_troop", trp_npc34),
  ], "Do not dishonor me...", "close_window", [
  ]],

  # dlga_member_trade:do_member_trade
  [anyone, "member_trade", [
    (neg|eq, "$g_talk_troop", trp_npc28),
    (neg|eq, "$g_talk_troop", trp_npc29),
    (neg|eq, "$g_talk_troop", trp_npc27),
    (neg|eq, "$g_talk_troop", trp_npc24),
    (neg|eq, "$g_talk_troop", trp_kingdom_6_pretender),
    (neg|eq, "$g_talk_troop", trp_npc33),
    (neg|eq, "$g_talk_troop", trp_npc34),
  ], "Very well, it's all here...", "do_member_trade", [
    (change_screen_equip_other),
  ]],

  # dlga_do_member_trade:member_talk
  [anyone, "do_member_trade", [
  ], "Anything else?", "member_talk", [
  ]],

  # dlga_member_talk:view_member_char_requested
  [anyone|plyr, "member_talk", [
  ], "What can you tell me about your skills?", "view_member_char_requested", [
  ]],

  # dlga_view_member_char_requested:do_member_view_char
  [anyone, "view_member_char_requested", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "do_member_view_char", [
    (change_screen_view_character),
  ]],

  # dlga_view_member_char_requested:do_member_view_char.1
  [anyone, "view_member_char_requested", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Nevermore...", "do_member_view_char", [
    (change_screen_view_character),
  ]],

  # dlga_view_member_char_requested:do_member_view_char.2
  [anyone, "view_member_char_requested", [
  ], "All right, let me tell you...", "do_member_view_char", [
    (change_screen_view_character),
  ]],

  # dlga_member_talk:member_separate
  [anyone|plyr, "member_talk", [
  ], "We need to separate for a while.", "member_separate", [
    (call_script, "script_npc_morale", "$g_talk_troop"),
    (assign, "$npc_quit_morale", reg0),
  ]],

  # dlga_member_separate:member_separate_confirm
  [anyone, "member_separate", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (gt, "$npc_quit_morale", 30),
  ], "...", "member_separate_confirm", [
  ]],

  # dlga_member_separate:member_separate_confirm.1
  [anyone, "member_separate", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (gt, "$npc_quit_morale", 30),
  ], "Nevermore?", "member_separate_confirm", [
  ]],

  # dlga_member_separate:companion_quitting
  [anyone, "member_separate", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "companion_quitting", [
    (assign, "$player_can_refuse_npc_quitting", 0),
    (assign, "$player_can_persuade_npc", 0),
  ]],

  # dlga_member_separate:companion_quitting.1
  [anyone, "member_separate", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Nevermore.", "companion_quitting", [
    (assign, "$player_can_refuse_npc_quitting", 0),
    (assign, "$player_can_persuade_npc", 0),
  ]],

  # dlga_member_separate:member_separate_confirm.2
  [anyone, "member_separate", [
    (gt, "$npc_quit_morale", 30),
  ], "Oh really? Well, I'm not just going to wait around here. I'm going to go to the towns to look for other work. Is that what you want?", "member_separate_confirm", [
  ]],

  # dlga_member_separate:companion_quitting.2
  [anyone, "member_separate", [
  ], "Well, actually, there was something I needed to tell you.", "companion_quitting", [
    (assign, "$player_can_refuse_npc_quitting", 0),
    (assign, "$player_can_persuade_npc", 0),
  ]],

  # dlga_member_separate_confirm:member_separate_yes
  [anyone|plyr, "member_separate_confirm", [
  ], "That's right. We need to part ways.", "member_separate_yes", [
  ]],

  # dlga_member_separate_confirm:do_member_trade
  [anyone|plyr, "member_separate_confirm", [
  ], "No, I'd rather have you at my side.", "do_member_trade", [
  ]],

  # dlga_member_separate_yes:close_window
  [anyone, "member_separate_yes", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Death...", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 2),
    (remove_member_from_party, "$g_talk_troop"),
  ]],

  # dlga_member_separate_yes:close_window.1
  [anyone, "member_separate_yes", [
  ], "Well. I'll be off, then. Look me up if you need me.", "close_window", [
    (troop_set_slot, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 2),
    (remove_member_from_party, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_question
  [anyone|plyr, "member_talk", [
  ], "I'd like to ask you something.", "member_question", [
  ]],

  # dlga_member_talk:member_gift_horses
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc33),
    (is_between, "$ishtarproof", 1, 11),
  ], "What can I offer, Goddess Ishtar?", "member_gift_horses", [
  ]],

  # dlga_member_talk:member_gift_corpses
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc33),
    (is_between, "$ishtarproof", 11, 36),
  ], "What can I offer, Goddess Ishtar?", "member_gift_corpses", [
  ]],

  # dlga_member_talk:member_gift_corpsehusbandry
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc33),
    (ge, "$ishtarproof", 36),
    (neg|eq, "$Corpseprogress", 13),
  ], "What can I offer, Goddess Ishtar?", "member_gift_corpsehusbandry", [
  ]],

  # dlga_member_talk:member_gift_ishtarchoice
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc33),
    (eq, "$Corpseprogress", 13),
  ], "What can I offer, Goddess Ishtar?", "member_gift_ishtarchoice", [
  ]],

  # dlga_member_gift_horses:member_gift_horses2
  [anyone, "member_gift_horses", [
  ], "To demonstrate your loyalty to me, above all others, you will offer me sacrifices in the form of the lives of many horses. In return, I will teach you the secrets of absolute feminine attraction, via a combination of herbs I will teach you how to gather as we travel, and specific words and phrases you will use for seduction. Women will seek out your banner forevermore, and surrender to you utterly.", "member_gift_horses2", [
    (assign, "$ancientsecrets", 1),
  ]],

  # dlga_member_gift_horses2:close_window
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_sumpter_horse, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Sumpter Horse as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_sumpter_horse"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.1
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_saddle_horse, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Saddle Horse as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_saddle_horse"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.2
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_steppe_horse, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Steppe Horse as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_steppe_horse"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.3
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_courser, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Courser as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_courser"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.4
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_hunter, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Hunter as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_hunter"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.5
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_warhorse, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Warhorse as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_warhorse"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.6
  [anyone|plyr, "member_gift_horses2", [
    (store_item_kind_count, ":item_count", itm_charger, trp_player),
    (ge, ":item_count", 1),
  ], "Take this Charger as a sacrifice.", "close_window", [
    (troop_remove_item, "trp_player", "itm_charger"),
    (troop_add_item, "trp_player", "itm_horsecorpse"),
    (play_sound, "snd_neigh"),
    (val_add, "$psacrifice", -4),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_horses2:close_window.7
  [anyone|plyr, "member_gift_horses2", [
  ], "I will bring horses for sacrifice...", "close_window", [
  ]],

  # dlga_member_gift_corpses:member_gift_corpses2
  [anyone, "member_gift_corpses", [
  ], "Excellent... you may be worthy after all. I will now require many human sacrifices - and don't you dare object. This is the more traditional form of paying obeisance to me, as all my cultists have done throughout time. But all of this bloodshed will make me hungry... for men. I will make my courtesan skills available to you now, and you will be my chaperone. I will also demand three times as much denars in payment, and these men will gladly pay... once they've had a taste...", "member_gift_corpses2", [
    (assign, "$ancientsecrets", 2),
  ]],

  # dlga_member_gift_corpses2:close_window
  [anyone|plyr, "member_gift_corpses2", [
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 1),
  ], "Take this Prisoner as a sacrifice.", "close_window", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (val_add, "$psacrifice", -2),
    (val_add, "$ishtarproof", 1),
  ]],

  # dlga_member_gift_corpses2:close_window.1
  [anyone|plyr, "member_gift_corpses2", [
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 5),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 5),
  ], "Take these five Prisoners as a sacrifice.", "close_window", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (val_add, "$psacrifice", -10),
    (val_add, "$ishtarproof", 5),
  ]],

  # dlga_member_gift_corpses2:close_window.2
  [anyone|plyr, "member_gift_corpses2", [
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 10),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 10),
  ], "Take these ten Prisoners as a sacrifice.", "close_window", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (val_add, "$psacrifice", -20),
    (val_add, "$ishtarproof", 10),
  ]],

  # dlga_member_gift_corpses2:close_window.3
  [anyone|plyr, "member_gift_corpses2", [
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 20),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 20),
  ], "Take these twenty Prisoners as a sacrifice.", "close_window", [
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_add_item, "trp_player", "itm_corpse"),
    (play_sound, "snd_man_die"),
    (val_add, "$psacrifice", -40),
    (val_add, "$ishtarproof", 20),
  ]],

  # dlga_member_gift_corpses2:close_window.4
  [anyone|plyr, "member_gift_corpses2", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 1),
  ], "I must make inventory space...", "close_window", [
  ]],

  # dlga_member_gift_corpses2:close_window.5
  [anyone|plyr, "member_gift_corpses2", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 1),
  ], "I will bring prisoners for sacrifice...", "close_window", [
  ]],

  # dlga_member_gift_corpsehusbandry:close_window
  [anyone, "member_gift_corpsehusbandry", [
  ], "Such grand works, lover. No doubt Poseidon rages at your blasphemy. Forget him. Deeper works I will teach to you now. Corpsehusbandry. The true Necromancy. Even the Bloodfountain does not know these dire rituals, for they are of a personal nature. You will seduce a Slave Girl to be a willing Corpsewife, to begin, using the skills I have taught you. And I will now teach you the ritual to kill her properly, without marring her lovely skin...", "close_window", [
    (try_begin),
      (eq, "$ancientsecrets", 2),
      (assign, "$ancientsecrets", 3),
      (assign, "$Corpseprogress", 0),
    (try_end),
  ]],

  # dlga_member_gift_ishtarchoice:member_gift_ishtarchoice2
  [anyone, "member_gift_ishtarchoice", [
  ], "Amazing. Are you certain you are not among the gods? Oh, but I want you now... you love me, don't you? Prove it. Become my Corpsewife! We will be together for eternity...", "member_gift_ishtarchoice2", [
  ]],

  # dlga_member_gift_ishtarchoice2:close_window
  [anyone|plyr, "member_gift_ishtarchoice2", [
  ], "Accept her offer.", "close_window", [
    (play_sound, "snd_man_die"),
    (jump_to_menu, "mnu_action_corpsewifeishtar_view"),
  ]],

  # dlga_member_gift_ishtarchoice2:member_gift_ishtarchoice3
  [anyone|plyr, "member_gift_ishtarchoice2", [
  ], "Reject her offer.", "member_gift_ishtarchoice3", [
  ]],

  # dlga_member_gift_ishtarchoice3:close_window
  [anyone, "member_gift_ishtarchoice3", [
  ], "Fool! And that makes two of us - how DARE you spurn me!? You will never see me again!! And you can have this piece of cheap glass back!! I forsake you, and this land that has brought me nothing but grief!! A pox on you!! Goodbye FOREVER!!", "close_window", [
    (assign, "$ancientsecrets", 4),
    (remove_member_from_party, trp_npc33, p_main_party),
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (try_begin),
      (ge, ":free_cap", 1),
      (troop_add_item, "trp_player", "itm_book_infinitystone", 0),
    (else_try),
      (neg|ge, ":free_cap", 1),
      (assign, "$isoverflow", 1),
      (display_message, "@Overflow! See Camp Menu!"),
    (try_end),
    (try_begin),
      (neg|eq, "$headlesscurse", 1),
      (neg|eq, "$infected", 1),
      (neg|eq, "$infected", 2),
      (neg|eq, "$infected", 3),
      (neg|eq, "$infected", 4),
      (neg|eq, "$infected", 5),
      (neg|eq, "$lichdom", 1),
      (neg|eq, "$deathitself", 1),
      (neg|eq, "$background_answer_4", cb4_undeath),
      (neg|ge, "$plagueprogress", 1),
      (jump_to_menu, "mnu_player_is_plagued"),
    (try_end),
  ]],

  # dlga_member_talk:member_gift_pottery
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc34),
    (is_between, "$interlude", 1, 11),
  ], "What can I offer, Izanagi?", "member_gift_pottery", [
  ]],

  # dlga_member_talk:member_gift_wood
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc34),
    (is_between, "$interlude", 11, 36),
  ], "What can I offer, Izanagi?", "member_gift_wood", [
  ]],

  # dlga_member_talk:member_gift_tea
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc34),
    (is_between, "$interlude", 36, 81),
  ], "What can I offer, Izanagi?", "member_gift_tea", [
  ]],

  # dlga_member_talk:member_gift_eyeofizanagi
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc34),
    (ge, "$interlude", 81),
  ], "What can I offer, Izanagi?", "member_gift_eyeofizanagi", [
  ]],

  # dlga_member_gift_pottery:member_gift_pottery2
  [anyone, "member_gift_pottery", [
  ], "To practice my swordsmanship, I will need pottery. In return, I will collect the broken pieces, and create Terracotta Warriors for your army, as we travel.", "member_gift_pottery2", [
  ]],

  # dlga_member_gift_pottery2:close_window
  [anyone|plyr, "member_gift_pottery2", [
    (store_item_kind_count, ":item_count", itm_pottery, trp_player),
    (ge, ":item_count", 1),
  ], "Take this pottery as a gift.", "close_window", [
    (troop_remove_item, "trp_player", "itm_pottery"),
    (val_add, "$interlude", 1),
  ]],

  # dlga_member_gift_pottery2:close_window.1
  [anyone|plyr, "member_gift_pottery2", [
    (store_item_kind_count, ":item_count", itm_pottery, trp_player),
    (ge, ":item_count", 5),
  ], "Take this pottery as a gift. (x5)", "close_window", [
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (val_add, "$interlude", 5),
  ]],

  # dlga_member_gift_pottery2:close_window.2
  [anyone|plyr, "member_gift_pottery2", [
    (store_item_kind_count, ":item_count", itm_pottery, trp_player),
    (ge, ":item_count", 10),
  ], "Take this pottery as a gift. (x10)", "close_window", [
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (val_add, "$interlude", 10),
  ]],

  # dlga_member_gift_pottery2:close_window.3
  [anyone|plyr, "member_gift_pottery2", [
    (store_item_kind_count, ":item_count", itm_pottery, trp_player),
    (ge, ":item_count", 20),
  ], "Take this pottery as a gift. (x20)", "close_window", [
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (troop_remove_item, "trp_player", "itm_pottery"),
    (val_add, "$interlude", 20),
  ]],

  # dlga_member_gift_pottery2:close_window.4
  [anyone|plyr, "member_gift_pottery2", [
  ], "I will bring pottery...", "close_window", [
  ]],

  # dlga_member_gift_wood:member_gift_wood2
  [anyone, "member_gift_wood", [
  ], "Ahhh... fishing. I am very fond of fishing, and quite swift and skilled at it. I carry my own old creel, and if we stop at villages, I will fish for you, and even smoke the fish on a fire if you choose. But I will also need wood.", "member_gift_wood2", [
  ]],

  # dlga_member_gift_wood2:close_window
  [anyone|plyr, "member_gift_wood2", [
    (store_item_kind_count, ":item_count", itm_wood, trp_player),
    (ge, ":item_count", 1),
  ], "Take this wood as a gift.", "close_window", [
    (troop_remove_item, "trp_player", "itm_wood"),
    (val_add, "$interlude", 1),
  ]],

  # dlga_member_gift_wood2:close_window.1
  [anyone|plyr, "member_gift_wood2", [
    (store_item_kind_count, ":item_count", itm_wood, trp_player),
    (ge, ":item_count", 5),
  ], "Take this wood as a gift. (x5)", "close_window", [
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (val_add, "$interlude", 5),
  ]],

  # dlga_member_gift_wood2:close_window.2
  [anyone|plyr, "member_gift_wood2", [
    (store_item_kind_count, ":item_count", itm_wood, trp_player),
    (ge, ":item_count", 10),
  ], "Take this wood as a gift. (x10)", "close_window", [
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (val_add, "$interlude", 10),
  ]],

  # dlga_member_gift_wood2:close_window.3
  [anyone|plyr, "member_gift_wood2", [
    (store_item_kind_count, ":item_count", itm_wood, trp_player),
    (ge, ":item_count", 20),
  ], "Take this wood as a gift. (x20)", "close_window", [
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (troop_remove_item, "trp_player", "itm_wood"),
    (val_add, "$interlude", 20),
  ]],

  # dlga_member_gift_wood2:close_window.4
  [anyone|plyr, "member_gift_wood2", [
  ], "I will bring wood...", "close_window", [
  ]],

  # dlga_member_gift_tea:member_gift_tea2
  [anyone, "member_gift_tea", [
  ], "Tea. In ceremony, I drink tea. It clears my mind before battle, and calms me afterward... and sometimes I see visions in the dregs of my cup. They call this 'kafemanteia'. Bring to me tea, and you may ask of my visions whenever you wish.", "member_gift_tea2", [
  ]],

  # dlga_member_gift_tea2:close_window
  [anyone|plyr, "member_gift_tea2", [
    (store_item_kind_count, ":item_count", itm_tea, trp_player),
    (ge, ":item_count", 1),
  ], "Take this tea as a gift.", "close_window", [
    (troop_remove_item, "trp_player", "itm_tea"),
    (val_add, "$interlude", 1),
  ]],

  # dlga_member_gift_tea2:close_window.1
  [anyone|plyr, "member_gift_tea2", [
    (store_item_kind_count, ":item_count", itm_tea, trp_player),
    (ge, ":item_count", 5),
  ], "Take this tea as a gift. (x5)", "close_window", [
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (val_add, "$interlude", 5),
  ]],

  # dlga_member_gift_tea2:close_window.2
  [anyone|plyr, "member_gift_tea2", [
    (store_item_kind_count, ":item_count", itm_tea, trp_player),
    (ge, ":item_count", 10),
  ], "Take this tea as a gift. (x10)", "close_window", [
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (val_add, "$interlude", 10),
  ]],

  # dlga_member_gift_tea2:close_window.3
  [anyone|plyr, "member_gift_tea2", [
    (store_item_kind_count, ":item_count", itm_tea, trp_player),
    (ge, ":item_count", 20),
  ], "Take this tea as a gift. (x20)", "close_window", [
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (troop_remove_item, "trp_player", "itm_tea"),
    (val_add, "$interlude", 20),
  ]],

  # dlga_member_gift_tea2:close_window.4
  [anyone|plyr, "member_gift_tea2", [
  ], "I will bring tea...", "close_window", [
  ]],

  # dlga_member_gift_eyeofizanagi:member_gift_eyeofizanagi2
  [anyone, "member_gift_eyeofizanagi", [
  ], "My eye. I lost it long ago, in a great battle. Sometimes, I can still see what it sees. It is mysterious to me, but for a very long time now, all it sees is grey...", "member_gift_eyeofizanagi2", [
  ]],

  # dlga_member_gift_eyeofizanagi2:member_gift_eyeofizanagi3
  [anyone|plyr, "member_gift_eyeofizanagi2", [
    (neg|player_has_item, "itm_book_izanagi"),
  ], "I do not have it.", "member_gift_eyeofizanagi3", [
  ]],

  # dlga_member_gift_eyeofizanagi3:close_window
  [anyone, "member_gift_eyeofizanagi3", [
  ], "I would know if you did. Nevertheless, I must be returning to The Underworld. This has been a grand adventure, and I consider you a friend, as well as a skilled general I have now served with. I have not made many friends over the years - not even history, it seems, has been kind to me. But you honor me, and in return I will fill your ranks with Terracotta Warriors, before I leave these lands forever... into the rising mist... farewell...", "close_window", [
    (party_get_free_companions_capacity, "$terraspace", p_main_party),
    (jump_to_menu, "mnu_izanagi_make_terracotta"),
  ]],

  # dlga_member_gift_eyeofizanagi2:member_gift_eyeofizanagi3b
  [anyone|plyr, "member_gift_eyeofizanagi2", [
    (player_has_item, "itm_book_izanagi"),
  ], "Take The Eye of Izanagi as a gift.", "member_gift_eyeofizanagi3b", [
  ]],

  # dlga_member_gift_eyeofizanagi3b:close_window
  [anyone, "member_gift_eyeofizanagi3b", [
  ], "Praise the gods! My eye has been missing for centuries! Nevertheless, I must be returning to The Underworld. This has been a grand adventure, and I consider you a friend, as well as a skilled general I have now served with. I have not made many friends over the years - not even history, it seems, has been kind to me. But you honor me, and in return I will fill your ranks with Terracotta Warriors, and bestow upon you the blue vision of the heavens, before I leave these lands forever... into the rising mist... farewell...", "close_window", [
    (party_get_free_companions_capacity, "$terraspace", p_main_party),
    (jump_to_menu, "mnu_izanagi_make_terracotta_eye"),
  ]],

  # dlga_member_gift_eyeofizanagi2:member_gift_eyeofizanagi3c
  [anyone|plyr, "member_gift_eyeofizanagi2", [
    (player_has_item, "itm_book_izanagi"),
  ], "I do not have it.", "member_gift_eyeofizanagi3c", [
  ]],

  # dlga_member_gift_eyeofizanagi3c:close_window
  [anyone, "member_gift_eyeofizanagi3c", [
  ], "Lies. Dishonor. I would know my own eye. After all of this you would betray me? I challenge you! We duel at one hundred paces... to the death!", "close_window", [
    (jump_to_menu, "mnu_izanagi_duel"),
  ]],

  # dlga_member_talk:member_city_crafting
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc31),
  ], "I need something made, Smitty...", "member_city_crafting", [
  ]],

  # dlga_member_city_crafting:npc31_talk
  [trp_npc31, "member_city_crafting", [
  ], "Yo, what you want?", "npc31_talk", [
  ]],

  # dlga_npc31_pre_talk:npc31_talk
  [trp_npc31, "npc31_pre_talk", [
  ], "Can you smell the Moly? I can.", "npc31_talk", [
  ]],

  # dlga_npc31_talk:bullet_making_1
  [trp_npc31|plyr, "npc31_talk", [
    (player_has_item, "itm_iron"),
    (player_has_item, "itm_sulphur"),
  ], "Make me some ammunition.", "bullet_making_1", [
  ]],

  # dlga_npc31_talk:npc31_ask_about_capturing_a
  [trp_npc31|plyr, "npc31_talk", [
  ], "What can you make?", "npc31_ask_about_capturing_a", [
  ]],

  # dlga_bullet_making_1:bullet_making_2
  [trp_npc31, "bullet_making_1", [
  ], "Coming right up.", "bullet_making_2", [
    (troop_remove_item, "trp_player", "itm_iron", 0),
    (troop_remove_item, "trp_player", "itm_sulphur", 0),
    (store_skill_level, ":skill_level", skl_engineer, trp_npc31),
    (try_begin),
      (ge, ":skill_level", 6),
      (store_random_in_range, ":rand_val", 1, 64),
      (store_random_in_range, ":rand_val_2", 1, 4),
    (else_try),
      (ge, ":skill_level", 3),
      (store_random_in_range, ":rand_val", 16, 64),
      (store_random_in_range, ":rand_val_2", 1, 3),
    (else_try),
      (neg|ge, ":skill_level", 3),
      (store_random_in_range, ":rand_val", 32, 64),
      (assign, ":rand_val_2", 1),
    (try_end),
    (try_begin),
      (eq, ":rand_val", 1),
      (display_message, "@Smitty also manages to craft some Artificer's Bearings! Those will do nicely!"),
      (troop_add_item, "trp_player", "itm_bearings", 0),
    (try_end),
    (try_begin),
      (is_between, ":rand_val", 1, 8),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_cartridges", imod_large_bag),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_bandolier", imod_large_bag),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_magnums", imod_large_bag),
      (try_end),
    (else_try),
      (is_between, ":rand_val", 8, 32),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_cartridges", 0),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_bandolier", 0),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_magnums", 0),
      (try_end),
    (else_try),
      (is_between, ":rand_val", 32, 64),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_cartridges", imod_bent),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_bandolier", imod_bent),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_magnums", imod_bent),
      (try_end),
    (try_end),
  ]],

  # dlga_bullet_making_2:close_window
  [trp_npc31|plyr, "bullet_making_2", [
  ], "Great.", "close_window", [
  ]],

  # dlga_npc31_ask_about_capturing_a:npc31_ask_about_capturing_b
  [trp_npc31, "npc31_ask_about_capturing_a", [
  ], "I'll get to the point: Bring me Iron and Sulfuric Acid, and I will make Cartridges, Bandolier, or Magnums - quality is bound to improve, and I might even be able to whip something else up, at some point. Something with an even bigger bang...", "npc31_ask_about_capturing_b", [
  ]],

  # dlga_npc31_ask_about_capturing_b:npc31_ask_about_capturing_2
  [trp_npc31, "npc31_ask_about_capturing_b", [
  ], "We straight?", "npc31_ask_about_capturing_2", [
  ]],

  # dlga_npc31_ask_about_capturing_2:npc31_ask_about_capturing_3
  [trp_npc31|plyr, "npc31_ask_about_capturing_2", [
  ], "Yes.", "npc31_ask_about_capturing_3", [
  ]],

  # dlga_npc31_ask_about_capturing_3:npc31_pre_talk
  [trp_npc31, "npc31_ask_about_capturing_3", [
  ], "What I like to hear...", "npc31_pre_talk", [
  ]],

  # dlga_npc31_talk:npc31_leave
  [trp_npc31|plyr, "npc31_talk", [
  ], "Thanks a load.", "npc31_leave", [
  ]],

  # dlga_npc31_leave:close_window
  [trp_npc31, "npc31_leave", [
  ], "Take care and take plenty of ammo! That's my motto!", "close_window", [
  ]],

  # dlga_member_talk:member_shiner_crafting
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc32),
  ], "I need something made, Shiner...", "member_shiner_crafting", [
  ]],

  # dlga_member_shiner_crafting:npc32_talk
  [trp_npc32, "member_shiner_crafting", [
  ], "At your service!", "npc32_talk", [
  ]],

  # dlga_npc32_pre_talk:npc32_talk
  [trp_npc32, "npc32_pre_talk", [
  ], "Anything else?", "npc32_talk", [
  ]],

  # dlga_npc32_talk:mead_making_1
  [trp_npc32|plyr, "npc32_talk", [
    (player_has_item, "itm_grain"),
    (player_has_item, "itm_honey"),
  ], "Make me something to drink.", "mead_making_1", [
  ]],

  # dlga_npc32_talk:npc32_ask_about_capturing_a
  [trp_npc32|plyr, "npc32_talk", [
  ], "What can you make?", "npc32_ask_about_capturing_a", [
  ]],

  # dlga_mead_making_1:mead_making_2
  [trp_npc32, "mead_making_1", [
  ], "Here goes nothing!", "mead_making_2", [
    (troop_remove_item, "trp_player", "itm_grain", 0),
    (troop_remove_item, "trp_player", "itm_honey", 0),
    (store_skill_level, ":skill_level", skl_engineer, trp_npc32),
    (try_begin),
      (ge, ":skill_level", 6),
      (store_random_in_range, ":rand_val", 1, 64),
      (store_random_in_range, ":rand_val_2", 1, 4),
    (else_try),
      (ge, ":skill_level", 3),
      (store_random_in_range, ":rand_val", 16, 64),
      (store_random_in_range, ":rand_val_2", 1, 3),
    (else_try),
      (neg|ge, ":skill_level", 3),
      (store_random_in_range, ":rand_val", 32, 64),
      (assign, ":rand_val_2", 1),
    (try_end),
    (try_begin),
      (eq, ":rand_val", 1),
      (display_message, "@Shiner also manages to craft some Oil! For all your burning desires!"),
      (troop_add_item, "trp_player", "itm_oil", 0),
    (try_end),
    (try_begin),
      (is_between, ":rand_val", 1, 8),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_ale", 0),
        (troop_add_item, "trp_player", "itm_nog", 0),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_wine", 0),
        (troop_add_item, "trp_player", "itm_nog", 0),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_nog", 0),
        (troop_add_item, "trp_player", "itm_nog", 0),
      (try_end),
    (else_try),
      (is_between, ":rand_val", 8, 32),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_ale", 0),
        (troop_add_item, "trp_player", "itm_wine", 0),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_wine", 0),
        (troop_add_item, "trp_player", "itm_wine", 0),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_nog", 0),
        (troop_add_item, "trp_player", "itm_wine", 0),
      (try_end),
    (else_try),
      (is_between, ":rand_val", 32, 64),
      (try_begin),
        (eq, ":rand_val_2", 1),
        (troop_add_item, "trp_player", "itm_ale", 0),
        (troop_add_item, "trp_player", "itm_ale", 0),
      (else_try),
        (eq, ":rand_val_2", 2),
        (troop_add_item, "trp_player", "itm_wine", 0),
        (troop_add_item, "trp_player", "itm_ale", 0),
      (else_try),
        (eq, ":rand_val_2", 3),
        (troop_add_item, "trp_player", "itm_nog", 0),
        (troop_add_item, "trp_player", "itm_ale", 0),
      (try_end),
    (try_end),
  ]],

  # dlga_mead_making_2:close_window
  [trp_npc32|plyr, "mead_making_2", [
  ], "Excellent.", "close_window", [
  ]],

  # dlga_npc32_ask_about_capturing_a:npc32_ask_about_capturing_b
  [trp_npc32, "npc32_ask_about_capturing_a", [
  ], "Wouldn't you like to know? Bring me Wheat and Honey and I will make Ale, Wine, or Nog - and I might even be able to make extra batches, or whip something else up, at some point. Something even stronger...", "npc32_ask_about_capturing_b", [
  ]],

  # dlga_npc32_ask_about_capturing_b:npc32_ask_about_capturing_2
  [trp_npc32, "npc32_ask_about_capturing_b", [
  ], "That good for a start?", "npc32_ask_about_capturing_2", [
  ]],

  # dlga_npc32_ask_about_capturing_2:npc32_ask_about_capturing_3
  [trp_npc32|plyr, "npc32_ask_about_capturing_2", [
  ], "Your knowledge is intoxicating.", "npc32_ask_about_capturing_3", [
  ]],

  # dlga_npc32_ask_about_capturing_3:npc32_pre_talk
  [trp_npc32, "npc32_ask_about_capturing_3", [
  ], "Beg pardon? Eh nevermind...", "npc32_pre_talk", [
  ]],

  # dlga_npc32_talk:npc32_leave
  [trp_npc32|plyr, "npc32_talk", [
  ], "Thanks a gallon.", "npc32_leave", [
  ]],

  # dlga_npc32_leave:close_window
  [trp_npc32, "npc32_leave", [
  ], "Seeya later, partner!", "close_window", [
  ]],

  # dlga_member_talk:member_stheno_head
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc17),
    (eq, "$medusahead", 0),
  ], "Where is Medusa's Head?", "member_stheno_head", [
  ]],

  # dlga_member_stheno_head:do_member_trade
  [trp_npc17, "member_stheno_head", [
  ], "Ah, I was wondering if you were going to ask. I hid it in a graveyard - and I will not tell even you where, mortal. One who is worthy may find it in time. I will speak of it no more...", "do_member_trade", [
    (assign, "$medusahead", 1),
  ]],

  # dlga_member_talk:member_mummerpaint
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$background_answer_2", cb2_mummer),
    (eq, "$facepaint", 0),
  ], "Do you have any Mummer's Paint?", "member_mummerpaint", [
  ]],

  # dlga_member_mummerpaint:member_mummerpaint2
  [trp_npc18, "member_mummerpaint", [
  ], "Oh my, yes... what would carnival be without a fool? He! he! he! -- I've not a lot. But enough, surely...", "member_mummerpaint2", [
  ]],

  # dlga_member_mummerpaint2:member_mummerpaintm
  [anyone|plyr, "member_mummerpaint2", [
  ], "Mummer's Paint (Male)", "member_mummerpaintm", [
  ]],

  # dlga_member_mummerpaint2:member_mummerpaintf
  [anyone|plyr, "member_mummerpaint2", [
  ], "Mummer's Paint (Female)", "member_mummerpaintf", [
  ]],

  # dlga_member_mummerpaintm:do_member_trade
  [trp_npc18, "member_mummerpaintm", [
  ], "Ooh, so scary! Knock 'em dead! He! he! he! -- he! he! he! Now that's a good one!", "do_member_trade", [
    (assign, "$facepaint", 1),
    (troop_add_item, "trp_player", "itm_mummerpaint"),
  ]],

  # dlga_member_mummerpaintf:do_member_trade
  [trp_npc18, "member_mummerpaintf", [
  ], "Oh my, how lovely! I could kiss you! He! he! he! -- he! he! he! But I wont...", "do_member_trade", [
    (assign, "$facepaint", 1),
    (troop_add_item, "trp_player", "itm_mummerpaintf"),
  ]],

  # dlga_member_talk:member_amontillado
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$amontillado", 0),
  ], "Where is The Cask of Amontillado?", "member_amontillado", [
  ]],

  # dlga_member_amontillado:do_member_trade
  [trp_npc18, "member_amontillado", [
  ], "The Cask of Amontillado is a rare draught... very rare indeed, and strong in the belly... I hear the merchants of the southwest are well known for their fine imported wines...", "do_member_trade", [
    (assign, "$amontillado", 1),
  ]],

  # dlga_member_talk:member_amontilladofound
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$amontillado", 1),
    (player_has_item, "itm_book_amontillado"),
  ], "I have found The Cask of Amontillado.", "member_amontilladofound", [
  ]],

  # dlga_member_amontilladofound:do_member_trade
  [trp_npc18, "member_amontilladofound", [
  ], "I don't believe it! Perhaps this is the very Cask of Amontillado that was promised me! Here! Drink up! It will give you strength!", "do_member_trade", [
    (troop_remove_item, "trp_player", "itm_book_amontillado"),
    (troop_raise_attribute, trp_player, ca_strength, 2),
    (display_message, "@You drink the wine and feel strong! Gained Strength +2!"),
    (assign, "$amontillado", 2),
  ]],

  # dlga_member_talk:member_telltale
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$telltale", 0),
  ], "Where is The Telltale Heart?", "member_telltale", [
  ]],

  # dlga_member_telltale:do_member_trade
  [trp_npc18, "member_telltale", [
  ], "Ah... The Telltale Heart... 'twas said to drive its owner mad with a sickening beat... quite mad, yes... yet, far less conspicuous things have been hidden beneath a barrel before, I assure you...", "do_member_trade", [
    (assign, "$telltale", 1),
  ]],

  # dlga_member_talk:member_telltalefound
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$telltale", 1),
    (player_has_item, "itm_book_telltale"),
  ], "I have found The Telltale Heart.", "member_telltalefound", [
  ]],

  # dlga_member_telltalefound:do_member_trade
  [trp_npc18, "member_telltalefound", [
  ], "Oh yes, I can hear the beat... IT IS THE BEATING OF HIS HIDEOUS HEART! He! he! he! -- he! he! he! Didn't mean to startle you... why so jumpy? Well... eat up... it will make you quick on your feet!", "do_member_trade", [
    (play_sound, "snd_Ghost"),
    (play_sound, "snd_Heartbeat"),
    (troop_remove_item, "trp_player", "itm_book_telltale"),
    (troop_raise_attribute, trp_player, ca_agility, 2),
    (display_message, "@You eat the heart and feel quick! Gained Agility +2!"),
    (assign, "$telltale", 2),
  ]],

  # dlga_member_talk:member_purloined
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$purloined", 0),
  ], "Where is The Purloined Letter?", "member_purloined", [
  ]],

  # dlga_member_purloined:do_member_trade
  [trp_npc18, "member_purloined", [
  ], "One who can find The Purloined Letter has excellent deductive reasoning... quite enough to find the nose on their face! He! he! he! -- he! he! he! -- that drunkard, Dupin... what a basket case!", "do_member_trade", [
    (assign, "$purloined", 1),
  ]],

  # dlga_member_talk:member_purloinedfound
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$purloined", 1),
    (player_has_item, "itm_book_purloined"),
  ], "I have found The Purloined Letter.", "member_purloinedfound", [
  ]],

  # dlga_member_purloinedfound:do_member_trade
  [trp_npc18, "member_purloinedfound", [
  ], "Well you certainly solved the riddle of The Purloined Letter... easy you say? Well then take a look at this then... inside the letter is the answer to another classic riddle: 'Why is a raven like a writing desk?'... no doubt you will find it enlightening... just be sure to burn it afterwards...", "do_member_trade", [
    (troop_remove_item, "trp_player", "itm_book_purloined"),
    (troop_raise_attribute, trp_player, ca_intelligence, 2),
    (display_message, "@You read the letter and feel wise! Gained Intelligence +2!"),
    (assign, "$purloined", 2),
  ]],

  # dlga_member_talk:member_goldbug
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$goldbug", 0),
  ], "Where is The Gold Bug?", "member_goldbug", [
  ]],

  # dlga_member_goldbug:do_member_trade
  [trp_npc18, "member_goldbug", [
  ], "The Gold Bug is a very charming piece of a fortune buried somewhere near the sea by the infamous Captain Kidd... 'A good glass in the bishop's hostel in the devil's seat --twenty-one degrees and thirteen minutes --northeast and by north --main branch seventh limb east side --shoot from the left eye of the death's-head --a bee-line from the tree through the shot fifty feet out.' That is all I know...", "do_member_trade", [
    (assign, "$goldbug", 1),
  ]],

  # dlga_member_talk:member_goldbugfound
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$goldbug", 1),
    (player_has_item, "itm_book_goldbug"),
  ], "I have found The Gold Bug.", "member_goldbugfound", [
  ]],

  # dlga_member_goldbugfound:do_member_trade
  [trp_npc18, "member_goldbugfound", [
  ], "Well isn't that just the nicest little gold bug you ever did see? Swallow it... I'm not joking... ever heard of a silver tongue? I daresay a gold tongue is better...", "do_member_trade", [
    (troop_remove_item, "trp_player", "itm_book_goldbug"),
    (troop_raise_attribute, trp_player, ca_charisma, 2),
    (display_message, "@You swallow the bug and feel eloquent! Gained Charisma +2!"),
    (assign, "$goldbug", 2),
  ]],

  # dlga_member_talk:member_pendulum
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc18),
    (eq, "$pendulum", 0),
    (eq, "$amontillado", 2),
    (eq, "$telltale", 2),
    (eq, "$purloined", 2),
    (eq, "$goldbug", 2),
  ], "Where is The Pendulum?", "member_pendulum", [
  ]],

  # dlga_member_pendulum:close_window
  [trp_npc18, "member_pendulum", [
  ], "Oh, you are SO very clever... The Pendulum is MINE! MINE! MINE! MINE! But uh... you are quite good after all... almost as good as Dupin... following those clues and finding those dark little secrets... I'll BORROW it to you, alright? Just give it back whenever you get... tired... of it...", "close_window", [
    (troop_add_item, "trp_player", "itm_pendulum"),
    (play_sound, "snd_Ghost"),
    (assign, "$pendulum", 2),
  ]],

  # dlga_member_talk:member_burning1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc19),
    (eq, "$oakburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Burn Oak", "member_burning1", [
  ]],

  # dlga_member_burning1:close_window
  [trp_npc19, "member_burning1", [
  ], "Wait... what are you DOING?!?!?!?", "close_window", [
    (play_sound, "snd_Burning"),
    (assign, "$oakburn", 1),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_boiling1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc19),
    (eq, "$oakburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Boil Oak", "member_boiling1", [
  ]],

  # dlga_member_boiling1:close_window
  [trp_npc19, "member_boiling1", [
  ], "Dear gods, this is vile...", "close_window", [
    (play_sound, "snd_Boiling"),
    (assign, "$oakburn", 1),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_preserving1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc19),
    (eq, "$oakburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Preserve Oak", "member_preserving1", [
  ]],

  # dlga_member_preserving1:close_window
  [trp_npc19, "member_preserving1", [
  ], "I guess I wont have to worry about termites anymore.", "close_window", [
    (play_sound, "snd_Preserving"),
    (assign, "$oakburn", 1),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_adamas1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc19),
    (player_has_item, "itm_diamondelixir"),
    (eq, "$oakadamas", 0),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (try_begin),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
      (assign, "$oakwo", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (assign, "$oakbu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenfeet"),
      (assign, "$oakpu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (assign, "$oakpr", 1),
    (try_end),
  ], "Elixir Adamas", "member_adamas1", [
  ]],

  # dlga_member_adamas1:close_window
  [trp_npc19, "member_adamas1", [
  ], "Well, I could certainly get used to this! Thank you... I regret leaving father the way I did. I know I shall never see him again now, but I will do my best to be like him. In that way I will find my own humanity.", "close_window", [
    (play_sound, "snd_Crystal"),
    (assign, "$oakadamas", 1),
    (try_begin),
      (eq, "$oakwo", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$oakbu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$oakpu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$oakpr", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (try_end),
  ]],

  # dlga_member_talk:close_window
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc19),
    (eq, "$oakburn", 0),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Oak into firewood. But first I must make nine inventory spaces...", "close_window", [
  ]],

  # dlga_member_talk:member_chop1
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc19),
    (eq, "$oakburn", 0),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Oak into firewood...", "member_chop1", [
  ]],

  # dlga_member_chop1:close_window
  [trp_npc19, "member_chop1", [
  ], "No! Not like THIS!!! AAAAA-", "close_window", [
    (play_sound, "snd_man_die"),
    (play_sound, "snd_Clatter"),
    (party_remove_members, 0, 341, 1),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (assign, "$oakdeath", 1),
  ]],

  # dlga_member_talk:member_burning2
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc20),
    (eq, "$ashburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Burn Ash", "member_burning2", [
  ]],

  # dlga_member_burning2:close_window
  [trp_npc20, "member_burning2", [
  ], "NO!!!!!!", "close_window", [
    (play_sound, "snd_Burning"),
    (assign, "$ashburn", 1),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_boiling2
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc20),
    (eq, "$ashburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Boil Ash", "member_boiling2", [
  ]],

  # dlga_member_boiling2:close_window
  [trp_npc20, "member_boiling2", [
  ], "If I had a stomach I would be sick to it. For certain.", "close_window", [
    (play_sound, "snd_Boiling"),
    (assign, "$ashburn", 1),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_preserving2
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc20),
    (eq, "$ashburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Preserve Ash", "member_preserving2", [
  ]],

  # dlga_member_preserving2:close_window
  [trp_npc20, "member_preserving2", [
  ], "Smells like mothballs...", "close_window", [
    (play_sound, "snd_Preserving"),
    (assign, "$ashburn", 1),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_adamas2
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc20),
    (player_has_item, "itm_diamondelixir"),
    (eq, "$ashadamas", 0),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (try_begin),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
      (assign, "$ashwo", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (assign, "$ashbu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenfeet"),
      (assign, "$ashpu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (assign, "$ashpr", 1),
    (try_end),
  ], "Elixir Adamas", "member_adamas2", [
  ]],

  # dlga_member_adamas2:close_window
  [trp_npc20, "member_adamas2", [
  ], "Why... I am beautiful! I wish father knew how thankful I am to him. In a story he once read to me, a very wise and powerful man said 'a heart is not judged by how much you love; but by how much you are loved by others.' I understand what that means now. Thank you.", "close_window", [
    (play_sound, "snd_Crystal"),
    (assign, "$ashadamas", 1),
    (try_begin),
      (eq, "$ashwo", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$ashbu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$ashpu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$ashpr", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (try_end),
  ]],

  # dlga_member_talk:close_window.1
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc20),
    (eq, "$ashburn", 0),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Ash into firewood. But first I must make nine inventory spaces...", "close_window", [
  ]],

  # dlga_member_talk:member_chop1.1
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc20),
    (eq, "$ashburn", 0),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Ash into firewood...", "member_chop1", [
  ]],

  # dlga_member_chop1:close_window.1
  [trp_npc20, "member_chop1", [
  ], "How could you?!?!", "close_window", [
    (play_sound, "snd_man_die"),
    (play_sound, "snd_Clatter"),
    (party_remove_members, 0, 342, 1),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (assign, "$ashdeath", 1),
  ]],

  # dlga_member_talk:member_burning3
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc21),
    (eq, "$thornburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_oil"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Burn Thorn", "member_burning3", [
  ]],

  # dlga_member_burning3:close_window
  [trp_npc21, "member_burning3", [
  ], "Help me, I'm BURNING!!!!!!", "close_window", [
    (play_sound, "snd_Burning"),
    (assign, "$thornburn", 1),
    (troop_remove_item, "trp_player", "itm_oil"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_boiling3
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc21),
    (eq, "$thornburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_sulphur"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Boil Thorn", "member_boiling3", [
  ]],

  # dlga_member_boiling3:close_window
  [trp_npc21, "member_boiling3", [
  ], "I dislike this process immensely...", "close_window", [
    (play_sound, "snd_Boiling"),
    (assign, "$thornburn", 1),
    (troop_remove_item, "trp_player", "itm_sulphur"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_putridwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_preserving3
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc21),
    (eq, "$thornburn", 0),
    (ge, "$necrorank", 3),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (player_has_item, "itm_formaldehyde"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
  ], "Preserve Thorn", "member_preserving3", [
  ]],

  # dlga_member_preserving3:close_window
  [trp_npc21, "member_preserving3", [
  ], "Ugh. The smell. So strong.", "close_window", [
    (play_sound, "snd_Preserving"),
    (assign, "$thornburn", 1),
    (troop_remove_item, "trp_player", "itm_formaldehyde"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
    (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhead"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenbody"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenhands"),
    (troop_add_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
    (troop_equip_items, "$g_talk_troop"),
  ]],

  # dlga_member_talk:member_adamas3
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc21),
    (player_has_item, "itm_diamondelixir"),
    (eq, "$thornadamas", 0),
    (this_or_next|player_has_item, "itm_book_philosopherstone"),
    (player_has_item, "itm_book_infinitystone"),
    (try_begin),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
      (assign, "$thornwo", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (assign, "$thornbu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_putridwoodenfeet"),
      (assign, "$thornpu", 1),
    (else_try),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_has_item_equipped, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (assign, "$thornpr", 1),
    (try_end),
  ], "Elixir Adamas", "member_adamas3", [
  ]],

  # dlga_member_adamas3:close_window
  [trp_npc21, "member_adamas3", [
  ], "Words cannot express... I was too harsh with father. I said things I can never take back, especially now - though I know he forgave me even as I said them. I have been angry for a long time, but no longer. I thank you for his gift.", "close_window", [
    (play_sound, "snd_Crystal"),
    (assign, "$thornadamas", 1),
    (try_begin),
      (eq, "$thornwo", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_woodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$thornbu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_burnedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$thornpu", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_putridwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (else_try),
      (eq, "$thornpr", 1),
      (troop_remove_item, "trp_player", "itm_diamondelixir"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhead"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenbody"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenhands"),
      (troop_remove_item, "$g_talk_troop", "itm_preservedwoodenfeet"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhead"),
      (troop_add_item, "$g_talk_troop", "itm_diamondbody"),
      (troop_add_item, "$g_talk_troop", "itm_diamondhands"),
      (troop_add_item, "$g_talk_troop", "itm_diamondfeet"),
      (troop_equip_items, "$g_talk_troop"),
    (try_end),
  ]],

  # dlga_member_talk:close_window.2
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (neg|ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc21),
    (eq, "$thornburn", 0),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Thorn into firewood. But first I must make nine inventory spaces...", "close_window", [
  ]],

  # dlga_member_talk:member_chop1.2
  [anyone|plyr, "member_talk", [
    (store_free_inventory_capacity, ":free_cap", trp_player),
    (ge, ":free_cap", 9),
    (eq, "$g_talk_troop", trp_npc21),
    (eq, "$thornburn", 0),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhead"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenbody"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenhands"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_woodenfeet"),
    (this_or_next|troop_has_item_equipped, "trp_player", "itm_axeblack"),
    (player_has_item, "itm_axeblack"),
  ], "Chop Thorn into firewood...", "member_chop1", [
  ]],

  # dlga_member_chop1:close_window.2
  [trp_npc21, "member_chop1", [
  ], "What... WAIT!!!", "close_window", [
    (play_sound, "snd_man_die"),
    (play_sound, "snd_Clatter"),
    (party_remove_members, 0, 343, 1),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (troop_add_item, "trp_player", "itm_wood"),
    (assign, "$thorndeath", 1),
  ]],

  # dlga_member_talk:member_makeghoul
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc22),
  ], "Create a Vampire.", "member_makeghoul", [
  ]],

  # dlga_member_makeghoul:member_makeghoul_2
  [trp_npc22, "member_makeghoul", [
  ], "I can perform the ancient ritual required to turn a prisoner into a Vampire. I refuse to use my own blood, for... personal reasons - so I will require one Vampire Blood to perform the ritual.", "member_makeghoul_2", [
  ]],

  # dlga_member_makeghoul_2:close_window
  [trp_npc22|plyr, "member_makeghoul_2", [
    (store_item_kind_count, ":item_count", itm_vblood, trp_player),
    (ge, ":item_count", 1),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
  ], "Do it.", "close_window", [
    (troop_remove_item, "trp_player", "itm_vblood"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_join, trp_vampire, 0),
    (display_message, "@Lamia drains a prisoner's blood, then makes them drink the blood you provided, and they join your ranks as a Vampire!"),
  ]],

  # dlga_member_makeghoul_2:close_window.1
  [trp_npc22|plyr, "member_makeghoul_2", [
  ], "Not now...", "close_window", [
  ]],

  # dlga_member_talk:member_bones
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc23),
    (troop_has_item_equipped, "$g_talk_troop", "itm_skullclub"),
    (troop_has_item_equipped, "$g_talk_troop", "itm_skullclub_dual"),
  ], "Read the Bones", "member_bones", [
  ]],

  # dlga_member_bones:close_window
  [trp_npc23, "member_bones", [
  ], "Ask the bones a question - form it clearly in your mind, but remember: the good bone likes to tell the truth, and the bad bone likes to lie. I will prepare myself for the ritual, mon...", "close_window", [
    (change_screen_map),
    (jump_to_menu, "mnu_readbones"),
  ]],

  # dlga_member_talk:member_gateask
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc23),
    (eq, "$gateask", 0),
  ], "Where is the gate to the underworld?.", "member_gateask", [
  ]],

  # dlga_member_gateask:do_member_trade
  [trp_npc23, "member_gateask", [
  ], "I be wondering when you be asking me that, mon. To tell you the truth, I don't be remembering it clearly. A great many... dark things... happened after I be leaving that gate. It was far, far in the west. Go west, mon.", "do_member_trade", [
    (assign, "$gateask", 1),
  ]],

  # dlga_member_talk:member_shellask
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc23),
    (eq, "$shellask", 0),
    (store_item_kind_count, ":item_count", itm_book_strangeshell, trp_player),
    (ge, ":item_count", 1),
  ], "Can you tell me anything about this strange shell?.", "member_shellask", [
  ]],

  # dlga_member_shellask:do_member_trade
  [trp_npc23, "member_shellask", [
  ], "Heyyyyy mon... now that be something I haven't seen in years. The people of the coastal fishing villages be making these as tributes to Poseidon, God of the Sea. Since it be Poseidon who created the horse with his trident, horses be considered the ultimate sacrifice to him, mon. But to be invoking the name of Poseidon you would need an altar... or a cauldron...", "do_member_trade", [
    (assign, "$shellask", 1),
  ]],

  # dlga_member_talk:member_makebitten
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc23),
  ], "Create a Werewolf.", "member_makebitten", [
  ]],

  # dlga_member_makebitten:member_makebitten_2
  [trp_npc23, "member_makebitten", [
  ], "Yeah, mon... I can be biting a prisoner and making them a Werewolf - but I be researching ways to make myself stronger, so I will need one Werewolf Blood to be doing this. It's a fair deal, eh?", "member_makebitten_2", [
  ]],

  # dlga_member_makebitten_2:close_window
  [trp_npc23|plyr, "member_makebitten_2", [
    (store_item_kind_count, ":item_count", itm_wblood, trp_player),
    (ge, ":item_count", 1),
    (party_get_num_prisoners, ":prisoner_count", p_main_party),
    (ge, ":prisoner_count", 1),
    (party_get_free_companions_capacity, ":dest_val", p_main_party),
    (ge, ":dest_val", 1),
  ], "Do it.", "close_window", [
    (troop_remove_item, "trp_player", "itm_wblood"),
    (party_prisoner_stack_get_troop_id, ":prisoner_troop", p_main_party, 0),
    (remove_troops_from_prisoners, ":prisoner_troop", 1),
    (troop_join, trp_werewolf, 0),
    (display_message, "@Crossbones bites a prisoner, and after they recover from the initial symptoms, they join your ranks as a Werewolf!"),
  ]],

  # dlga_member_makebitten_2:close_window.1
  [trp_npc23|plyr, "member_makebitten_2", [
  ], "Not now...", "close_window", [
  ]],

  # dlga_member_talk:member_spectacles
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc25),
    (eq, "$spectacles", 0),
    (troop_has_item_equipped, "$g_talk_troop", "itm_silverspectacles"),
  ], "Tell me about the contraption on your face.", "member_spectacles", [
  ]],

  # dlga_member_spectacles:do_member_trade
  [trp_npc25, "member_spectacles", [
  ], "They are interesting are they not? I found them in my own pocket a few years ago, and they do wonders for my poor eyesight! I am afraid I know little else about them, other than that they bear the inscription 'NA CL AG' - it puzzled me quite a bit at first, until I was watching a patron at the tavern here eat salted pork. It suddently came to me: NA CL, of course, is the chemical formula for sodium chloride, or salt! Following that deduction, AG must be the chemical formula for silver! Salt and silver! Curious indeed! They are truly one-of-a-kind - I have often wondered who made them, and whether it was the great artificer I have speculated about.", "do_member_trade", [
    (assign, "$spectacles", 1),
  ]],

  # dlga_member_talk:member_ravenask
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc25),
    (eq, "$ravenask", 0),
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravengloves"),
  ], "Tell me about the gloves you wear.", "member_ravenask", [
  ]],

  # dlga_member_ravenask:do_member_trade
  [trp_npc25, "member_ravenask", [
  ], "They are quite exquisite, indeed... I have had them as long as I can remember. They bear embroidery, forming the words 'O.Z. Corvus'. It may very well be a simple brand name - the word 'Corvus' is latin for the species of birds known as 'Ravens', which are common in Calradia... I do wonder what the 'O.Z.' could stand for. Judging by the pattern of scratches on the gloves, they were used for falconry - once considered a noble sport - and with a rather large bird. In any case, they are remarkably warm and comfortable!", "do_member_trade", [
    (assign, "$ravenask", 1),
  ]],

  # dlga_member_talk:member_metatron
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc26),
    (troop_has_item_equipped, "$g_talk_troop", "itm_rasputinstaff"),
  ], "Ask Metatron", "member_metatron", [
  ]],

  # dlga_member_metatron:close_window
  [trp_npc26, "member_metatron", [
  ], "Ask Metatron a question - form it clearly in your mind. I will prepare myself for the ritual...", "close_window", [
    (change_screen_map),
    (jump_to_menu, "mnu_askmetatron"),
  ]],

  # dlga_member_talk:member_tutor_nopledge
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc26),
    (neg|eq, "$pledge", 13),
  ], "Demonic Tutor", "member_tutor_nopledge", [
  ]],

  # dlga_member_tutor_nopledge:close_window
  [trp_npc26, "member_tutor_nopledge", [
  ], "I cannot instruct you further until you pledge your life to The Bloodfountain. It is forbidden.", "close_window", [
  ]],

  # dlga_member_talk:member_tutor
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc26),
    (eq, "$pledge", 13),
  ], "Demonic Tutor", "member_tutor", [
  ]],

  # dlga_member_tutor:close_window
  [trp_npc26, "member_tutor", [
  ], "I know all of the rituals that lie within the Necronomicon. What is your desire?", "close_window", [
    (jump_to_menu, "mnu_camp_action_read_necronomicon"),
    (finish_mission),
  ]],

  # dlga_member_talk:member_voice
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc26),
    (eq, "$warcrytown1", 1),
    (eq, "$warcrytown2", 1),
    (eq, "$warcrytown3", 1),
    (eq, "$warcrytown4", 1),
    (eq, "$warcrytown5", 1),
    (eq, "$warcrytown6", 1),
    (eq, "$warcrytown7", 1),
    (eq, "$warcrytown8", 1),
    (eq, "$warcrytown9", 1),
    (eq, "$warcrytown10", 1),
    (eq, "$warcrytown11", 1),
    (eq, "$warcrytown12", 1),
    (eq, "$warcrytown13", 1),
    (eq, "$warcrytown14", 1),
    (eq, "$warcrytown15", 1),
    (eq, "$warcrytown16", 1),
    (eq, "$warcrytown17", 1),
    (eq, "$warcrytown18", 1),
    (eq, "$mephistopheles", 0),
  ], "Rasputin's Requiem", "member_voice", [
  ]],

  # dlga_member_voice:member_voice2
  [trp_npc26, "member_voice", [
    (assign, "$mephistopheles", 1),
  ], "My quest is complete - well done, chosen one. Now that Calradia has heard the prophecy of its impending doom, you must carry on as the harbinger of the coming apocalypse...", "member_voice2", [
  ]],

  # dlga_member_voice2:member_voice3
  [trp_npc26|plyr, "member_voice2", [
  ], "Apocalypse? That sounds promising.", "member_voice3", [
  ]],

  # dlga_member_voice3:member_voice4
  [trp_npc26, "member_voice3", [
  ], "Yes... before we left Old Zendar, The Bloodfountain placed a seed of evil inside my brain... it is now fully incubated. I must die to bring forth The Chrysalis, in the service of ultimate evil... a more glorious sacrifice I cannot imagine! It will be fragile - you MUST protect it until it can mature, or all will be lost, for it cannot heal until then. Now... kill me! Protect The Chrysalis! Let it grow - and with it, the destruction of this land. Death to Calradia!", "member_voice4", [
  ]],

  # dlga_member_voice4:close_window
  [trp_npc26|plyr, "member_voice4", [
  ], "Death to Calradia! And to you as well, Rasputin. Farewell...", "close_window", [
    (display_message, "@You swiftly decapitate Rasputin, and from his severed head, The Chrysalis bursts forth!"),
    (party_remove_members, 0, 348, 1),
    (party_add_members, "p_main_party", "trp_chrysalis", 1),
    (store_current_day, "$Chrysalistime"),
    (val_add, "$Chrysalistime", 32),
  ]],

  # dlga_member_talk:member_rewrite1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc30),
    (eq, "$rewrite", 0),
  ], "Tell me about the dagger you carry.", "member_rewrite1", [
  ]],

  # dlga_member_rewrite1:do_member_trade
  [trp_npc30, "member_rewrite1", [
  ], "With the help of Fortunato, Dupin, and The Raven, your part in the story can be rewritten to change your abilities, using my Quill - just as I did for myself in The King of Shadows, actually. I suppose I got lucky. For beware: the effects of this spell are completely random and permanent! You could just as easily become godlike or infantile, so choose wisely whether or not to proceed.", "do_member_trade", [
    (assign, "$rewrite", 1),
  ]],

  # dlga_member_talk:member_rewriteb
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc30),
    (eq, "$rewrite", 1),
    (troop_has_item_equipped, "$g_talk_troop", "itm_poedagger"),
    (eq, "$background_type", cb_writer),
  ], "I can rewrite my part in the story myself!", "member_rewriteb", [
  ]],

  # dlga_member_talk:member_rewrite
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc30),
    (eq, "$rewrite", 1),
    (troop_has_item_equipped, "$g_talk_troop", "itm_poedagger"),
    (main_party_has_troop, trp_npc27),
    (main_party_has_troop, trp_npc25),
    (main_party_has_troop, trp_npc18),
  ], "Rewrite my part in the story.", "member_rewrite", [
  ]],

  # dlga_member_rewriteb:do_member_trade
  [trp_npc30, "member_rewriteb", [
  ], "By all means, do so - and when you are finished there is a favor I wish to ask of you in return for the use of my quill...", "do_member_trade", [
    (store_attribute_level, "$levelstr", trp_player, ca_strength),
    (store_attribute_level, "$levelagi", trp_player, ca_agility),
    (store_attribute_level, "$levelint", trp_player, ca_intelligence),
    (store_attribute_level, "$levelcha", trp_player, ca_charisma),
    (val_mul, "$levelstr", -1),
    (val_mul, "$levelagi", -1),
    (val_mul, "$levelint", -1),
    (val_mul, "$levelcha", -1),
    (troop_raise_attribute, trp_player, ca_strength, "$levelstr"),
    (troop_raise_attribute, trp_player, ca_agility, "$levelagi"),
    (troop_raise_attribute, trp_player, ca_intelligence, "$levelint"),
    (troop_raise_attribute, trp_player, ca_charisma, "$levelcha"),
    (store_random_in_range, "$levelrandstr", 0, 40),
    (store_random_in_range, "$levelrandagi", 0, 40),
    (store_random_in_range, "$levelrandint", 0, 40),
    (store_random_in_range, "$levelrandcha", 0, 40),
    (troop_raise_attribute, trp_player, ca_strength, "$levelrandstr"),
    (troop_raise_attribute, trp_player, ca_agility, "$levelrandagi"),
    (troop_raise_attribute, trp_player, ca_intelligence, "$levelrandint"),
    (troop_raise_attribute, trp_player, ca_charisma, "$levelrandcha"),
    (display_message, "@You feel disoriented... Strength, Agility, Intelligence and Charisma completely randomized!"),
    (assign, "$rewrite", 2),
  ]],

  # dlga_member_rewrite:do_member_trade
  [trp_npc30, "member_rewrite", [
  ], "I will do as you wish - and when we are finished there is a favor I wish to ask of you in return. Now. Hold very still...", "do_member_trade", [
    (store_attribute_level, "$levelstr", trp_player, ca_strength),
    (store_attribute_level, "$levelagi", trp_player, ca_agility),
    (store_attribute_level, "$levelint", trp_player, ca_intelligence),
    (store_attribute_level, "$levelcha", trp_player, ca_charisma),
    (val_mul, "$levelstr", -1),
    (val_mul, "$levelagi", -1),
    (val_mul, "$levelint", -1),
    (val_mul, "$levelcha", -1),
    (troop_raise_attribute, trp_player, ca_strength, "$levelstr"),
    (troop_raise_attribute, trp_player, ca_agility, "$levelagi"),
    (troop_raise_attribute, trp_player, ca_intelligence, "$levelint"),
    (troop_raise_attribute, trp_player, ca_charisma, "$levelcha"),
    (store_random_in_range, "$levelrandstr", 0, 30),
    (store_random_in_range, "$levelrandagi", 0, 30),
    (store_random_in_range, "$levelrandint", 0, 30),
    (store_random_in_range, "$levelrandcha", 0, 30),
    (troop_raise_attribute, trp_player, ca_strength, "$levelrandstr"),
    (troop_raise_attribute, trp_player, ca_agility, "$levelrandagi"),
    (troop_raise_attribute, trp_player, ca_intelligence, "$levelrandint"),
    (troop_raise_attribute, trp_player, ca_charisma, "$levelrandcha"),
    (display_message, "@You feel disoriented... Strength, Agility, Intelligence and Charisma completely randomized!"),
    (assign, "$rewrite", 2),
  ]],

  # dlga_member_talk:member_sphinx1
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc30),
    (eq, "$rewrite", 2),
  ], "A favor?", "member_sphinx1", [
  ]],

  # dlga_member_sphinx1:member_sphinx2
  [trp_npc30, "member_sphinx1", [
  ], "Ah! You remembered! Delightful. Well you see, in The King of Shadows I tamed a great creature during my journeys, known as The Sphinx. It was dusk. In the midst of a wide valley was carved a narrow road, on which I traveled with my host, when my personal carriage was suddenly rocked by a violent impact, causing the horses to panic. It was all I could do to trip the failsafe to release the terrified creatures, and hit the brake to come to a stop before they ran me to ruin. The thing was INSIDE the carriage... I brandished my quill and was about to write whatever it was out of existence, when by the red glow I saw it had already found what it had come for, in such a whirlwind of fury... and laughed. It was devouring the velvet draperies.", "member_sphinx2", [
  ]],

  # dlga_member_sphinx2:member_sphinx3
  [anyone|plyr, "member_sphinx2", [
  ], "Ha.", "member_sphinx3", [
  ]],

  # dlga_member_sphinx3:do_member_trade
  [trp_npc30, "member_sphinx3", [
  ], "Yes well, that would seem to indicate that The Sphinx really exists now... somewhere. I do not recall exactly where I was in the story at the time, but I do remember the silhouette of a windmill amidst a village on the horizon. Come! Upon your word, let us begin the search for my horrific little friend, and I will consider your debt paid in full when we find it. With interest, no less!", "do_member_trade", [
    (assign, "$rewrite", 3),
  ]],

  # dlga_member_talk:member_kafe
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc34),
    (ge, "$interlude", 36),
  ], "Perform Kafemanteia?", "member_kafe", [
  ]],

  # dlga_member_kafe:close_window
  [anyone, "member_kafe", [
  ], "Ask the cup a question - form it clearly in your mind. I will prepare myself for the ritual...", "close_window", [
    (change_screen_map),
    (jump_to_menu, "mnu_kafe_izanagi"),
  ]],

  # dlga_member_talk:close_window.3
  [anyone|plyr, "member_talk", [
  ], "Never mind.", "close_window", [
  ]],

  # dlga_member_question:member_question_2
  [anyone, "member_question", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "member_question_2", [
  ]],

  # dlga_member_question:member_question_2.1
  [anyone, "member_question", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Nevermore?", "member_question_2", [
  ]],

  # dlga_member_talk:member_annabel
  [anyone|plyr, "member_talk", [
    (eq, "$g_talk_troop", trp_npc27),
    (player_has_item, "itm_book_annabel"),
  ], "Annabel's Ring.", "member_annabel", [
  ]],

  # dlga_member_annabel:raven_b3
  [trp_npc27, "member_annabel", [
  ], "Here lies the body of Annabel Lee - No living woman was fairer than she - And no love ever loved was greater than - The love loved by she and her beloved man...", "raven_b3", [
  ]],

  # dlga_raven_b3:raven_more
  [trp_npc27|plyr, "raven_b3", [
  ], "Tell me more...", "raven_more", [
  ]],

  # dlga_raven_b3:close_window
  [trp_npc27|plyr, "raven_b3", [
  ], "Nonsense...", "close_window", [
  ]],

  # dlga_raven_more:raven_more2
  [trp_npc27, "raven_more", [
  ], "If perfect love you also seek - Into her sepulchre then peek - A ruby from a foreign land - Bound with gold and black coral band - A little wine, and some bread - And candlelight, and a soft bed - Is quite the perfect way to say - I love you more each passing day...", "raven_more2", [
  ]],

  # dlga_raven_more2:raven_more3
  [trp_npc27|plyr, "raven_more2", [
  ], "How poetic. Go on...", "raven_more3", [
  ]],

  # dlga_raven_more2:close_window
  [trp_npc27|plyr, "raven_more2", [
  ], "Rubbish...", "close_window", [
  ]],

  # dlga_raven_more3:raven_more4
  [trp_npc27, "raven_more3", [
  ], "And a heart, a diamond, a club, or a spade - Are the gambles on which the game is made - And when the chips are down, often decide - Where the winning hand abides - While something old, something new - Something borrowed, or something blue - Will temper dispositions - For times of hard transition...", "raven_more4", [
  ]],

  # dlga_raven_more4:raven_more5
  [trp_npc27|plyr, "raven_more4", [
  ], "How dramatic...", "raven_more5", [
  ]],

  # dlga_raven_more4:close_window
  [trp_npc27|plyr, "raven_more4", [
  ], "Indecipherable...", "close_window", [
  ]],

  # dlga_raven_more5:raven_more6
  [trp_npc27, "raven_more5", [
    (troop_get_type, ":troop_type", trp_player),
    (val_mod, ":troop_type", 2),
    (neg|eq, ":troop_type", 1),
  ], "Sugar, and spice, and everything nice - Are what every bad girl craves - Mayhaps come Nepenthe - Poured forth from they who lent thee - Nevermore will speak this riddle, of this tomb above the waves...", "raven_more6", [
  ]],

  # dlga_raven_more6:close_window
  [trp_npc27|plyr, "raven_more6", [
  ], "Mmmm. Sounds delicious...", "close_window", [
  ]],

  # dlga_raven_more5:raven_more6.1
  [trp_npc27, "raven_more5", [
    (troop_get_type, ":troop_type", trp_player),
    (val_mod, ":troop_type", 2),
    (eq, ":troop_type", 1),
  ], "Snakes, and snails, and puppy dog tails - Are how all bad boys are made - Mayhaps come Respite - Poured forth from they who lent thee - Nevermore will speak this riddle, of this tomb above the waves...", "raven_more6", [
  ]],

  # dlga_raven_more6:close_window.1
  [trp_npc27|plyr, "raven_more6", [
  ], "Oooh. Sounds sweet...", "close_window", [
  ]],

  # dlga_member_question:member_question_2.2
  [anyone, "member_question", [
  ], "Very well. What did you want to ask?", "member_question_2", [
  ]],

  # dlga_member_question_2:member_morale
  [anyone|plyr, "member_question_2", [
  ], "How do you feel about the way things are going in this company?", "member_morale", [
  ]],

  # dlga_member_question_2:member_background_recap
  [anyone|plyr, "member_question_2", [
  ], "Tell me your story again.", "member_background_recap", [
  ]],

  # dlga_member_question_2:member_fief_grant_1
  [anyone|plyr, "member_question_2", [
    (eq, "$players_kingdom", fac_player_supporters_faction),
    (faction_slot_eq, "fac_player_supporters_faction", slot_faction_state, sfs_active),
    (faction_slot_eq, "fac_player_supporters_faction", slot_faction_leader, 0),
    (is_between, "$g_talk_troop", trp_npc1, trp_npc17),
  ], "Would you be interested in holding a fief?", "member_fief_grant_1", [
  ]],

  # dlga_member_fief_grant_1:member_fief_grant_2
  [anyone, "member_fief_grant_1", [
  ], "Which fief did you have in mind?", "member_fief_grant_2", [
  ]],

  # dlga_member_fief_grant_2:member_fief_grant_3
  [anyone|plyr|repeat_for_parties, "member_fief_grant_2", [
    (store_repeat_object, ":repeat_object"),
    (is_between, ":repeat_object", centers_begin, centers_end),
    (store_faction_of_party, ":faction_no", ":repeat_object"),
    (eq, ":faction_no", fac_player_supporters_faction),
    (neg|party_slot_ge, ":repeat_object", slot_town_lord, 323),
    (str_store_party_name, s11, ":repeat_object"),
  ], "{s11}", "member_fief_grant_3", [
    (store_repeat_object, "$temp"),
  ]],

  # dlga_member_fief_grant_2:do_member_trade
  [anyone|plyr, "member_fief_grant_2", [
  ], "Never mind -- there is no fief I can offer.", "do_member_trade", [
  ]],

  # dlga_member_fief_grant_3:close_window
  [anyone, "member_fief_grant_3", [
  ], "{s5}", "close_window", [
    (call_script, "script_npc_morale", "$g_talk_troop"),
    (assign, ":reg0_val", reg0),
    (remove_member_from_party, "$g_talk_troop", p_main_party),
    (try_begin),
      (neg|troop_slot_eq, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
      (assign, ":tmp_val", -1),
      (try_for_range_backwards, ":i_loop", 347, 489),
        (eq, ":tmp_val", -1),
        (assign, ":tmp_val_2", 0),
        (try_for_range, ":i_loop_2", 0, 491),
          (troop_slot_eq, ":i_loop_2", slot_troop_banner_scene_prop, ":i_loop"),
          (assign, ":tmp_val_2", 1),
        (try_end),
        (eq, ":tmp_val_2", 0),
        (assign, ":tmp_val", ":i_loop"),
      (try_end),
      (try_begin),
        (ge, ":tmp_val", 0),
        (troop_set_slot, "$g_talk_troop", slot_troop_banner_scene_prop, ":tmp_val"),
      (try_end),
      (troop_set_slot, "$g_talk_troop", slot_troop_occupation, slto_kingdom_hero),
    (try_end),
    (troop_set_slot, "$g_talk_troop", slot_troop_prisoner_of_party, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_custom_banner_flag_type, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_custom_banner_map_flag_type, -1),
    (troop_set_slot, "$g_talk_troop", slot_troop_playerparty_history, 0),
    (call_script, "script_init_companion_vassal_slots", "$g_talk_troop"),
    (troop_set_faction, "$g_talk_troop", "fac_player_supporters_faction"),
    (call_script, "script_give_center_to_lord", "$temp", "$g_talk_troop", 0),
    (try_begin),
      (troop_slot_eq, "$g_talk_troop", slot_troop_original_faction, 0),
      (party_get_slot, ":original_faction", "$temp", slot_center_original_faction),
      (troop_set_slot, "$g_talk_troop", slot_troop_original_faction, ":original_faction"),
    (try_end),
    (store_character_level, ":char_level", "$g_talk_troop"),
    (val_mul, ":char_level", 15),
    (val_max, ":char_level", 200),
    (troop_set_slot, "$g_talk_troop", slot_troop_renown, ":char_level"),
    (troop_set_slot, "$g_talk_troop", slot_troop_wealth, 2500),
    (str_store_troop_name_plural, s12, "$g_talk_troop"),
    (troop_get_type, ":troop_type", "$g_talk_troop"),
    (val_mod, ":troop_type", 2),
    (try_begin),
      (eq, "$g_talk_troop", trp_npc10),
      (str_store_string, s14, "@Tribune {s12}"),
    (else_try),
      (eq, ":troop_type", 1),
      (str_store_string, s14, "@Lady {s12}"),
    (else_try),
      (str_store_string, s14, "@Lord {s12}"),
    (try_end),
    (troop_set_name, "$g_talk_troop", s14),
    (troop_add_item, "$g_talk_troop", "itm_leather_gloves", 0),
    (troop_add_item, "$g_talk_troop", "itm_woolen_hood", 0),
    (troop_add_item, "$g_talk_troop", "itm_mail_shirt", 0),
    (troop_add_item, "$g_talk_troop", "itm_hide_covered_round_shield", 0),
    (troop_equip_items, "$g_talk_troop"),
    (store_div, ":quot_val", ":reg0_val", 3),
    (call_script, "script_change_player_relation_with_troop", "$g_talk_troop", ":quot_val"),
    (call_script, "script_update_troop_notes", "$g_talk_troop"),
    (str_store_party_name, s17, "$temp"),
    (try_begin),
      (eq, "$g_talk_troop", trp_npc1),
      (str_store_string, s5, "@You'd make me lord of {s17}, Boss? Well, that would be the kindest thing that anyone has ever done for me in a long time. Heh. I'll make the most of it -- you can count on that. I have to say, though -- I'm not sure how the other lords of this realm will react, when they find old Borcha in their august company."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc2),
      (str_store_string, s5, "@{s17} as a fief? Well, I've always thought in terms of buying and selling goods, not in terms of governing anything. But now that you mention it, I bet I could make that place turn a fair bit of revenue. I thank you, {my Lord/my lady} -- this is a very kind turn that you have done me."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc3),
      (str_store_string, s5, "@{Sire/My lady}, it is most generous of you to offer me {s17}. I would be pleased to hold it, and dedicate myself to the moral and material uplift of its inhabitants."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc4),
      (str_store_string, s5, "@It is good of you to grant me {s17} as a fief -- and most appropriate. Proud indeed is the king who has a baron of the House of Rolf as {his/her} vassal."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc5),
      (str_store_string, s5, "@Bahadur -- I would be most pleased to hold {s17}. I will send word to the hills, to my kinsmen, and let them know that there is honorable gold to be earned serving under me in your armies -- and they will come flocking to fight for you!"),
    (else_try),
      (eq, "$g_talk_troop", trp_npc6),
      (str_store_string, s5, "@{Sir/Lady} -- I am surprised that you find me worthy to govern men, as I am just beginning to learn to govern myself. But if you indeed wish it, I would be most honored to hold {s17} in your name, and dedicate myself to the protection of those who live there."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc7),
      (str_store_string, s5, "@Aye, I'll hold {s17} -- and give it a reputation that strikes fear in the hearts of thieves and brigands across Calradia. Thank you, {sire/madame}, for this opportunity."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc8),
      (str_store_string, s5, "@You'd make me a thegn? Well, I suppose that I can postpone reclaiming my inheritance for a little while longer, and make my great hall at {s17}. Some day, I may travel over the seas to take back what is mine, but until then, I would be pleased to raise a band of battle-hardened Nords to fight under your banner."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc9),
      (str_store_string, s5, "@{Sire/My lady}, I was cheated of my inheritance -- but now, with this offer of this estate, you make right what was wrong. It would give me the greatest honor to serve you, to fight for you, and to hold this land in fief to you."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc10),
      (str_store_string, s5, "@You'd make me a lord? Well, no thank you -- but if you would call me 'tribune' -- the tribunes being the people's servants in the old times -- then I suppose I could bring myself to run {s17} for you. I'd put food in the bellies of the hungry, and raise a fine force of Rhodok foot to fight on your behalf, {Brother/Sister}. But I can't promise that the real blue-bloods will enjoy rubbing shoulders with me in your councils."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc11),
      (str_store_string, s5, "@Ay! You'd grant old Katrin a title of nobility? Well, I'd be daft to turn you down, now wouldn't I? My, the strange turns that life takes... Fancy this old bag of bones becoming a great peer of the realm of Calradia."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc12),
      (str_store_string, s5, "@Well, {sire/my lady}, I'd have you know that don't believe in the holding of land in fief to the king. Farmers and landholders should govern their own affairs, under the distant watch of the sovereign. That being said, Calradia has seen far too much bloodshed for us to turn the social order on its head right now. Give me that land, and I'll endeavor to prepare it for a brighter future -- if not in this generation, than perhaps in the next."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc13),
      (str_store_string, s5, "@How generous and kind of you, {sire/my lady}. Allow me to express the utmost reverence for your wisdom in selecting me. Truly, your perspicacity exceeds that of King Laminur, who could read the character of a man from a single hair of his head. Your judgment surpasses that of the Emperor Akembra, to whom even the jinns submitted their disputes. Anyway, I accept."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc14),
      (str_store_string, s5, "@You do me a great honor, captain. In Geroia, a youngest son such as myself has few opportunities to earn a fief of his own. But here, in Calradia, there is still the chance for a man to win with his sword what was denied him by his birth! I shall hold {s17} as your vassal, and raise an army to fight for your glory and for mine."),
    (else_try),
      (eq, "$g_talk_troop", trp_npc15),
      (str_store_string, s5, "@Well, {sir/my lady}, that's a gracious act, and marks you as the kind of monarch who can save this sorry land from the incompetence of the current batch. I suspect a lot of the noble lords around here will think that a commoner like me isn't fit to hold a fief. Well, when they see what I do with it, and what revenues I can bring in, they'll change their tune!"),
    (else_try),
      (eq, "$g_talk_troop", trp_npc16),
      (str_store_string, s5, "@Oh, that's most generous of you, {sire/my lady}. I've been in and out of many a great hall or manor -- not always with the master's permission, I should add -- but I never thought I'd own one myself. Let me think... When I collect my first year's rents, what baubles shall I buy myself?"),
    (try_end),
  ]],

  # dlga_member_morale:do_member_trade
  [anyone, "member_morale", [
    (call_script, "script_npc_morale", "$g_talk_troop"),
  ], "{s21}", "do_member_trade", [
  ]],

  # dlga_member_background_recap:member_background_recap_2
  [anyone, "member_background_recap", [
    (troop_get_slot, ":first_met", "$g_talk_troop", slot_troop_first_encountered),
    (str_store_party_name, s20, ":first_met"),
    (troop_get_slot, ":home", "$g_talk_troop", slot_troop_home),
    (str_store_party_name, s21, ":home"),
    (troop_get_slot, ":recap", "$g_talk_troop", slot_troop_home_recap),
    (str_store_string, s5, ":recap"),
  ], "{s5}", "member_background_recap_2", [
  ]],

  # dlga_member_background_recap_2:member_background_recap_3
  [anyone, "member_background_recap_2", [
    (str_clear, s19),
    (troop_get_slot, ":backstory_b", "$g_talk_troop", slot_troop_backstory_b),
    (str_store_string, s5, ":backstory_b"),
  ], "{s5}", "member_background_recap_3", [
  ]],

  # dlga_member_background_recap_3:do_member_trade
  [anyone, "member_background_recap_3", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "do_member_trade", [
  ]],

  # dlga_member_background_recap_3:do_member_trade.1
  [anyone, "member_background_recap_3", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Life!", "do_member_trade", [
  ]],

  # dlga_member_background_recap_3:do_member_trade.2
  [anyone, "member_background_recap_3", [
  ], "Then shortly after, I joined up with you.", "do_member_trade", [
  ]],

  # dlga_do_member_view_char:member_talk
  [anyone, "do_member_view_char", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
  ], "...", "member_talk", [
  ]],

  # dlga_do_member_view_char:member_talk.1
  [anyone, "do_member_view_char", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
  ], "Nevermore?", "member_talk", [
  ]],

  # dlga_do_member_view_char:member_talk.2
  [anyone, "do_member_view_char", [
  ], "Anything else?", "member_talk", [
  ]],

  # dlga_start:close_window.63
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (eq, "$talk_context", tc_tavern_talk),
    (main_party_has_troop, "$g_talk_troop"),
  ], "...", "close_window", [
  ]],

  # dlga_start:close_window.64
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (eq, "$talk_context", tc_tavern_talk),
    (main_party_has_troop, "$g_talk_troop"),
  ], "Nevermore...", "close_window", [
  ]],

  # dlga_start:close_window.65
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (eq, "$talk_context", tc_tavern_talk),
    (main_party_has_troop, "$g_talk_troop"),
  ], "Let's leave whenever you are ready.", "close_window", [
  ]],

  # dlga_start:close_window.66
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_hunter_crossbow2"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ], "...", "close_window", [
  ]],

  # dlga_start:close_window.67
  [anyone, "start", [
    (troop_has_item_equipped, "$g_talk_troop", "itm_ravenhead"),
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ], "Nevermore!", "close_window", [
  ]],

  # dlga_start:close_window.68
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (troop_slot_eq, "$g_talk_troop", slot_troop_turned_down_twice, 1),
  ], "Please do not waste any more of my time today, {sir/madame}. Perhaps we shall meet again in our travels.", "close_window", [
  ]],

  # dlga_start:companion_recruit_intro_response
  [anyone, "start", [
    (is_between, "$g_talk_troop", companions_begin, companions_end),
    (try_begin),
      (eq, "$g_talk_troop", trp_npc17),
      (assign, "$bloodrm", 1),
      (assign, "$gorgonrm", 1),
    (else_try),
      (eq, "$g_talk_troop", trp_npc18),
      (assign, "$fortunatorm", 1),
    (else_try),
      (this_or_next|eq, "$g_talk_troop", trp_npc26),
      (player_has_item, "itm_book_rasputinbrain"),
      (assign, "$requiemrm", 1),
    (else_try),
      (eq, "$g_talk_troop", trp_npc30),
      (assign, "$shaderm", 1),
    (try_end),
    (troop_slot_eq, "$g_talk_troop", slot_troop_occupation, 0),
    (eq, "$g_talk_troop_met", 0),
    (troop_get_slot, ":intro", "$g_talk_troop", slot_troop_intro),
    (str_store_string, s5, ":intro"),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_intro_response", [
    (troop_set_slot, "$g_talk_troop", slot_troop_first_encountered, "$g_encountered_party"),
  ]],

  # dlga_companion_recruit_intro_response:companion_recruit_backstory_a
  [anyone|plyr, "companion_recruit_intro_response", [
    (troop_get_slot, ":intro_response_1", "$g_talk_troop", slot_troop_intro_response_1),
    (str_store_string, s6, ":intro_response_1"),
  ], "{s6}", "companion_recruit_backstory_a", [
  ]],

  # dlga_companion_recruit_intro_response:close_window
  [anyone|plyr, "companion_recruit_intro_response", [
    (troop_get_slot, ":intro_response_2", "$g_talk_troop", slot_troop_intro_response_2),
    (str_store_string, s7, ":intro_response_2"),
  ], "{s7}", "close_window", [
  ]],

  # dlga_companion_recruit_backstory_a:companion_recruit_backstory_b
  [anyone, "companion_recruit_backstory_a", [
    (troop_get_slot, ":backstory_a", "$g_talk_troop", slot_troop_backstory_a),
    (str_store_string, s5, ":backstory_a"),
    (str_store_string, s19, "str_here_plus_space"),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_backstory_b", [
  ]],

  # dlga_companion_recruit_backstory_b:companion_recruit_backstory_c
  [anyone, "companion_recruit_backstory_b", [
    (troop_get_slot, ":backstory_b", "$g_talk_troop", slot_troop_backstory_b),
    (str_store_string, s5, ":backstory_b"),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_backstory_c", [
  ]],

  # dlga_companion_recruit_backstory_c:companion_recruit_backstory_response
  [anyone, "companion_recruit_backstory_c", [
    (troop_get_slot, ":backstory_c", "$g_talk_troop", slot_troop_backstory_c),
    (str_store_string, s5, ":backstory_c"),
  ], "{s5}", "companion_recruit_backstory_response", [
  ]],

  # dlga_companion_recruit_backstory_response:companion_recruit_signup
  [anyone|plyr, "companion_recruit_backstory_response", [
    (troop_get_slot, ":backstory_response_1", "$g_talk_troop", slot_troop_backstory_response_1),
    (str_store_string, s6, ":backstory_response_1"),
  ], "{s6}", "companion_recruit_signup", [
  ]],

  # dlga_companion_recruit_backstory_response:close_window
  [anyone|plyr, "companion_recruit_backstory_response", [
    (troop_get_slot, ":backstory_response_2", "$g_talk_troop", slot_troop_backstory_response_2),
    (str_store_string, s7, ":backstory_response_2"),
  ], "{s7}", "close_window", [
  ]],

  # dlga_companion_recruit_signup:companion_recruit_signup_b
  [anyone, "companion_recruit_signup", [
    (troop_get_slot, ":signup", "$g_talk_troop", slot_troop_signup),
    (str_store_string, s5, ":signup"),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_signup_b", [
  ]],

  # dlga_companion_recruit_signup_b:companion_recruit_signup_response
  [anyone, "companion_recruit_signup_b", [
    (troop_get_slot, ":signup", "$g_talk_troop", slot_troop_signup_2),
    (troop_get_slot, reg3, "$g_talk_troop", slot_troop_payment_request),
    (str_store_string, s5, ":signup"),
    (str_store_party_name, s20, "$g_encountered_party"),
  ], "{s5}", "companion_recruit_signup_response", [
  ]],

  # dlga_companion_recruit_signup_response:close_window
  [anyone|plyr, "companion_recruit_signup_response", [
    (neg|hero_can_join, p_main_party),
  ], "Unfortunately, I can't take on any more hands in my party right now.", "close_window", [
  ]],

  # dlga_companion_recruit_signup_response:companion_recruit_payment
  [anyone|plyr, "companion_recruit_signup_response", [
    (hero_can_join, p_main_party),
    (troop_get_slot, ":signup_response_1", "$g_talk_troop", slot_troop_signup_response_1),
    (str_store_string, s6, ":signup_response_1"),
  ], "{s6}", "companion_recruit_payment", [
  ]],

  # dlga_companion_recruit_signup_response:close_window.1
  [anyone|plyr, "companion_recruit_signup_response", [
    (hero_can_join, p_main_party),
    (troop_get_slot, ":signup_response_2", "$g_talk_troop", slot_troop_signup_response_2),
    (str_store_string, s7, ":signup_response_2"),
  ], "{s7}", "close_window", [
  ]],
]
