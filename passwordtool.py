from CommonClient import CommonContext, server_loop
import asyncio
import logging
logger = logging.getLogger("Client")

class BubbleBobblePasswordToolCtx(CommonContext):
    game = "Bubble Bobble"
    items_handling = 0b111
    want_slot_data = True
    from .client import levelcheck
    from .levels import database
    
    from kivy.uix.button import Button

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
                from kivy.uix.gridlayout import GridLayout
                from kivymd.uix.label import MDLabel

                # Create a vertical layout, children of this widget are stacked on top of each other
                levelsgui = GridLayout(cols=6)
                levellabel = MDLabel(text="Connect to a Bubble Bobble slot to start using the Password Tool.")
                levelsgui.add_widget(levellabel)

                supersgui = GridLayout(cols=6)
                superlabel = MDLabel(text="Connect to a Bubble Bobble slot with separate Super Bubble Bobble levels to use this tab.")
                supersgui.add_widget(superlabel)

                #dictionaries will be { location name : [ index i.e. level - 1, level number, disabled bool ] }
                levelsdict = {}
                supersdict = {}
                for lvl in range(len(self.database)):
                    levelnumber = lvl + 1

                    levelname = self.database[lvl].lev
                    levelsdict[levelname] = [ lvl, levelnumber, True ]

                    supername = self.database[lvl].sup
                    supersdict[supername] = [ lvl, levelnumber, True ]

                # This adds the tab to the bar, can change the name here
                self_inner.add_client_tab("Levels", levelsgui)
                self_inner.add_client_tab("Super Levels", supersgui)

                return container

        return BubbleBobblePasswordToolManager

    def compile_ids(self):
        self.ids_received = []
        for items in self.items_received:
            self.ids_received.append(int(items[0]))
        if 9 in self.ids_received:
            self.lock_supers = False

    #self.locations_checked will be locations marked complete

    def toolinit(self):
        '''
        then create the buttons for the regular levels
        check if super levels are separate and create another tab and more buttons if needed
        disable any buttons for levels that are not available yet
        Maybe change colors for any buttons that are already beaten?
        '''
        self.ui.levelsgui.clear_widgets()
        if self.multiplicationmode:
            for name, list in self.ui.levelsdict:
                self.ui.levelsgui.add_widget(self.ui.Button(text=name, on_press=self.passworddisplay(self.ids_received, list[1], False, False, True)), index=list[0])
            if self.separate_supers:
                self.ui.supersgui.clear_widgets()
                for name, list in self.ui.supersdict:
                    self.ui.supersgui.add_widget(self.ui.Button(text=name, on_press=self.passworddisplay(self.ids_received, list[1], False, False, True)), index=list[0])

    def toolupdate(self):
        '''
        Check what levels should be enabled from new items and enable them
        Change colors for any buttons for levels newly beaten
        Probably need locations_checked or checked_locations don't know which to figure this shit out
        '''
        pass

    def passworddisplay(ids: list, level: int, superlevel: bool, separate: bool, multiplication: bool):
    
        #ids is a list of item ids collected
        #level is the in-game level number relevant to the check
        #superlevel is true if the level is a super level and false for a regular level
        #separate is the player's settings about whether supers are relevant
        #multiplication is the player's setting on multiplication mode
        
        '''
        Command that will be called when clicking on a button
        Pop up a MDDialog that shows the password?
        Or find a better option than that
        Takes the EXACT SAME input as levelcheck() except purpose code
        Will call levelcheck() with purpose code 1 once I figure out wtf I'm doing
        '''
        logger.info("test test test")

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
        #if cmd != "Connected": self.toolupdate()

# Called from launch(), starts the server_loop (responsible for communicating with the AP server)
# also starts the gui
async def main():
    ctx = BubbleBobblePasswordToolCtx()
    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    ctx.run_gui()

    await ctx.ui_task()
    await ctx.exit_event.wait()
    await ctx.shutdown()

# The function called to start the client, copy-pasted from CommonClient but without the argument parsing lines
def launch():
    import colorama

    colorama.just_fix_windows_console()

    asyncio.run(main())
    colorama.deinit()
