# Bubble Bobble for Archipelago

## Required software

- BizHawk: [BizHawk Releases from TASVideos](https://tasvideos.org/BizHawk/ReleaseHistory)
  - This has only been tested in version 2.9.1.  I do not know if other versions will work.
  - Detailed installation instructions for BizHawk can be found at the above link.
  - Windows users must run the prereq installer first, which can also be found at the above link.
  - This game works with the NesHawk core.  I do not know what other cores will or will not work.
- The built-in Archipelago BizHawk client, which can be installed [here](https://github.com/ArchipelagoMW/Archipelago/releases)
- An NES Bubble Bobble (US) ROM file

## How are levels locked in Bubble Bobble?

- If you enter a level and immediately game over, it means you do not have the appropriate progression items to unlock that level.
- By default, a Super Bubble Bobble level is the same check as a regular level.  Super Bubble Bobble levels can be made into separate checks by enabling the Separate Super Bubble Bobble option in the yaml.
- You send a check whenever you beat a level.
- Some levels require unlocking Bubble Bounce or the elemental (fire, water, lightning) bubbles in order to complete them.  Items locking those abilities are shuffled into the item pool.
- If Super Bubble Bobble levels are locked, those levels will also require an item from the item pool to unlock them.
- If Two Player Mode is locked, a few levels can potentially logically require Two Player Mode to complete them.
- Find the Drug of Thunder, Lightning Bubbles, and appropriate progression items for either Level 99 or Level B2 in order to move on to the boss fight and complete the game.

## Notes about the progression locking systems

### Password Locking System (default)
- The vanilla game gives you exactly one password per level, but in actuality, every level has several passwords that work.  Every password that works in the AP will also work in the vanilla game and vice-versa.
- You'll start with enough letters to enter at least 3 levels.
- Use the /find_level command in the client or use the Password Tool to find a valid password that you can currently use.

### Multiplication Mode
- The password locks are disabled if you turn on Multiplication Mode, but entering a level you don't have enough multiples for will cause you to game over instead.
- You start with access to Level 01 plus two more prime-numbered levels, then collect multiples to access additional levels.
- For example, to get to Level 04, you need TWO "Multipls of 2," and to go to Level 30, you need one of each of "Multiples of 2," "Multiples of 3," and "Multiples of 5."
- When in Multiplication Mode, the /find_level command and the Password Tool do NOT check whether you can actually access that level or not.  It will give you a valid password regardless, and nothing will prevent you from entering the level.  However, it will game over if you are in a level you shouldn't access yet.
- Everything else that is locked or optionally locked in the default mode is exactly the same in Multiplication Mode.

## About the Password Tool

- With the Password Tool, you no longer have to rely on Universal Tracker to play Bubble Bobble in Archipelago.
- Launch the Bubble Bobble Password Tool from the Archipelago Launcher, then connect to your seed exactly like you did before with Universal Tracker.
- If you get the "Invalid slot data" error, either your seed was generated with an old version of the apworld or you may have connected to the wrong slot.  If you get this error but have confirmed that neither of these is the case, please let me know to investigate.
- In default mode, buttons are disabled until you have a valid password for that level.
- In multiplication mode, all buttons are enabled by default.  You'll have to do math to figure out what levels you can go to.
- In either mode, buttons turn green when a level is beaten or if that location is otherwise collected/released.
- This is NOT a tracker.  It will NOT show you what is in logic.  It will only show you what levels you can get to by entering a password and which ones have been completed.

## Known issues

- Occasionally when beating Level 99, it will take you to Level A0 instead of having you fight the boss.  I don't know what is causing this, but if this is how you need to access the boss fight, I think if you close the Bizhawk client, enter password HICAB, then hit continue, it should let you just go to the boss fight.  Then reopen and reconnect the Bizhawk client.  This should let you have your boss fight, as long as you should be there in the first place.  This will be a workaround until I come up with something better.
- Bubble Bounce is locked until you find the item to unlock it, but even when it is locked, you can still bounce if you press the jump button with good timing.  You won't bounce if you're holding down the jump button to do so.  I have no idea what is causing this issue.
- There was recently an issue with powerups not being unlocked properly and with elemental bubbles popping up in the wrong level.  I think this is fixed.
- I have no idea what will happen if you disconnect the Password Tool and reconnect.
- I found a few levels that were in the wrong section in the levels database (as in, a password that was supposed to go to Super 12 actually went to Level 12).  I expect there will be more similar errors I can fix when they're found.

## Special thanks

- Thanks to Ehseezed and Rawsome for helping me get the original manual Bubble Bobble apworld working, which inspired this project.
- Biggest thanks ever to HappyHappyism and Dodobirb, the former for babying me through the very little NES ASM that I needed to understand to piece together part of this and the latter for his extensive help with building the Password Tool.
- To NewSoupVi for the very educational comments in the APQuest code.
- Also thanks to Thedragon005 for explaining how Github works, contributing code, and pointing out obvious things that I simply did not manage to figure out on my own.
- And thanks to the unbelievably patient denizens of #ap-world-dev for tolerating the extreme depths of my ignorance.
