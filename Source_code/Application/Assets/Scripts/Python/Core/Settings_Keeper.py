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
        self._settings_file_name: str = "user_settings"
        self._full_screen_flag: str = "full_screen"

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
                        self._settings_file_name
                    )
            ) is None:
                rewrite: bool = True

            else:
                for segment_name, segment_data \
                        in current_landed_file_game_settings.items():
                    if segment_name in self._game_settings.keys():
                        self._game_settings[
                            segment_name
                        ]: str | int = segment_data

        except FileExistsError:
            rewrite: bool = True

        if rewrite is True:
            self._save_settings()

    def get_voice_acting_language(self):
        """
        Used in SoundDirector.
        """
        return self._game_settings[
            VOICE_ACTING_LANGUAGE
        ]

    def get_text_language(self) -> str:
        """
        Used in StageDirector, ButtonFactory, MenuText, BaseButton
        """
        return self._game_settings[
            TEXT_LANGUAGE
        ]

    def get_general_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings[
            GENERAL_VOLUME
        ]

    def get_music_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings[
            MUSIC_VOLUME
        ]

    def get_sound_volume(self) -> int:
        """
        Used in SoundDirector.
        """
        return self._game_settings[
            SOUND_VOLUME
        ]

    def get_frames_per_second(self) -> int:
        """
        Used in GameMaster.
        """
        return self._game_settings[
            FRAMES_PER_SECOND
        ]

    def get_system_type(self) -> str:
        """
        Used in program entry point.
        """
        return self._game_settings[
            SYSTEM_TYPE
        ]

    def get_window_size(self) -> tuple[int, int]:
        """
        Used in Window facade.
        """
        return (
            self._game_settings[
                SCREEN_WIDTH
            ],
            self._game_settings[
                SCREEN_HEIGHT
            ]
        )

    def get_full_screen_status(self) -> bool:
        """
        Used in Window facade.
        """
        return (
            True
            if self._full_screen_flag in self._game_settings[
                SCREEN_TYPE
            ]
            else False
        )

    def update_settings(self):
        """
        Update game settings.
        """
        self._save_settings()

    def _save_settings(self):
        """
        Save new settings to "user_settings" file.
        """
        comment_key: str = "comment"
        fields_key: str = "fields"
        value_key: str = "value"

        self._file_output.ini_land(

            file_name=self._settings_file_name,
            data={

                RENDER_SEGMENT_NAME: {
                    comment_key: HEADER,
                    fields_key: {
                        SCREEN_WIDTH: {
                            value_key: self._game_settings[
                                SCREEN_WIDTH
                            ]
                        },
                        SCREEN_HEIGHT: {
                            value_key: self._game_settings[
                                SCREEN_HEIGHT
                            ]
                        },
                        SCREEN_TYPE: {
                            comment_key: SCREEN_TYPE_COMMENT,
                            value_key: self._game_settings[
                                SCREEN_TYPE
                            ]
                        }
                    }
                },

                SOUND_SEGMENT_NAME: {
                    comment_key: SOUND_SEGMENT_COMMENT,
                    fields_key: {
                        GENERAL_VOLUME: {
                            value_key: self._game_settings[
                                GENERAL_VOLUME
                            ]
                        },
                        SOUND_VOLUME: {
                            value_key: self._game_settings[
                                SOUND_VOLUME
                            ]
                        },
                        MUSIC_VOLUME: {
                            value_key: self._game_settings[
                                MUSIC_VOLUME
                            ]
                        }
                    }
                },

                LOCALISATION_SEGMENT_NAME: {
                    comment_key: LOCALISATION_SEGMENT_COMMENT,
                    fields_key: {
                        TEXT_LANGUAGE: {
                            value_key: self._game_settings[
                                TEXT_LANGUAGE
                            ]
                        },
                        VOICE_ACTING_LANGUAGE: {
                            value_key: self._game_settings[
                                VOICE_ACTING_LANGUAGE
                            ]
                        }
                    }
                }

            }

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
