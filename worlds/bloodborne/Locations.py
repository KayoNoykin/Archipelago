#define classes for BloodborneLocationData and BloodborneLocation, then list every location in the game (fun)
from dataclasses import dataclass, field
from typing import ClassVar, cast, Optional, Dict, List, Set
from enum import Enum, auto

from BaseClasses import ItemClassification, Location, Region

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
    
    npc: bool = False
    """Whether this item is contingent on following an NPC's quest."""
    
    prominent: bool = False
    """Whether this is one of few particularly prominent places for items to appear.

    This is a small number of locations (boss drops and progression locations)
    intended to be set as priority locations for players who don't want a lot of
    mandatory checks.

    For bosses with multiple drops, only one should be marked prominent.
    """
    
    progression: bool = False
    """Whether this location normally contains an item that blocks forward progress."""
    
    boss: bool = False
    """Whether this location is a reward for defeating a boss."""
    
    drop: bool = False
    """Whether this is an item dropped by a non-boss enemy."""
    
    hostile_npc: bool = False
    """Whether this location is dropped by a hostile NPC.
    
    In the case of bloodborne, this refers to hostile hunters.
    """
    
    wandering_madness: bool = False
    """Whether this location is dropped by a wandering wandering_madness"""
    
    shop: bool = False
    """Whether this location can appear in a shop."""
    
    conditional: bool = False
    """Whether this location is conditional on a progression item.

    This is used to track locations that won't become available until an unknown amount of time into
    the run, and as such shouldn't have "similar to the base game" items placed in them.
    """
    
    hidden: bool = False
    """Whether this location is particularly tricky to find.

    This is for players without an encyclopedic knowledge of DS3 who don't want to get stuck looking
    for an illusory wall or one random mob with a guaranteed drop.
    """
    
    @property
    def is_event(self) -> bool:
        """Whether this location represents an event rather than a specific item pickup"""
        return self.default_item_name is None
    
    def __post_init__(self):
        if not self.is_event:
            self.ap_code = self.ap_code or BloodborneLocationData.__location_id
            BloodborneLocationData.__location_id += 1
        if self.hostile_npc or self.wandering_madness: self.drop = True
        
    def location_groups(self) -> List[str]:
        """The names of location groups this location should appear in.
        
        This is computed from the properties assigned to thsi location."""
        names = []
        if self.prominent: names.append("Prominent")
        if self.progression: names.append("Progression")
        if self.boss: names.append("Boss Rewards")
        if self.hostile_npc: names.append("Hostile NPC Rewards")
        if self.npc: names.append("Friendly NPC Rewards")
        if self.wandering_madness: names.append("Wandering Madness")
        if self.hidden: names.append("Hidden")
        # POTENTIALLY? UNFINISHED PROB FINE FOR NOW
        
        default_item = item_dictionary[cast(str, self.default_item_name)]
        #VERY UNFINISHED - somewhat dependant on items.py
    
class BloodborneLocation(Location):
    game: str = "Bloodborne"
    data: BloodborneLocationData
    
    def __init__(
            self,
            player: int,
            data: BloodborneLocationData,
            parent: Optional[Region] = None,
            event: bool = False):
        super().__init__(player, data.name, None if event else data.ap_code, parent)
        self.data = data
        
#below this we list all the locations :)
location_tables: Dict[str, List[BloodborneLocationData]] = {}