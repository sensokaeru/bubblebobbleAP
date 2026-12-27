from CommonClient import CommonContext, server_loop
import asyncio
from functools import partial
from .client import levelcheck

import logging
from Utils import init_logging
init_logging("BubbleBobblePasswordToolCtx", exception_logger="Client")
logger = logging.getLogger("Client")

class BubbleBobblePasswordToolCtx(CommonContext):
    game = "Bubble Bobble"
    items_handling = 0b111
    want_slot_data = True

    from .locations import LOCATION_NAME_TO_ID

    #Imports the levels database, then adds the button data to it
    from .levels import database
    from kivy.uix.button import Button
    for level in database:
        level.levelbutton = Button(text=level.lev)
        level.superbutton = Button(text=level.sup)

    toolactive = False

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            _ = await super().server_auth(password_requested)
        await self.get_username()
        await self.send_connect()

    def make_gui(self):
        ui = super().make_gui()

        class BubbleBobblePasswordToolManager(ui):
            # Window title
            base_title = "Bubble Bobble Password Tool"

            def build(self_inner):
                # This creates the default AP client layout
                container = super().build()

                # Mess with this stuff to change the contents of the Password Tool tab
                from kivymd.uix.boxlayout import MDBoxLayout
                from kivy.uix.gridlayout import GridLayout
                from kivymd.uix.label import MDLabel

                self_inner.levelsbox = MDBoxLayout(orientation="vertical")
                self_inner.supersbox = MDBoxLayout(orientation="vertical")
                self_inner.levelsgrid = GridLayout(cols=10, size_hint=(1, 0.9))
                self_inner.supersgrid = GridLayout(cols=10, size_hint=(1, 0.9))
                self_inner.levelslabel = MDLabel(text="Connect a Bubble Bobble seed to initialize the password tool.", font_size=30, halign="center", size_hint=(1, 0.1))
                self_inner.superslabel = MDLabel(text="Connect a Bubble Bobble seed with separate Super levels to use this tab.", font_size=30, halign="center", size_hint=(1, 0.1))

                #Adds the buttons to the grid, but disables them
                for level in self.database:
                    self_inner.levelsgrid.add_widget(level.levelbutton)
                    level.levelbutton.disabled = True
                    self_inner.supersgrid.add_widget(level.superbutton)
                    level.superbutton.disabled = True

                #adds the grids and labels to their boxes
                self_inner.levelsbox.add_widget(self_inner.levelsgrid)
                self_inner.supersbox.add_widget(self_inner.supersgrid)
                self_inner.levelsbox.add_widget(self_inner.levelslabel)
                self_inner.supersbox.add_widget(self_inner.superslabel)

                # This adds the tab to the bar, can change the name here
                self_inner.add_client_tab("Levels", self_inner.levelsbox)
                self_inner.add_client_tab("Super Levels", self_inner.supersbox)

                return container

        return BubbleBobblePasswordToolManager

    def compile_ids(self):
        self.ids_received = []
        for items in self.items_received:
            self.ids_received.append(int(items[0]))
        if 9 in self.ids_received:
            self.lock_supers = False

    #self.checked_locations will be locations marked complete

    def toolinit(self):
        '''
        This is triggered when the connect packet is received if valid slot data is received.
        It initializes the system with proper commands for the buttons and enables them as appropriate.
        '''

        self.toolactive = True
        self.responses = {}

        self.ui.levelslabel.text = "Click a button to get a password"
        if self.separate_supers: self.ui.superslabel.text = "Click a button to get a password"

        #Enable all buttons if the player is in multiplication mode.
        if self.multiplicationmode:
            for level in range(len(self.database)):
                actuallevel = level + 1
                self.database[level].levelbutton.disabled = False
                self.responses[self.database[level].lev] = partial(self.passworddisplay, self.ids_received, actuallevel, False, True, True)
                self.database[level].levelbutton.bind(on_press=self.responses[self.database[level].lev])
                if self.separate_supers:
                    self.database[level].superbutton.disabled = False
                    self.responses[self.database[level].sup] = partial(self.passworddisplay, self.ids_received, actuallevel, True, True, True)
                    self.database[level].superbutton.bind(on_press=self.responses[self.database[level].sup])

        self.toolupdate()

    def toolupdate(self):
        '''
        This is triggered anytime a packet is received as long as the tool has been initialized.
        It checka what levels should be enabled from new items, enables them, and changes colors for any buttons for levels newly beaten or collected.
        '''

        #enable buttons in default/password lock mode
        if not self.multiplicationmode:
            for level in range(len(self.database)):
                actuallevel = level + 1
                if self.database[level].levelbutton.disabled:
                    if levelcheck(self.ids_received, actuallevel, 0, False, self.separate, False):
                        self.database[level].levelbutton.disabled = False
                        self.responses[self.database[level].lev] = partial(self.passworddisplay, self.ids_received, actuallevel, False, self.separate, False)
                        self.database[level].levelbutton.bind(on_press=self.responses[self.database[level].lev])
                if self.separate_supers and not self.lock_supers and self.database[level].superbutton.disabled:
                    if levelcheck(self.ids_received, actuallevel, 0, True, self.separate, False):
                        self.database[level].superbutton.disabled = False
                        self.responses[self.database[level].sup] = partial(self.passworddisplay, self.ids_received, actuallevel, True, self.separate, False)
                        self.database[level].superbutton.bind(on_press=self.responses[self.database[level].sup])
        
        #this part changes the color of a button if its level is beaten
        for level in range(len(self.database)):
            levelid = self.LOCATION_NAME_TO_ID[self.database[level].lev]
            if levelid in self.checked_locations:
                self.database[level].levelbutton.background_color=[0,1,0,1]
            if self.separate_supers:
                levelid += 1000
                if levelid in self.checked_locations:
                    self.database[level].superbutton.background_color=[0,1,0,1]

    def passworddisplay(self, ids: list, level: int, superlevel: bool, separate: bool, multiplication: bool, _button):
        '''
        This is the command that actually displays the password when a button is clicked.
        Get the valid password using the levelcheck() function from the client code.
        Takes the EXACT SAME input as levelcheck() except purpose code.

        ids is a list of item ids collected
        level is the in-game level number relevant to the check
        superlevel is true if the level is a super level and false for a regular level
        separate is the player's settings about whether supers are relevant
        multiplication is the player's setting on multiplication mode
        '''

        passworditems = levelcheck(ids, level, 1, superlevel, separate, multiplication)
        password = []
        for x in passworditems:
            password.append(x.strip("- "))

        if level < 10: levelprefix = "0"
        elif level > 109:
            levelprefix = "B"
            level -= 110
        elif level > 99:
            levelprefix = "A"
            level -= 100
        else: levelprefix = ""

        if superlevel:
            self.ui.superslabel.text = f"Super {levelprefix}{level} : {" ".join(password)}"
        else:
            self.ui.levelslabel.text = f"Level {levelprefix}{level} : {" ".join(password)}"

    def on_package(self, cmd: str, args: dict) -> None:

        self.compile_ids()

        try:
            if cmd == "Connected":
                slotdata = args['slot_data']
                self.separate_supers = bool(slotdata['separate_super_bubble_bobble_levels'])
                self.lock_supers = bool(slotdata['lock_super_bubble_bobble_levels'])
                self.multiplicationmode = bool(slotdata['multiplicationmode'])
                self.separate = self.lock_supers | self.separate_supers
                self.toolinit()
        except:
            logger.info('Invalid slot data.  Possible causes would be this is not a Bubble Bobble slot or version mismatch.')
        if cmd != "Connected" and self.toolactive: self.toolupdate()

# Called from launch(), starts the server_loop (responsible for communicating with the AP server)
# also starts the gui
async def main():
    ctx = BubbleBobblePasswordToolCtx()
    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    ctx.run_gui()

    await ctx.ui_task
    await ctx.exit_event.wait()
    await ctx.shutdown()

# The function called to start the client, copy-pasted from CommonClient but without the argument parsing lines
def launch():
    import colorama

    colorama.just_fix_windows_console()

    asyncio.run(main())
    colorama.deinit()
