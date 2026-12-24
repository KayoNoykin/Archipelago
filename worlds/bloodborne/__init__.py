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
    MultiWorld,
    Region,
    Tutorial,
)

from worlds.AutoWorld import WebWorld, World
from worlds.generic.Rules import CollectionRule, ItemRule, add_item_rule, add_rule

# check these imports later
from .Items import (
    BloodborneItem,
    BlooborneItemCategory,
    BloodborneItemData,
    filler_item_names,
    item_descriptions,
    item_dictionary,
    item_name_groups,
)
from .Locations import (
    BloodborneLocation,
    BloodborneLocationData,
    location_descriptions,
    location_dictionary,
    location_name_groups,
    location_tables,
)
from .Options import BloodborneOptions, option_groups

class BloodborneWeb(WebWorld):
    bug_report_page = "replace with bug report page"
    theme = "dirt"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Archipelago Bloodborne Randomizer",
        "English",
        "setup_en.md",
        "setup/en",
        ["Kayo"]
    )
    
    tutorials = [setup_en]
    option_groups = option_groups
    item_descriptions = item_descriptions
    rich_text_options_doc = True
    
class BloodborneWorld(World):
    """
    Bloodborne description here
    """
    
    game = "Bloodborne"
    options: BloodborneOptions
    options_dataclass = BloodborneOptions
    web = BloodborneWeb()
    # baseid = ???
    item_name_to_id = {data.name: data.ap_code for data in item_dictionary.values() if data.ap_code is not None}
    location_name_to_id = {
        location.name: location.ap_code
        for locations in location_tables.values()
        for location in locations
        if location.ap_code is not None
    }
    location_name_groups = location_name_groups
    item_name_groups = item_name_groups
    location_descriptions = location_descriptions
    item_descriptions = item_descriptions
    
    all_excluded_locations: set[str] = set()
    
    def __init__(self, multiworld: MultiWorld, player: int):
        super().__init__(multiworld, player)
        self.all_excluded_locations = set()
    
    def generate_early(self) -> None:
        self.created_regions = set()
        self.all_excluded_locations.update(self.options.exclude_locations.value)
        
    def create_regions(self) -> None:
        # Create Game Regions
        ## adding Iosefkas clinic for now as seperate region
        regions: dict[str, Region] = {"Menu": self.create_region("Menu", {})}
        regions.update({region_name: self.create_region(region_name, location_tables[region_name]) for region_name in [
            "Hunter's Dream",
            "Central Yharnam",
            "Old Yharnam",
            "Cathedral Ward",
            "Cathedral Ward 2" #areas accessible after receiving Hunter Chief Emblem
            "Upper Cathedral Ward",
            "Hemwick Charnel Lane",
            "Cainhurst Castle",
            "Abandoned Old Workshop",
            "Nightmare of Mensis",
            "Forbidden Woods",
            "Yahar'Gul, Unseen Village",
            "Byrgenwerth",
            "Nightmare Frontier",
            "Iosefka's Clinic",
            # Hypogean Gaol will need more complicated logic
            "Hypogean Gaol",
            "Lecture Hall - First Floor",
            "Lecture Hall - Second Floor",
        ]})
        
        # Create DLC regions only if option is selected
        if self.options.include_dlc:
            regions.update({region_name: self.create_region(region_name, location_tables[region_name]) for region_name in [
                "The Hunter's Nightmare",
                "Research Hall",
                "Fishing Hamlet",
            ]})
            
        # Connect Regions
        def create_connection(from_region: str, to_region: str):
            connection = Entrance(self.player, f"Go To {to_region}", regions[from_region])
            regions[from_region].exits.append(connection)
            connection.connect(regions[to_region])
            
        regions["Menu"].exits.append(Entrance(self.player, "New Game", regions["Menu"]))
        self.multiworld.get_entrance("New Game", self.player).connect(regions["Central Yharnam"])
        
        create_connection("Central Yharnam", "Hunter's Dream")
        create_connection("Central Yharnam", "Cathedral Ward")

        create_connection("Cathedral Ward", "Cathedral Ward 2")
        create_connection("Cathedral Ward", "Abandoned Old Workshop")
        #Check all these, may need to be changed to Cathedral Ward 2
        create_connection("Cathedral Ward", "Forbidden Woods")
        create_connection("Cathedral Ward", "Hemwick Charnel Lane")
        
        create_connection("Hemwick Charnel Lane", "Cainhurst Castle")
        
        create_connection("Forbidden Woods", "Byrgenwerth")
        create_connection("Forbidden Woods", "Iosefka's Clinic")
        
        #Other connections i am not sure yet

        create_connection("Abandoned Old Workshop", "Upper Cathedral Ward")

        create_connection("Lecture Hall - Second Floor" , "Lecture Hall - First Floor")

        # DLC Connections
        if self.options.include_dlc:
            create_connection("Cathedral Ward", "The Hunter's Nightmare")
            
            create_connection("The Hunter's Nightmare", "Research Hall")
            
            create_connection("Research Hall", "Fishing Hamlet")