from copy import deepcopy
"""
Contains code responsible for file formats constants.
"""


# Text formats:
JSON_FORMAT: str = "json"
CSV_FORMAT: str = "csv"
INI_FORMAT: str = "ini"

# Sound formats:
MPEG3_FORMAT: str = "mp3"

# Image formats:
PNG_FORMAT: str = "png"
JPG_FORMAT: str = "jpg"
FILE_FORMAT: str = "file_format"
ALPHA_CHANEL: str = "alpha_chanel"

# Fonts formats:
TTF_FORMAT: str = "TTF"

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
