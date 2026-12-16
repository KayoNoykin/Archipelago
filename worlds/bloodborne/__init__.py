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
# from .Options import(
    
# )

# class BloodborneWeb(WebWorld):
    
class BloodborneWorld(World):
    """
    Bloodborne description here
    """
    
    game = "Bloodborne"
    