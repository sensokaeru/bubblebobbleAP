# Bubble Bobble for Archipelago

## Required software

- BizHawk: [BizHawk Releases from TASVideos](https://tasvideos.org/BizHawk/ReleaseHistory)
  - This has only been tested in version 2.9.1.  I do not know if other versions will work.
  - Detailed installation instructions for BizHawk can be found at the above link.
  - Windows users must run the prereq installer first, which can also be found at the above link.
- The built-in Archipelago BizHawk client, which can be installed [here](https://github.com/ArchipelagoMW/Archipelago/releases)
- An NES Bubble Bobble (US) ROM file

## How is progression locked in Bubble Bobble?

- With the default progression mode, this Bubble Bobble apworld prevents you from playing a level if you don't have the letters to enter a password that goes to that level.
- By default, a Super Bubble Bobble level is the same check as a regular level.  Super Bubble Bobble levels can be made into separate checks by enabling the Separate Super Bubble Bobble option in the yaml.
- You send a check whenever you beat a level.
- Some levels require unlocking Bubble Bounce or the elemental (fire, water, lightning) bubbles in order to complete them.  Items locking those abilities are shuffled into the item pool.
- If Super Bubble Bobble levels or Two Player Mode are locked, those levels will also require items that are shuffled into the item pool to unlock them.
- If Two Player Mode is locked, a few levels can potentially logically require Two Player Mode to complete them.
- Find the Drug of Thunder, Lightning Bubbles, and the letters for a password to get to either Level 99 or Level B2 in order to move on to the boss fight and complete the game.

## Known issues

- Bubble Bounce is locked until you find the item to unlock it, but even when it is locked, you can still bounce if you press the jump button with good timing.  You won't bounce if you're holding down the jump button to do so.  I have no idea what is causing this issue.
- In my most recent test, Level 99 started giving me water bubbles when it should have been giving me fire bubbles.  I have no idea why nor even how to investigate it.  I hope it doesn't happen again.

## Notes about the progression locking systems

### Password Locking System (default)
- The vanilla game gives you exactly one password per level, but in actuality, every level has several passwords that work.  Every password that works in the AP will also work in the vanilla game.
- You'll start with enough letters to enter at least 2 levels.
- Use the /find_level command in the client to find a valid password that you can currently use.
- If you enter a level and immediately game over, that means you don't have a password you can use for that level right now.
- It is ***pretty much required*** that you use this in conjunction with Universal Tracker to know what levels you should be able to go to.

### Multiplication Mode
- The password locks are disabled if you turn on Multiplication Mode, but entering a level you don't have enough multiples for will cause you to game over instead.
- You start with access to prime-numbered levels, then collect multiples to access additional levels.
- For example, to get to Level 04, you need TWO "Multipls of 2," and to go to Level 30, you need one of each of "Multiples of 2," "Multiples of 3," and "Multiples of 5."
- When in Multiplication Mode, the /find_level command does NOT check whether you can actually access that level or not.  It will give you a valid password regardless, and nothing will prevent you from entering the level.  However, it will game over if you are in a level you shouldn't access yet.
- Everything else that is locked or optionally locked in the default mode is exactly the same in Multiplication Mode.

## Special thanks

- Thanks to Ehseezed and Rawsome for helping me get the original manual Bubble Bobble apworld working, which inspired this project.
- Biggest thanks ever to HappyHappyism for babying me through the very little NES ASM that I needed to understand to piece together part of this and for all his help with the Python code, too.
- To NewSoupVi for the very educational comments in the APQuest code.
- Also thanks to Thedragon005 for explaining how Github works, contributing code, and pointing out obvious things that I simply did not manage to figure out on my own.
- And thanks to the unbelievably patient denizens of #ap-world-dev for tolerating the extreme depths of my ignorance.
