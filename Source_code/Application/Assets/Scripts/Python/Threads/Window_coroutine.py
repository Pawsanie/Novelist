from asyncio import sleep
from os.path import join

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
        # Thread settings:
        self._settings_keeper: SettingsKeeper = SettingsKeeper()
        width, height = self._settings_keeper.get_window_size()
        user_interface_flag: str = "User_Interface"

        # Window settings:
        app_name: str = "Visual Novel"

        icon_set: dict[str, str] = {
            "Windows": "win_icon",
            "Mac_OS": "mac_icon",
            "linux": "nix_icon"
        }

        # Render settings:
        self._window: Window = Window(
            width=width,
            height=height,
            full_screen_status=self._settings_keeper.get_full_screen_status(),
            window_name=app_name,
            window_icon=FileLoader().image_load(

                asset_type=user_interface_flag,
                path=join(

                    user_interface_flag,
                    "Icons",
                    icon_set[
                        self._settings_keeper.get_system_type()
                    ]

                )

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
            # self._state_machine()
            # self._stage_director.scale()
            #
            # # Sound control:
            # self._sound_director.play()
            #
            # # Build interface:
            # self._gameplay_administrator.set_gameplay_type()
            # self._interface_controller.scale()

            # Image render:
            self._render.image_render()

            main_cycle_fps_clock.tick()
            await sleep(0)
