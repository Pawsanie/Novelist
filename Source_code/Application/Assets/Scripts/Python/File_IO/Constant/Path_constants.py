from copy import deepcopy
from os.path import join, abspath
"""
Contains code responsible for file path constants code.
"""

ROOT_PATH: str = abspath(__file__) \
        .replace(
        join(
            *(
                'Scripts', 'Python', 'Loader', 'Constant', 'File_formats_constants.py'
            )
        ),
        ''
    )
INI_PATH_PART: str = join(
                    *(
                        "Scripts", "INI"
                    )
                )
FONT_PATH_PART: str = "Localisation"
JSON_PATH_PART: str = join(
                    *(
                        "Scripts", "Json"
                    )
                )

__all__: tuple[str] = (
    name
    for name in globals().copy().keys()
)


def __getattr__(name: str):
    """
    :param name: The Constant`s name.
    """
    if name not in __all__:
        raise AttributeError(name)

    return deepcopy(
        globals()[name]
    )
