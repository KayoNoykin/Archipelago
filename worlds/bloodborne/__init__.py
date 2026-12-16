# world/bloodborne/__init__.py
import json
import random
from collections.abc import Callable
from logging import warning
from typing import Any, Dict, List, Optional, Set, TextIO, Union, cast

from BaseClasses import (
    CollectionState,
    Entrance,
    ItemClassification,
    Location,
    LocationProgressType,
    Multiworld,
    Region,
    Tutorial,
)

from worlds.AutoWorld import WebWorld, World
from worlds.generic.Rules import CollectionRule, ItemRule, add_item_rule, add_rule

# from .Items import (
    
# )
# from .Locations import (
    
# )
from .Options import BloodborneOptions, option_groups

# class BloodborneWeb(WebWorld):
    
class BloodborneWorld(World):
    """
    Bloodborne description here
    """
    
    game = "Bloodborne"
    options: BloodborneOptions
    options_dataclass = BloodborneOptions
    web = BloodborneWeb()
    # baseid = ???
    # item_name_to_id = {data.name: data.ap_code for data in item_dictionary.values() if data.ap_code is not None}
    # location_name_to_id = {}
    # location_name_groups = location_name_groups
    # item_name_groups = item_name_groups
    # location_descriptions = location_descriptions
    # item_descriptions = item_descriptions
    
    all_excluded_locations: set[str] = set()
    
    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)
        self.all_excluded_locations = set()