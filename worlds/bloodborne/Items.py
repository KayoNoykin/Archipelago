#define class for BloodborneItemData, and BloodborneItem, then create objects for every item in the game (fun)
import dataclasses
from dataclasses import dataclass
from enum import IntEnum
from typing import Any, cast, ClassVar, Dict, Generator, List, Optional, Set

from BaseClasses import Item, ItemClassification

# prelimnary categories, come back to this
class BloodborneItemCategory(IntEnum):
    WEAPON_UPGRADE_5 = 0
    WEAPON_UPGRADE_10 = 1 # may be unneeded, maybe condense into just WEAPON
    ARMOR = 2
    TOOL = 3
    MISC = 4
    UNIQUE = 5
    ECHO = 6
    UPGRADE = 7
    HEALING = 8
    
# @dataclass
# class Variant(IntEnum): # maybe not needed idk
#     """Standard/Uncanny/Lost Variants"""
#     STANDARD = 0
#     UNCANNY = 1
#     LOST = 2   

# class UsefulIf(IntEnum): #also maybe not needed
#     """An enum that indicates when an item should be upgraded to ItemClassification.useful."""
#     DEFAULT = 0
#     DLC = 1
    
@dataclass
class BloodborneItemData:
    __item_id: ClassVar[int] = 100000 #maybe needs changing idk
    """The next item ID to use when creating item data."""

    name: str
    bb_code: Optional[int]
    category: BloodborneItemCategory
    
    base_bb_code:Optional[int] = None # maybe unneccessary
    """If this is an upgradeable weapon, this is the base ID of the weapon it upgrades from.
    
    Otherwise, or if the weapon isn't upgraded, this is the same as bb_code.
    """
    
    base_name: Optional[str] = None
    """The name of the individual item, if this is a multi-item group."""
    
    classification: ItemClassification = ItemClassification.filler
    """How important this item is to the game progression."""
    
    ap_code: Optional[int] = None
    """The Archipelago ID for this item."""
    
    is_dlc: bool = False
    """Whether this item is only found in The Old Hunters DLC."""
    
    count: int = 1
    """The number of copies of this item included in each drop."""
    
    inject: bool = False # re-edit description later
    """If this is set, the randomizer will try to inject this item into the game.

    This is used for items such as covenant rewards that aren't realistically reachable in a
    randomizer run, but are still fun to have available to the player. If there are more locations
    available than there are items in the item pool, these items will be used to help make up the
    difference.
    """
    
    echoes: Optional[int] = None
    """If this is a consumable item that gives blood echoes, the number of echoes it gives."""
    
    # useful_if: UsefulIf = UsefulIf.DEFAULT
    # """Whether and when this item should be marked as "useful"."""
    
    filler: bool = False
    """Whether this is a candidate for a filler item to be added to fill out extra locations."""
    
    skip: bool = False
    """Whether to omit this item from randomization and replace it with filler or unique items."""
    
    @property
    def unique(self):
        """Whether this item should be unique, appearing only once in the randomizer."""
        return self.category not in {
            BloodborneItemCategory.MISC, BloodborneItemCategory.ECHO,
            BloodborneItemCategory.UPGRADE, BloodborneItemCategory.HEALING,
        }
    
    def __post_init__(self):
        self.ap_code = self.ap_code or BloodborneItemData.__item_id
        if not self.base_name: self.base_name = self.name
        if not self.base_bb_code: self.base_bb_code = self.bb_code # maybe unneccessary
        BloodborneItemData.__item_id += 1

    def item_groups(self) -> List[str]:
        """The names of item groups this item should appear in.

        This is computed from the properties assigned to this item."""
        names = []
        if self.classification == ItemClassification.progression: names.append("Progression")
        
        names.append({
            BloodborneItemCategory.WEAPON_UPGRADE_5: "Weapons",
            BloodborneItemCategory.WEAPON_UPGRADE_10: "Weapons",
            BloodborneItemCategory.ARMOR: "Armor",
            BloodborneItemCategory.TOOL: "Tool",
            BloodborneItemCategory.MISC: "Miscellaneous",
            BloodborneItemCategory.UNIQUE: "Unique",
            BloodborneItemCategory.ECHO: "Small Souls",
            BloodborneItemCategory.UPGRADE: "Upgrade",
            BloodborneItemCategory.HEALING: "Healing",
        }[self.category])
        
        return names
    
    def counts(self, counts: list[int]) -> Generator["BloodborneItemData", None, None]:
        """Returns an iterable of copies of this item with the given counts."""
        yield self
        for count in counts:
            yield dataclasses.replace(
                self,
                ap_code = None,
                name = "{} x{}".format(self.base_name, count),
                base_name = self.base_name,
                count = count,
                filler = False, # Don't count multiple as filler be default
            )
    
class BloodborneItem(Item):
    game: str = "Bloodborne"
    data: BloodborneItemData
    
    def __init__(
            self,
            player: int,
            data: BloodborneItemData,
            classification = None):
        super().__init__(data.name, classification or data.classification, data.ap_code, player)
        self.data = data
    
    @staticmethod
    def event(name: str, player: int) -> "BloodborneItem":
        data = BloodborneItemData(name, None, BloodborneItemCategory.MISC,
                                  skip = True, classification = ItemClassification.progression)
        data.ap_code = None
        return BloodborneItem(player, data)
    
#Here is where we put all the items :)