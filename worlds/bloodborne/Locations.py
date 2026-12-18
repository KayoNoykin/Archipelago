#define classes for BloodborneLocationData and BloodborneLocation, then list every location in the game (fun)
from dataclasses import dataclass, field
from typing import ClassVar, cast
from enum import Enum, auto

from BaseClasses import ItemClassification, Location, Region

from .Options import BloodborneOptions, IncludeDLC
from .Items import BloodborneItemCategory, item_dictionary

@dataclass
class BloodborneLocationData:
    __location_id: ClassVar[int] = 1
    """The next location ID to use when creating location data."""
    
    name: str
    """The name of this location according to Archipelago
    
    This needs to be unique within this world."""
    
    default_item_name: str | None
    """The name of the item that appears by default in this location
    
     If this is None, that indicates that this location is an "event" that's
     automatically considered accessed as soon as it's available.
     """
     
    ap_code: int | None = None
    """Archipelago's internal ID for this location (aka its address)"""
    
    region_value: int = 0
    """The relative value of items in this location's region.

    This is used to sort locations when placing items like the base game.
    """
    
    static: str | None = None
    """The key in the static randomizer's Slots table that corresponds to this location.

    By default, the static randomizer chooses its location based on the region and the item name.
    If the item name is unique across the whole game, it can also look it up based on that alone. If
    there are multiple instances of the same item type in the same region, it will assume its order
    (in annotations.txt) matches Archipelago's order.

    In cases where this heuristic doesn't work, such as when Archipelago's region categorization or
    item name disagrees with the static randomizer's, this field is used to provide an explicit
    association instead.
    """
    
    missable: bool = False
    """Whether this item is possible to permanently lose access to.

    This is also used for items that are *technically* possible to get at any time, but are
    prohibitively difficult without blocking off other checks (items dropped by NPCs on death
    generally fall into this category).

    Missable locations are always marked as excluded, so they will never contain
    progression or useful items.
    """
    
    dlc: bool = False
    """Whether this location is only accessible if the DLC is enabled"""
    
    