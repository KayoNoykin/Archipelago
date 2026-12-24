#define a class for every yaml option, aswell as a BloodborneOptions class to group them all
import json
from dataclasses import dataclass
from typing import Any

from Options import (
    Choice,
    DefaultOnToggle,
    ExcludeLocations,
    OptionDict,
    OptionGroup,
    PerGameCommonOptions,
    Toggle,
    StartInventoryPool,
)

## Game Options

# class GoalOption(Choice):
    # potentially add gehrman / moon presence / orphan later
    # for now this is always gehrman
    
# class AdditonalRegionLocks(DefaultOnToggle)
# will want to implement later, need to figure that shit out though

class IncludeDLC(Toggle):
    """Whether or not to include DLC Maps randomizer
    
    This will include DLC Weapons and Armor by default
    """
    display_name = "Include DLC"

# Below options may be kept - for now have them always on
# class IncludeDLCWeapons(DefaultOnToggle):
#     """Add DLC weapons and hunters tools to the item pool
    
#     Filler items will be replaced
#     """
#     display_name = "Include DLC Weapons"
    
# class IncludeDLCArmor(DefaultOnToggle):
#     """Add DLC armor to the item pool
    
#     Filler items will be replaced
#     """
#     display_name = "Include DLC Armor"

class IncludeWeaponVariants(Toggle):
    """Add Lost and Uncanny weapon variants to the item pool
    
    Filler items will be replaced
    """
    display_name = "Include Weapon Variants"
    
## Item & Location

class BloodborneExcludeLocations(ExcludeLocations):
    """Prevent these locations from having an important item."""
    default = frozenset({"Hidden"})


class ExcludedLocationBehaviorOption(Choice):
    """How to choose items for excluded locations in Sekiro.

    - **Allow Useful:** Excluded locations can't have progression items, but they can have useful
      items.
    - **Forbid Useful:** Neither progression items nor useful items can be placed in excluded
      locations.
    - **Do Not Randomize:** Excluded locations always contain the same item as in vanilla Bloodborne.

    A "progression item" is anything that's required to unlock another location in some game. A
    "useful item" is something each game defines individually, usually items that are quite
    desirable but not strictly necessary.
    """
    display_name = "Excluded Locations Behavior"
    option_allow_useful = 1
    option_forbid_useful = 2
    option_do_not_randomize = 3
    default = 2


class MissableLocationBehaviorOption(Choice):
    """Which items can be placed in locations that can be permanently missed.

    - **Allow Useful:** Missable locations can't have progression items, but they can have useful
      items.
    - **Forbid Useful:** Neither progression items nor useful items can be placed in missable
      locations.
    - **Do Not Randomize:** Missable locations always contain the same item as in vanilla Bloodborne.

    A "progression item" is anything that's required to unlock another location in some game. A
    "useful item" is something each game defines individually, usually items that are quite
    desirable but not strictly necessary.
    """
    display_name = "Missable Locations Behavior"
    option_allow_useful = 1
    option_forbid_useful = 2
    option_do_not_randomize = 3
    default = 2
    
@dataclass
class BloodborneOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    # Game Options
    
    include_dlc: IncludeDLC
    # include_dlc_weapons: IncludeDLCWeapons
    # include_dlc_armor: IncludeDLCArmor
    include_weapon_variants: IncludeWeaponVariants
    
    # Item & Location
    exclude_locations: BloodborneExcludeLocations
    excluded_location_behavior: ExcludedLocationBehaviorOption
    missable_location_behaviour: MissableLocationBehaviorOption
    
option_groups = [
    OptionGroup("Item & Location Options", [
        BloodborneExcludeLocations,
        ExcludedLocationBehaviorOption,
        MissableLocationBehaviorOption,
    ])
]