from pygame import Surface
"""
Contains code responsible for Texture wrapper.
"""


def fill_texture(
        texture: Surface,
        red: int,
        green: int,
        blue: int
):
    """
    Fill Pygame low-level Surface object by RGB color.
    :param texture: Low-level Pygame Surface object.
    :param red: Red RGB integer value.
    :param green: Green RGB integer value.
    :param blue: Blue RGB integer value.
    """
    texture.fill(
        color=(
            red,
            green,
            blue
        )
    )


def set_texture_transparency(
        texture: Surface,
        transparency: int | None
):
    """
    Set or remove Low-level Pygame Surface object transparency.
    :param texture: Low-level Pygame Surface object.
    :param transparency: Transparency integer value or None.
    """
    texture.set_alpha(
        transparency
    )
