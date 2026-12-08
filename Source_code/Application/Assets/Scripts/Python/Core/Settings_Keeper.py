from sys import platform

from ..Fundamentals.Patterns import SingletonPattern
from ..File_IO import FileLoader, FileLander
from .Constant import (
    DEFAULT_LOCALISATION_LANGUAGE,
    DEFAULT_VOLUME,
    DEFAULT_SCREEN_WIDTH,
    DEFAULT_SCREEN_HEIGHT,
    DEFAULT_SCREEN_TYPE,
    DEFAULT_FRAMES_PER_SECOND,

    HEADER,

    RENDER_SEGMENT_NAME,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_TYPE,
    SCREEN_TYPE_COMMENT,
    FRAMES_PER_SECOND,

    SOUND_SEGMENT_COMMENT,
    SOUND_SEGMENT_NAME,
    GENERAL_VOLUME,
    MUSIC_VOLUME,
    SOUND_VOLUME,

    LOCALISATION_SEGMENT_COMMENT,
    LOCALISATION_SEGMENT_NAME,
    TEXT_LANGUAGE,
    VOICE_ACTING_LANGUAGE,

    SYSTEM_TYPE
)
"""
Contains the code responsible for the game settings.
"""


class SettingsKeeper(SingletonPattern):
    """
    Reading settings from "settings" file and keep it.
    """
    def __init__(self):
        # File I/O settings:
        self._file_loader: FileLoader = FileLoader()
        self._file_output: FileLander = FileLander()

        # Default game settings:
        self._game_settings: dict = {
            # System settings:
            SYSTEM_TYPE: self._system_type(),

            # Render settings:
            SCREEN_WIDTH: DEFAULT_SCREEN_WIDTH,
            SCREEN_HEIGHT: DEFAULT_SCREEN_HEIGHT,
            SCREEN_TYPE: DEFAULT_SCREEN_TYPE,
            FRAMES_PER_SECOND: DEFAULT_FRAMES_PER_SECOND,

            # Sounds settings:
            GENERAL_VOLUME: DEFAULT_VOLUME,
            MUSIC_VOLUME: DEFAULT_VOLUME,
            SOUND_VOLUME: DEFAULT_VOLUME,

            # Localisation settings:
            TEXT_LANGUAGE: DEFAULT_LOCALISATION_LANGUAGE,
            VOICE_ACTING_LANGUAGE: DEFAULT_LOCALISATION_LANGUAGE
        }

        # Read settings configuration file:
        rewrite: bool = False

        try:
            if (
                    current_landed_file_game_settings := self._file_loader.ini_load(
                        "user_settings"
                    )
            ) is None:
                rewrite: bool = True

            for segment_name, segment_data in current_landed_file_game_settings.items():
                ...

        except FileExistsError:
            rewrite: bool = True

        if rewrite is True:
            self._save_settings()

    def get_voice_acting_language(self):
        """
        Used in SoundDirector.
        """
        return self._game_settings["voice_acting_language"]

    def get_text_language(self) -> str:
        """
        Used in StageDirector, ButtonFactory, MenuText, BaseButton
        """
        return self._game_settings["text_language"]

    def get_general_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings["general_volume"]

    def get_music_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings["music_volume"]

    def get_sound_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings["sound_volume"]

    def get_frames_per_second(self) -> int:
        """
        Used in GameMaster.
        """
        return self._game_settings["frames_per_second"]

    def get_system_type(self) -> str:
        """
        Used in program entry point.
        """
        return self._game_settings["system_type"]

    def update_settings(self):
        """
        Update game settings.
        """
        self._save_settings()

    def _save_settings(self):
        """
        Save new settings to "user_settings" file.
        """
        with open(
                file=self._user_settings_path,
                mode='w',
                encoding='utf-8'
        ) as settings_file:

            settings_file.write(
                "# game_settings:"
            )

            for setting_name, setting_value in self._game_settings.items():

                if setting_name not in (
                        "screen_size",
                        "system_type",
                        "frames_per_second"
                ):

                    settings_file.write(
                        f"\n{setting_name}={str(setting_value)}"
                    )

                elif setting_name == "screen_size":
                    settings_file.write(
                        f"\n{setting_name}={str(setting_value[0])}x{str(setting_value[1])}"
                    )

    @staticmethod
    def _system_type() -> str:
        """
        Return String with system type.
        """
        if platform == "win32" or platform == "win64":
            return 'Windows'
        elif platform == "linux" or platform == "linux2":
            return 'linux'
        elif platform == "darwin":
            return 'Mac_OS'
