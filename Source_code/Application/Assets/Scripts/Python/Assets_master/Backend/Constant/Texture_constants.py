from copy import deepcopy
"""
Contains code responsible for Assets Master backend path constants.
"""

IMAGE_MEMORY_POOL: int = 262144000  # 250mb as default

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
