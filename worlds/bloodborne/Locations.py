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