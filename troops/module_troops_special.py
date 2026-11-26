from troops.module_troops_constants import *
from headers.header_troops import *
from ID_factions import *
from ID_items import *
from ID_scenes import *

special_troops = [

  # VILLAGE WALKERS
  # Kingdom of Swadia
  ["swadian_village_walker_1","Swadian Villager","Swadian Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,swadian_face_younger_1, swadian_face_older_2],

  ["swadian_village_walker_2","Swadian Villager","Swadian Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_blue_dress, itm_dress, itm_woolen_dress, itm_peasant_dress, itm_woolen_hose, itm_blue_hose, itm_wimple_a, itm_wimple_with_veil, itm_female_hood],
   def_attrib|level(2),wp(40),knows_common,swadian_woman_face_1,swadian_woman_face_2],

  # Kingdom of Rhodoks
  ["rhodok_village_walker_1","Rhodok Villager","Rhodok Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,rhodok_face_younger_1, rhodok_face_older_2],

  ["rhodok_village_walker_2","Rhodok Villager","Rhodok Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_blue_dress, itm_dress, itm_woolen_dress, itm_peasant_dress, itm_woolen_hose, itm_blue_hose, itm_wimple_a, itm_wimple_with_veil, itm_female_hood],
   def_attrib|level(2),wp(40),knows_common,woman_face_1,woman_face_2],

  # Kingdom of Vaegirs
  ["vaegir_village_walker_1","Vaegir Villager","Vaegir Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,vaegir_face_younger_1, vaegir_face_older_2],

  ["vaegir_village_walker_2","Vaegir Villager","Vaegir Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_blue_dress, itm_dress, itm_woolen_dress, itm_peasant_dress, itm_woolen_hose, itm_blue_hose, itm_wimple_a, itm_wimple_with_veil, itm_female_hood],
   def_attrib|level(2),wp(40),knows_common,woman_face_1,woman_face_2],

  # Kingdom of Nords
  ["nord_village_walker_1","Nord Villager","Nord Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,nord_face_younger_1, nord_face_older_2],

  ["nord_village_walker_2","Nord Villager","Nord Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_blue_dress, itm_dress, itm_woolen_dress, itm_peasant_dress, itm_woolen_hose, itm_blue_hose, itm_woolen_hood, itm_woolen_cap, itm_fur_hat],
   def_attrib|level(2),wp(40),knows_common,woman_face_1,woman_face_2],

  # Kingdom of Khergits
  ["khergit_village_walker_1","Khergit Villager","Khergit Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,man_face_younger_1, man_face_older_2],

  ["khergit_village_walker_2","Khergit Villager","Khergit Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_blue_dress, itm_dress, itm_woolen_dress, itm_peasant_dress, itm_woolen_hose, itm_blue_hose, itm_wimple_a, itm_wimple_with_veil, itm_female_hood],
   def_attrib|level(2),wp(40),knows_common,khergit_woman_face_1,khergit_woman_face_2],

  # Kingdom of Sarranids
  ["sarranid_village_walker_1","Sarranid Villager","Sarranid Villagers",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_short_tunic, itm_linen_tunic, itm_coarse_tunic, itm_leather_vest, itm_leather_apron, itm_shirt, itm_woolen_hose, itm_nomad_boots, itm_blue_hose, itm_hide_boots, itm_ankle_boots, itm_leather_boots, itm_fur_hat, itm_leather_cap, itm_straw_hat, itm_felt_hat],
   def_attrib|level(4),wp(60),knows_common,man_face_younger_1, man_face_older_2],

  ["sarranid_village_walker_2","Sarranid Villager","Sarranid Villagers",tf_female|tf_guarantee_boots|tf_guarantee_armor|tf_guarantee_helmet,0,0,fac_commoners,
   [itm_sarranid_common_dress, itm_sarranid_common_dress_b, itm_blue_hose, itm_sarranid_head_cloth, itm_wimple_a],
   def_attrib|level(2),wp(40),knows_common,woman_face_1,woman_face_2],


  # KINGDOM COURT VISITORS/COURTIERS
  # Kingdom of Swadia
  ["swadian_court_nobleman","Swadian Nobleman","Swadian Noblemen",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_rich_outfit, itm_nobleman_outfit],
   def_attrib|level(1),wp(50),knows_common,swadian_face_younger_1, swadian_face_older_2],

  ["swadian_court_noblewoman","Swadian Noblewoman","Swadian Noblewomen",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_woolen_hose, itm_lady_dress_ruby, itm_lady_dress_blue, itm_lady_dress_green, itm_wimple_a, itm_turret_hat_blue, itm_turret_hat_ruby, itm_turret_hat_green],
   def_attrib|level(1),wp(50),knows_common,swadian_woman_face_1,swadian_woman_face_2],

  # Kingdom of Vaegirs
  ["vaegir_court_nobleman","Vaegir Nobleman","Vaegir Noblemen",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_tabard, itm_gambeson],
   def_attrib|level(1),wp(50),knows_common,vaegir_face_younger_1, vaegir_face_older_2],

  ["vaegir_court_noblewoman","Vaegir Noblewoman","Vaegir Noblewomen",tf_female|tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_woolen_hose, itm_lady_dress_ruby, itm_lady_dress_blue, itm_lady_dress_green, itm_wimple_a, itm_wimple_with_veil],
   def_attrib|level(1),wp(50),knows_common,woman_face_1,woman_face_2],

  # Khergit Khanate
  ["khergit_court_elder","Khergit Clan Elder","Khergit Clan Elders",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_leather_armor, itm_leather_jerkin, itm_padded_leather, itm_leather_gloves],
   def_attrib|level(1),wp(50),knows_common,khergit_face_old_1, khergit_face_older_2],

  # Kingdom of Nords
  ["nord_court_skald","Nord Court Skald","Nord Court Skalds",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_blue_tunic, itm_lyre, itm_lute],
   def_attrib|level(1),wp(50),knows_common,nord_face_middle_1, nord_face_old_2],

  # Kingdom of Rhodoks
  ["rhodok_court_chieftain","Rhodok Clan Chieftain","Rhodok Clan Chieftains",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_leather_armor, itm_leather_jerkin, itm_padded_leather, itm_leather_gloves],
   def_attrib|level(1),wp(50),knows_common,rhodok_face_old_1, rhodok_face_older_2],

  # Sarranid Sultanate
  ["sarranid_court_eunuch","Sarranid Court Eunuch","Sarranid Court Eunuchs",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_rich_outfit],
   def_attrib|level(1),wp(50),knows_common,khergit_face_young_1, khergit_face_older_2],

  # Miscellaneous court visitors
  ["misc_court_wealthy_merchant","Wealthy Merchant","Wealthy Merchants",tf_guarantee_boots|tf_guarantee_armor,0,0,fac_commoners,
   [itm_leather_boots, itm_hide_boots, itm_rich_outfit, itm_nobleman_outfit],
   def_attrib|level(1),wp(50),knows_common,man_face_middle_1, man_face_old_2],

  

]