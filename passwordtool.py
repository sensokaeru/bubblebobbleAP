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
                from kivymd.uix.label import MDLabel

                # Create a vertical layout, children of this widget are stacked on top of each other
                levelsgui = MDBoxLayout()
                levelsgui.orientation = "vertical"
                levelsgui.add_widget(MDLabel(text="Connect to a Bubble Bobble slot to start using the Password Tool"))

                # This adds the tab to the bar, can change the name here
                self_inner.add_client_tab("Levels", levelsgui)

                return container

        return BubbleBobblePasswordToolManager

    def compile_ids(self):
        self.ids_received = []
        for items in self.items_received:
            self.ids_received.append(int(items[0]))

    from kivy.uix.gridlayout import GridLayout
    from kivy.uix.button import Button

    def toolinit():
        '''
        Figure out how to change the layout from box to grid
        then create the buttons for the regular levels
        check if super levels are separate and create another tab and more buttons if needed
        disable any buttons for levels that are not available yet
        Maybe change colors for any buttons that are already beaten?
        '''
        pass

    def toolupdate():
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
        pass

    def on_package(self, cmd: str, args: dict) -> None:

        self.compile_ids(self)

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
        if cmd != "Connected": self.toolupdate()

# Called from launch(), starts the server_loop (responsible for communicating with the AP server)
# also starts the gui
async def main():
    ctx = BubbleBobblePasswordToolCtx()
    ctx.server_task = asyncio.create_task(server_loop(ctx), name="server loop")
    ctx.run_gui()

    await ctx.exit_event.wait()
    await ctx.shutdown()

# The function called to start the client, copy-pasted from CommonClient but without the argument parsing lines
def launch():
    import colorama

    colorama.just_fix_windows_console()

    asyncio.run(main())
    colorama.deinit()
