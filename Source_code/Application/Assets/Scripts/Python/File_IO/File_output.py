from os.path import join

from ..Fundamentals.Patterns import SingletonPattern
from .Internal import ini_output_internal
from .Constant import ROOT_PATH, INI_PATH_PART, INI_FORMAT, PNG_FORMAT
from .Backend import image_output, TextureProtocol
"""
Contains code responsible for file output.
"""


class FileLander(SingletonPattern):
    """
    Responsible for file output.
    """
    @staticmethod
    def ini_land(
            *,
            file_name: str,
            data: dict
    ):
        """
        Land INI config file.
        :param file_name: File name without file format.
        :param data: New INI config for writing.
                 As exemple: {
                    "section_name": {
                        "comment": str,
                        "fields": {
                            "field_name": {
                                    "comment": str,
                                    "value": value_data
                                },
                            ...
                        }
                    },
                    ...
                }
        """
        ini_output_internal(

            data=data,
            path=f"{
                join(
                    ROOT_PATH,
                    INI_PATH_PART,
                    file_name
                )
            }.{
                INI_FORMAT
            }"

        )

    @staticmethod
    def png_land(
            *,
            path: list[str] | tuple[str, ...],
            data: TextureProtocol
    ):
        """
        Save image as png file.
        :param path: Path to save image.
        :param data: Low-level image object.
        """
        image_output(

            image_data=data,
            path=f"{
                join(
                    ROOT_PATH,
                    *path
                )
            }.{
                PNG_FORMAT
            }"

        )
