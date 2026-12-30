from copy import deepcopy
from os.path import join
"""
Contains code responsible for Assets Master backend path constants.
"""

# Image paths:
UI_TEXTURE_COLLECTION_CONFIG: str = join(
    "Scripts", "Json", "User_Interface", "ui_sprites"
)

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
