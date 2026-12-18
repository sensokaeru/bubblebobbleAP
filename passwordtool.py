from CommonClient import CommonContext, server_loop
import asyncio

class BubbleBobblePasswordToolCtx(CommonContext):
    # Needs to be the same as the bizhawk client
    game = "Bubble Bobble"

    # This means the server will send us all items
    items_handling = 0b111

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
                gui = MDBoxLayout()
                gui.orientation = "vertical"

                # Add two label widgets to the layout
                gui.add_widget(MDLabel(text="Hello World!"))
                gui.add_widget(MDLabel(text="Hello World Again!"))

                # This adds the tab to the bar, can change the name here
                self_inner.add_client_tab("Password Tool", gui)

                return container

        return BubbleBobblePasswordToolManager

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


