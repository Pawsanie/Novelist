from copy import deepcopy
"""
Contains code responsible for settings file constants.
"""

# Default values:
DEFAULT_LOCALISATION_LANGUAGE: str = "eng"
DEFAULT_VOLUME: int = 100
DEFAULT_SCREEN_WIDTH: int = 1280
DEFAULT_SCREEN_HEIGHT: int = 720
DEFAULT_SCREEN_TYPE: str = "windowed"
DEFAULT_FRAMES_PER_SECOND: int = 60

# Config file settings:
HEADER: str = "Game Settings:"

# Render segment:
RENDER_SEGMENT_NAME: str = "Render"
SCREEN_WIDTH: str = "screen_width"
SCREEN_HEIGHT: str = "screen_height"
SCREEN_TYPE: str = "screen_type"
SCREEN_TYPE_COMMENT: str = "windowed|full_screen|windowed_full_screen"
FRAMES_PER_SECOND: str = "frames_per_second"

# Sound segment:
SOUND_SEGMENT_COMMENT: str = "From 0 to 100:"
SOUND_SEGMENT_NAME: str = "Sound"
GENERAL_VOLUME: str = "general_volume"
MUSIC_VOLUME: str = "music_volume"
SOUND_VOLUME: str = "sound_volume"

# Localisation segment:
LOCALISATION_SEGMENT_COMMENT: str = "Languages keys from localisation csv tables headers:"
LOCALISATION_SEGMENT_NAME: str = "Localisation"
TEXT_LANGUAGE: str = "text_language"
VOICE_ACTING_LANGUAGE: str = "voice_acting_language"

# Other:
SYSTEM_TYPE: str = "system_type"

# Protecting constants from being overwritten at runtime:
__all__: tuple[str] = (
    name
    for name in globals().copy().keys()
)


def __getattr__(name: str) -> str | int:
    """
    :param name: The Constant`s name.
    """
    if name not in __all__:
        raise AttributeError(name)

    return deepcopy(
        globals()[name]
    )
