from copy import deepcopy
from os.path import join, abspath
"""
Contains code responsible for File I/O path constants.
"""

# Assets root path:
ROOT_PATH: str = abspath(__file__) \
    .replace(
        join(
            'Scripts', 'Python', 'Loader', 'Constant', 'File_formats_constants.py'
        ),
        ''
    )

# Config master paths:
INI_PATH_PART: str = join(
    "Scripts", "INI"
)
JSON_PATH_PART: str = join(
    "Scripts", "Json"
)

# Parts of assets paths:
Localisation_PATH_PART: str = "Localisation"
FONT_PATH_PART: str = "Fonts"
IMAGES_PATH_PART: str = "Images"
SOUNDS_PATH_PART: str = "Sounds"

# Protecting constants from being overwritten at runtime:
__all__: tuple[str] = (
    name
    for name in globals().copy().keys()
)


def __getattr__(name: str) -> str:
    """
    :param name: The Constant`s name.
    """
    if name not in __all__:
        raise AttributeError(name)

    return deepcopy(
        globals()[name]
    )
