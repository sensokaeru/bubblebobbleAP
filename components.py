from worlds.LauncherComponents import components, Component, Type, launch as launch_component

def run():
    from .passwordtool import launch
    launch_component(launch, name="Bubble Bobble Password Tool")

components.append(
    Component(
        display_name="Bubble Bobble Password Tool",
        component_type=Type.CLIENT,
        func=run
    )
)
