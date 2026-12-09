from asyncio import sleep

from ..Fundamentals.Patterns import SingletonPattern
from ..Render import Render
from ..Core import SettingsKeeper
from ..Render.Backend import Clock, Window
from ..File_IO import FileLoader
"""
Contain game window thread code.
"""


class WindowThread(SingletonPattern):
    """
    Object responsible for window loop and image render.
    """
    def __init__(self):
        self._settings_keeper: SettingsKeeper = SettingsKeeper()
        width, height = self._settings_keeper.get_window_size()

        self._window: Window = Window(
            width=width,
            height=height,
            full_screen_status=self._settings_keeper.get_full_screen_status(),
            window_name=...,
            window_icon=FileLoader().image_load(
                asset_type=...,
                path=...
            )
        )
        self._render: Render = Render()

    async def coroutine(self):
        """
        MVC pattern Model and View parts.
        """
        main_cycle_fps_clock: Clock = Clock(
            self._settings_keeper.get_frames_per_second()
        )

        while True:
            # Build scene:
            self._state_machine()
            self._stage_director.scale()

            # Sound control:
            self._sound_director.play()

            # Build interface:
            self._gameplay_administrator.set_gameplay_type()
            self._interface_controller.scale()

            # Image render:
            self._render.image_render()

            main_cycle_fps_clock.tick()
            await sleep(0)
