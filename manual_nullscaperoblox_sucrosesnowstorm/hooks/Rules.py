from typing import Optional
from worlds.AutoWorld import World
from ..Helpers import get_option_value, clamp, get_items_with_value, is_option_enabled 
from BaseClasses import MultiWorld, CollectionState

import re

# Sometimes you have a requirement that is just too messy or repetitive to write out with boolean logic.
# Define a function here, and you can use it in a requires string with {function_name()}.
def overfishedAnywhere(world: World, state: CollectionState, player: int):
    """Has the player collected all fish from any fishing log?"""
    for cat, items in world.item_name_groups:
        if cat.endswith("Fishing Log") and state.has_all(items, player):
            return True
    return False

# You can also pass an argument to your function, like {function_name(15)}
# Note that all arguments are strings, so you'll need to convert them to ints if you want to do math.
def anyClassLevel(state: CollectionState, player: int, level: str):
    """Has the player reached the given level in any class?"""
    for item in ["Figher Level", "Black Belt Level", "Thief Level", "Red Mage Level", "White Mage Level", "Black Mage Level"]:
        if state.count(item, player) >= int(level):
            return True
    return False



def blossomFragmentReq(world: World, state: CollectionState, player: int):
    """Has the player reached the required number of Blossom Fragments"""
    required_fragments = get_option_value(world.multiworld, player, "blossom_fragments_required")
    return state.has("FRAGMENT OF BLOSSOM", player, required_fragments)

def canFightCelestial(world: World, state: CollectionState, player: int):
    """Can the player access the Celestial fight"""
    frag = is_option_enabled(world.multiworld, player, "celestial_practice_requires_FRAGMENTs")
    ungate = is_option_enabled(world.multiworld, player, "celestial_practice_requires_ungates")
    root = is_option_enabled(world.multiworld, player, "celestial_practice_requires_roots")
    if frag:
        check1 = blossomFragmentReq(world, state, player)
    if ungate:
        check2 = state.has("Progressive Ungate Levels", player, 4)
    if root:
        check3 = rootsReq(world, state, player)

    return True if (not frag or check1) and (not ungate or check2) and (not root or check3) else False

def rootsReq(world: World, state: CollectionState, player: int):
    """Does the player have the roots option enabled? If so, do they have a valid class unlock and roots pair?"""

    #If the setting is on, roots are not neeeded to goal, disable the logic for them.
    if not is_option_enabled(world.multiworld, player, "randomize_roots"):
        return True
    
    class_to_root = {
            "Diver Class": "ROOTS IN VERSATILITY",
            "Charger Class": "ROOTS IN PERSISTENCE",
            "Grappler Class": "ROOTS IN TRUST",
            "Spirit Class": "ROOTS IN SELF-AWARENESS",
            "Glider Class": "ROOTS IN BRAVERY",
            "Wanted Class": "ROOTS IN DEFIANCE",
            "Prisoner Class": "ROOTS IN CERTAINTY"
        }
    #Check if the player has any of the class items and their corresponding root items
    for class_item, root_item in class_to_root.items():
        if state.has(class_item, player) and state.has(root_item, player):
            return True

    return False

def hasCasual(world: World, state: CollectionState, player: int):
    """Checks if the player can access casual difficulty."""
    if is_option_enabled(world.multiworld, player, "randomize_lower_difficulty"):
        if state.has("Progressive Lower Difficulty", player, 2):
            return True
        return False
    return True

def hasUpgrade(world: World, state: CollectionState, player: int, upgrade_name: str):
    """Checks if the player has a specific upgrade item."""

    upgrade_map = {
        "Paycheck": ("Seed of Potential", 1),
        "Business License": ("Seed of Potential", 2),
        "Medal": ("Seed of Potential", 3),
        "Fanny Pack": ("Seed of Potential", 4),
        "Health Insurance": ("Seed of Potential", 5),
        "Altar Boons": ("Seed of Potential", 6),
        "Gift Magnet": ("Seed of Potential", 7),
        "Aggro Magnet": ("Seed of Potential", 8),
        "Debuff Magnet": ("Seed of Potential", 8),
        "Gift Idol": ("Seed of Potential", 9),

        "Double Jump": ("Seed of Control", 1),
        "Grace Wings": ("Seed of Control", 2),
        "Pocket Bell": ("Seed of Control", 3),
        "Ice Skates": ("Seed of Control", 4),
        "Matrix Tetrahedron": ("Seed of Control", 5),
        "Jet Boosters": ("Seed of Control", 6),
        "Quixotic Wing": ("Seed of Control", 7),

        "Adrenaline": ("Seed of Celerity", 1),
        "Swiftness Ring": ("Seed of Celerity", 2),
        "Spring Shoes": ("Seed of Celerity", 3),
        "Advanced Gravity Coil": ("Seed of Celerity", 4),
        "Sport Shoes": ("Seed of Celerity", 5),
        "Fleeting Fate": ("Seed of Celerity", 6),
        "Transient Pennon": ("Seed of Celerity", 7),

        "Better Jump Pads": ("Seed of Nullscape", 1),
        "Grapple Points": ("Seed of Nullscape", 2),
        "Tria Orbs": ("Seed of Nullscape", 3),
        "Star Marts": ("Seed of Nullscape", 4),
        "Birthday Pony": ("Seed of Nullscape", 5),
        "More Altars": ("Seed of Nullscape", 6),
        "Larger Grapple Points": ("Seed of Nullscape", 7),
        "Soul Tracers": ("Seed of Nullscape", 8),
        "Magnified Levels": ("Seed of Nullscape", 9),

        "Helmet": ("Seed of Introspection", 1),
        "Ninja Belt": ("Seed of Introspection", 2),
        "Propeller Hat": ("Seed of Introspection", 3),
        "Shark Tail": ("Seed of Introspection", 4),
        "Miniature Hourglass": ("Seed of Introspection", 5),

        "Radar": ("Seed of Omnipotence", 1),
        "Radar Module: Enemies": ("Seed of Omnipotence", 2),
        "Radar Module: Tripmines": ("Seed of Omnipotence", 3),
        "Radar Module: Altars": ("Seed of Omnipotence", 4),
        "Radar Module: Instruments": ("Seed of Omnipotence", 5),

        "Defuse Kit": ("Seed of Immortality", 1),
        "Final Stand": ("Seed of Immortality", 2),
        "Subspacial Barrier": ("Seed of Immortality", 3),
        "Shield": ("Seed of Immortality", 4),
        "Panic Necklace": ("Seed of Immortality", 5),
        "Shadow Cloak": ("Seed of Immortality", 6),
        "Drowned Aegis": ("Seed of Immortality", 7),
    }

    seed_name, tier = upgrade_map[upgrade_name]

    return state.has(seed_name, player, tier)

#def ungateGoalReq(world: World, state: CollectionState, player: int):
#    """Changes the logic for the Ungate Levels Required based on the goal selected by the player"""
#    goal_type = world.goal[player].value
#    if goal_type == 1:  # Reach Level 10
#       return state.has("Progressive Ungate Levels", player, 1)
#   elif goal_type == 2:  # Reach Level 15
#        return state.has("Progressive Ungate Levels", player, 2)
#    elif goal_type == 3:  # Reach Level 20
#       return state.has("Progressive Ungate Levels", player, 3)
#    else:
#        return state.has("Progressive Ungate Levels", player, 4)

# You can also return a string from your function, and it will be evaluated as a requires string.
def requiresMelee():
    """Returns a requires string that checks if the player has unlocked the tank."""
    return "|Figher Level:15| or |Black Belt Level:15| or |Thief Level:15|"
