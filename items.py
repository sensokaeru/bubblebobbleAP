from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from . import levels

if TYPE_CHECKING:
    from .world import BubbleBobbleWorld

misc_items = {
    "Timer Trap": [ 1, ItemClassification.trap ],
    "Increase Starting Lives": [ 2, ItemClassification.useful ],
    "Bubble Bounce": [ 3, ItemClassification.progression],
    "Fire Bubbles": [ 4, ItemClassification.progression ],
    "Lightning Bubbles": [ 5, ItemClassification.progression ],
    "Water Bubbles": [ 6, ItemClassification.progression ],
    "Drug of Thunder": [ 7, ItemClassification.progression ],
    "Two Player Mode": [ 8, ItemClassification.progression ],
    "Super Bubble Bobble": [ 9, ItemClassification.progression ],
    "a popped bubble": [ 60, ItemClassification.filler ],
    "Unlock Shoes": [ 61, ItemClassification.useful ],
    "Unlock Blue Candy": [ 62, ItemClassification.useful ],
    "Unlock Green Candy": [ 63, ItemClassification.useful ],
    "Jack": [ 64, ItemClassification.useful ],
    "Fireball": [ 65, ItemClassification.useful ],
    "Jager": [ 66, ItemClassification.useful ],
    "Crown Royal": [ 67, ItemClassification.useful ],
    "Jose Cuervo": [ 68, ItemClassification.useful ],
    "Makers Mark": [ 69, ItemClassification.useful ],
    "Grey Goose": [ 70, ItemClassification.useful ],
    "Cab Sav": [ 71, ItemClassification.useful ],
}

letters = {
    "A - - - -": [ 10, ItemClassification.progression ],
    "B - - - -": [ 11, ItemClassification.progression ],
    "C - - - -": [ 12, ItemClassification.progression ],
    "D - - - -": [ 13, ItemClassification.filler ],
    "E - - - -": [ 14, ItemClassification.progression ],
    "F - - - -": [ 15, ItemClassification.progression ],
    "G - - - -": [ 16, ItemClassification.progression ],
    "H - - - -": [ 17, ItemClassification.filler ],
    "I - - - -": [ 18, ItemClassification.progression ],
    "J - - - -": [ 19, ItemClassification.progression ],
    "- A - - -": [ 20, ItemClassification.progression ],
    "- B - - -": [ 21, ItemClassification.progression ],
    "- C - - -": [ 22, ItemClassification.progression ],
    "- D - - -": [ 23, ItemClassification.progression ],
    "- E - - -": [ 24, ItemClassification.progression ],
    "- F - - -": [ 25, ItemClassification.progression ],
    "- G - - -": [ 26, ItemClassification.progression ],
    "- H - - -": [ 27, ItemClassification.progression ],
    "- I - - -": [ 28, ItemClassification.progression ],
    "- J - - -": [ 29, ItemClassification.progression ],
    "- - A - -": [ 30, ItemClassification.progression ],
    "- - B - -": [ 31, ItemClassification.progression ],
    "- - C - -": [ 32, ItemClassification.progression ],
    "- - D - -": [ 33, ItemClassification.progression ],
    "- - E - -": [ 34, ItemClassification.progression ],
    "- - F - -": [ 35, ItemClassification.progression ],
    "- - G - -": [ 36, ItemClassification.progression ],
    "- - H - -": [ 37, ItemClassification.progression ],
    "- - I - -": [ 38, ItemClassification.progression ],
    "- - J - -": [ 39, ItemClassification.progression ],
    "- - - A -": [ 40, ItemClassification.progression ],
    "- - - B -": [ 41, ItemClassification.progression ],
    "- - - C -": [ 42, ItemClassification.progression ],
    "- - - D -": [ 43, ItemClassification.progression ],
    "- - - E -": [ 44, ItemClassification.progression ],
    "- - - F -": [ 45, ItemClassification.progression ],
    "- - - G -": [ 46, ItemClassification.progression ],
    "- - - H -": [ 47, ItemClassification.progression ],
    "- - - I -": [ 48, ItemClassification.progression ],
    "- - - J -": [ 49, ItemClassification.progression ],
    "- - - - A": [ 50, ItemClassification.filler ],
    "- - - - B": [ 51, ItemClassification.progression ],
    "- - - - C": [ 52, ItemClassification.filler ],
    "- - - - D": [ 53, ItemClassification.progression ],
    "- - - - E": [ 54, ItemClassification.filler ],
    "- - - - F": [ 55, ItemClassification.filler ],
    "- - - - G": [ 56, ItemClassification.progression ],
    "- - - - H": [ 57, ItemClassification.filler ],
    "- - - - I": [ 58, ItemClassification.progression ],
    "- - - - J": [ 59, ItemClassification.progression ],
}

multiples = {
    "Multiples of 1": [ 81, ItemClassification.progression ],
    "Multiples of 2": [ 82, ItemClassification.progression ],
    "Multiples of 3": [ 83, ItemClassification.progression ],
    "Multiples of 5": [ 85, ItemClassification.progression ],
    "Multiples of 7": [ 87, ItemClassification.progression ],
    "Multiples of 11": [ 91, ItemClassification.progression ],
    "Multiples of 13": [ 93, ItemClassification.progression ],
    "Multiples of 17": [ 97, ItemClassification.progression ],
    "Multiples of 19": [ 99, ItemClassification.progression ],
    "Multiples of 23": [ 103, ItemClassification.progression ],
    "Multiples of 29": [ 109, ItemClassification.progression ],
    "Multiples of 31": [ 111, ItemClassification.progression ],
    "Multiples of 37": [ 117, ItemClassification.progression ],
    "Multiples of 41": [ 121, ItemClassification.progression ],
    "Multiples of 43": [ 123, ItemClassification.progression ],
    "Multiples of 47": [ 127, ItemClassification.progression ],
    "Multiples of 53": [ 133, ItemClassification.progression ],
    "Multiples of 59": [ 139, ItemClassification.progression ],
    "Multiples of 61": [ 141, ItemClassification.progression ],
    "Multiples of 67": [ 147, ItemClassification.progression ],
    "Multiples of 71": [ 151, ItemClassification.progression ],
    "Multiples of 73": [ 153, ItemClassification.progression ],
    "Multiples of 79": [ 159, ItemClassification.progression ],
    "Multiples of 83": [ 163, ItemClassification.progression ],
    "Multiples of 89": [ 169, ItemClassification.progression ],
    "Multiples of 97": [ 177, ItemClassification.progression ],
    "Multiples of 101": [ 181, ItemClassification.progression ],
    "Multiples of 103": [ 183, ItemClassification.progression ],
    "Multiples of 107": [ 187, ItemClassification.progression ],
    "Multiples of 109": [ 189, ItemClassification.progression ],
}

ITEM_NAME_TO_ID = {}
DEFAULT_ITEM_CLASSIFICATIONS = {}
for item in misc_items:
    ITEM_NAME_TO_ID[item] = misc_items[item][0]
    DEFAULT_ITEM_CLASSIFICATIONS[item] = misc_items[item][1]
for item in letters:
    ITEM_NAME_TO_ID[item] = letters[item][0]
    DEFAULT_ITEM_CLASSIFICATIONS[item] = letters[item][1]
for item in multiples:
    ITEM_NAME_TO_ID[item] = multiples[item][0]
    DEFAULT_ITEM_CLASSIFICATIONS[item] = multiples[item][1]

class BubbleBobbleItem(Item):
    game = "Bubble Bobble"

def get_random_filler_item_name(world: BubbleBobbleWorld) -> str:
    total_filler_weight = world.options.increase_starting_lives_weight + world.options.timer_trap_weight + world.options.filler_weight
    if total_filler_weight == 0: return "a popped bubble"
    else:
        random_filler = world.random.randint(0,total_filler_weight)
        if random_filler < world.options.increase_starting_lives_weight: return "Increase Starting Lives"
        elif random_filler < world.options.increase_starting_lives_weight + world.options.timer_trap_weight: return "Timer Trap"
        else: return "a popped bubble"

def create_item_with_correct_classification(world: BubbleBobbleWorld, name: str) -> BubbleBobbleItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return BubbleBobbleItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: BubbleBobbleWorld) -> None:
    itempool: list[Item] = [
        world.create_item("Bubble Bounce"),
        world.create_item("Fire Bubbles"),
        world.create_item("Lightning Bubbles"),
        world.create_item("Water Bubbles"),
        world.create_item("Drug of Thunder"),
        world.create_item("Unlock Shoes"),
        world.create_item("Unlock Blue Candy"),
        world.create_item("Unlock Green Candy"),
    ]

    if not world.options.multiplicationmode:
        for item in letters:
            itempool.append(world.create_item(item))

    else:
        for item in multiples:
            itempool.append(world.create_item(item))
            if item == "Multiples of 2":
                for i in range(5): itempool.append(world.create_item(item))
            if item == "Multiples of 3":
                for i in range(3): itempool.append(world.create_item(item))
            if item == "Multiples of 5": itempool.append(world.create_item(item))
            if item == "Multiples of 7": itempool.append(world.create_item(item))

    def generatestartinglevels():

        if not world.options.multiplicationmode:
            first_starting_level = world.random.randrange(len(levels.database))

            while levels.database[first_starting_level].req > 0 or first_starting_level == (len(levels.database) - 1):
                first_starting_level = world.random.randrange(len(levels.database))

            second_starting_level = world.random.randrange(len(levels.database))

            while levels.database[second_starting_level].req > 0 or second_starting_level == first_starting_level or second_starting_level == (len(levels.database) - 1):
                second_starting_level = world.random.randrange(len(levels.database))

            third_starting_level = world.random.randrange(len(levels.database))

            while levels.database[third_starting_level].req > 0 or third_starting_level == first_starting_level or third_starting_level == second_starting_level or third_starting_level == (len(levels.database) - 1):
                third_starting_level = world.random.randrange(len(levels.database))

            first_starting_password = levels.database[first_starting_level].passwords[world.random.randrange(len(levels.database[first_starting_level].passwords))]
            second_starting_password = levels.database[second_starting_level].passwords[world.random.randrange(len(levels.database[second_starting_level].passwords))]
            third_starting_password = levels.database[third_starting_level].passwords[world.random.randrange(len(levels.database[third_starting_level].passwords))]

            starting_items = first_starting_password
            for x in second_starting_password:
                if x not in starting_items: starting_items.append(x)
            for x in third_starting_password:
                if x not in starting_items: starting_items.append(x)

            #if len(starting_items) > 11 and not world.options.lock_super_bubble_bobble_levels: return generatestartinglevels()
            #elif (len(starting_items) < 11 or len(starting_items) > 13) and world.options.lock_super_bubble_bobble_levels: return generatestartinglevels()
            if (len(starting_items) < 12 or len(starting_items) > 13) and world.options.lock_super_bubble_bobble_levels: return generatestartinglevels()
            else: return starting_items
        else: 
            allowed_starts = [ "Multiples of 5", "Multiples of 13", "Multiples of 17", "Multiples of 19", "Multiples of 23", "Multiples of 29", "Multiples of 31", "Multiples of 37", "Multiples of 41", "Multiples of 47", "Multiples of 53", "Multiples of 59", "Multiples of 61", "Multiples of 67", "Multiples of 101", "Multiples of 103", "Multiples of 107", "Multiples of 109" ]
            starting_items = [ "Multiples of 1" ]
            first_starting_level = world.random.randrange(len(allowed_starts))
            second_starting_level = world.random.randrange(len(allowed_starts))
            while first_starting_level == second_starting_level: second_starting_level = world.random.randrange(len(allowed_starts))
            starting_items.append(allowed_starts[first_starting_level])
            starting_items.append(allowed_starts[second_starting_level])
            return starting_items

    for x in generatestartinglevels():
        itempool.remove(world.create_item(x))
        world.push_precollected(world.create_item(x))

    if world.options.lock_super_bubble_bobble_levels:
        itempool.append(world.create_item("Super Bubble Bobble"))
    if world.options.lock_two_player_mode:
        itempool.append(world.create_item("Two Player Mode"))
    if world.options.bossnerfs > 0:
        nerfs = ( "Jack", "Fireball", "Jager", "Crown Royal", "Jose Cuervo", "Makers Mark", "Grey Goose", "Cab Sav" )
        for item in range(world.options.bossnerfs):
            itempool.append(world.create_item(nerfs[world.random.randrange(len(nerfs))]))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    world.multiworld.itempool += itempool
