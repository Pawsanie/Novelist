from copy import deepcopy
"""
Contains code responsible for settings file constants.
"""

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
