from headers.header_game_menus import *
from headers.header_parties import *
from headers.header_items import *
from headers.header_mission_templates import *
from headers.header_music import *
from headers.header_terrain_types import *

from module_constants import *

opening_menus = [

    ("start_game_0",menu_text_color(0xFF000000)|mnf_disable_all_keys,
    "Thank you for installing Calradia Overhauled!^^This mod serves as a comprehensive overhaul of the vanilla Mount and Blade: Warband experience, with new features, new content, and major changes to existing gameplay systems.^^If you would like a full list of changes this mod makes to Warband, or to offer feedback on my work, please see the Steam Workshop page.",
    "none",
    [],
    [
     ("continue",[],"Proceed to the character creation system.",
       [(jump_to_menu, "mnu_start_game_1"),
        ]
       ),
      ("go_back",[],"Return to main menu.",
       [
         (change_screen_quit),
       ]),
    ]
  ),

    ("start_game_1",menu_text_color(0xFF000000)|mnf_disable_all_keys,
        "Select your character's gender. Please note that men and women will gain the same stats from the same character choices, irrespective of gender, for balancing purposes.",
        "none",
        [],
        [
        ("start_male",[],"Male",
        [
            (troop_set_type,"trp_player", 0),
            (assign,"$character_gender",tf_male),
            (jump_to_menu,"start_character_birth"),
            ]
        ),
        ("start_female",[],"Female",
        [
            (troop_set_type, "trp_player", 1),
            (assign, "$character_gender", tf_female),
            (jump_to_menu, "start_character_birth"),
        ]
        ),
        ("go_back",[],"Go back",
        [
            (jump_to_menu,"mnu_start_game_0"),
        ]),
        ]
    ),

    (
        "start_character_birth",mnf_disable_all_keys,
        "You were born in the land of Calradia, in the territory of...",
        "none",
        [
        (str_clear,s10),
        (str_clear,s11),
        (str_clear,s12),
        (str_clear,s13),
        (str_clear,s14),
        (str_clear,s15),
        ],
        [
        ("start_swadian",[],"The Kingdom of Swadia.",[
        (assign,"$background_type",cb_noble),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_vaegir",[],"The the Kindom of Vaegirs.",[
        (assign,"$background_type",cb_guard),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_khergit",[],"The Khergit Khanate.",[
        (assign,"$background_type",cb_forester),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_nord",[],"The Kingdom of Nords.",[
        (assign,"$background_type",cb_nomad),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_rhodok",[],"The Kingdom of Rhodoks.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_sarranid",[],"The Sarranid Sultante.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),
    

        ("go_back",[],"Restart character creation.",
        [(jump_to_menu,"mnu_start_game_1"),
        ]),
        ]
    ),

    (
        "start_character_origin",mnf_disable_all_keys,
        "What was your father's profession?",
        "none",
        [
        (str_clear,s10),
        (str_clear,s11),
        (str_clear,s12),
        (str_clear,s13),
        (str_clear,s14),
        (str_clear,s15),
        ],
        [
        ("start_noble",[],"A distinguished nobleman.",[
        (assign,"$background_type",cb_noble),
        (jump_to_menu,"start_character_skills"),
        ]),

        ("start_mercenary",[],"An experienced mercenary captain.",[
        (assign,"$background_type",cb_guard),
        (jump_to_menu,"start_character_skills"),
        ]),

        ("start_warrior",[],"A veteran warrior.",[
        (assign,"$background_type",cb_forester),
        (jump_to_menu,"start_character_skills"),
        ]),

        ("start_raider",[],"A vicious raider.",[
        (assign,"$background_type",cb_nomad),
        (jump_to_menu,"start_character_skills"),
        ]),

        ("start_trader",[],"A wealthy trader.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"start_character_skills"),
        ]),

        ("start_peasant",[],"A humble peasant.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"start_character_skills"),
        ]),
    

        ("go_back",[],"Restart character creation.",
        [(jump_to_menu,"mnu_start_game_1"),
        ]),
        ]
    ),

    (
        "start_character_skills",mnf_disable_all_keys,
        "What skill did you excel in, during your childhood?",
        "none",
        [
        (str_clear,s10),
        (str_clear,s11),
        (str_clear,s12),
        (str_clear,s13),
        (str_clear,s14),
        (str_clear,s15),
        ],
        [
        ("start_melee",[],"Close quarters fighting.",[
        (assign,"$background_type",cb_noble),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_archer",[],"Archery.",[
        (assign,"$background_type",cb_guard),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_hunting",[],"Hunting and tracking game.",[
        (assign,"$background_type",cb_forester),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_intelligence",[],"Learning and studying.",[
        (assign,"$background_type",cb_nomad),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_communication",[],"Communicating with others.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),

        ("start_leadership",[],"Leading others.",[
        (assign,"$background_type",cb_thief),
        (jump_to_menu,"mnu_start_character_origin"),
        ]),
    

        ("go_back",[],"Restart character creation.",
        [(jump_to_menu,"mnu_start_game_1"),
        ]),
        ]
    ),

]