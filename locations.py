from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from . import items

if TYPE_CHECKING:
    from .world import BubbleBobbleWorld

from .levels import database

levels = {}
supers = {}

for level in range(len(database)):
    levels[database[level].lev] = level + 1001
    supers[database[level].sup] = level + 2001

LOCATION_NAME_TO_ID = {}

LOCATION_NAME_TO_ID.update(levels)
LOCATION_NAME_TO_ID.update(supers)

class BubbleBobbleLocation(Location):
    game = "Bubble Bobble"

def create_all_locations(world: BubbleBobbleWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: BubbleBobbleWorld) -> None:
    bubblebobble = world.get_region("Bubble Bobble")
    bubblebobble.add_locations(levels, BubbleBobbleLocation)
    
    if world.options.separate_super_bubble_bobble_levels and world.options.lock_super_bubble_bobble_levels:
        superbubblebobble = world.get_region("Super Bubble Bobble")
        superbubblebobble.add_locations(supers, BubbleBobbleLocation)
    elif world.options.separate_super_bubble_bobble_levels:
        bubblebobble.add_locations(supers, BubbleBobbleLocation)

def create_events(world: BubbleBobbleWorld) -> None:
    bubblebobble = world.get_region("Bubble Bobble")
    bubblebobble.add_event("Boss Defeated", "Victory", location_type=BubbleBobbleLocation, item_type=items.BubbleBobbleItem)