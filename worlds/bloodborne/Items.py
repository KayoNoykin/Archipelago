#define class for BloodborneItemData, and BloodborneItem, then create objects for every item in the game (fun)
import dataclasses
from collections.abc import Generator
from dataclasses import dataclass
from enum import IntEnum
from typing import ClassVar

from BaseClasses import Item, ItemClassification