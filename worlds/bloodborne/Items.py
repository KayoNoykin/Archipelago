#define class for BloodborneItemData, and BloodborneItem, then create objects for every item in the game (fun)
import dataclasses
from dataclasses import dataclass
from enum import IntEnum
from typing import Any, cast, ClassVar, Dict, Generator, List, Optional, Set

from BaseClasses import Item, ItemClassification

# prelimnary categories, come back to this
class BloodborneItemCategory(IntEnum):
    WEAPON_UPGRADE_5 = 0
    WEAPON_UPGRADE_10 = 1
    ARMOR = 2
    TOOL = 3
    MISC = 4
    UPGRADE = 5
    HEALING = 6
    
@dataclass
class Variant(IntEnum): # maybe not needed idk
    """Standard/Uncanny/Lost Variants"""
    STANDARD = 0
    UNCANNY = 1
    LOST = 2   

class UsefulIf(IntEnum):
    """An enum that indicates when an item should be upgraded to ItemClassification.useful."""
    DEFAULT = 0
    DLC = 1
    
@dataclass
class BloodborneItemData:
    __item_id: ClassVar[int] = 100000 #maybe needs changing idk
    """The next item ID to use when creating item data."""

    name: str
    bb_code: Optional[int]
    category: BloodborneItemCategory