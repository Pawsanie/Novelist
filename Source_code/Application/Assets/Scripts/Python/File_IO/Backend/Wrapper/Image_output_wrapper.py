from pygame import image, Surface
"""
Contains code responsible for image output wrapper.
"""


def image_output(
        *,
        image_data: Surface,
        path: str
):
    """
    Land image data to file system.
    :param path: Absolute path to file.
    :param image_data: Pygame image data.
    """
    image.save(
        surface=image_data,
        filename=path
    )
