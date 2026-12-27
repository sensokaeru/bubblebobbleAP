from worlds.LauncherComponents import components, icon_paths, Component, Type, launch as launch_component

def run():
    from .passwordtool import launch
    launch_component(launch, name="Bubble Bobble Password Tool")

icon_paths["bubblebobble_icon"] = f"ap:{__name__}/icon.png"

components.append(
    Component(
        display_name="Bubble Bobble Password Tool",
        component_type=Type.CLIENT,
        func=run,
        icon="bubblebobble_icon"
    )
)
