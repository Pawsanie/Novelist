from os.path import join

from ..Fundamentals.Patterns import SingletonPattern
from .Internal import ini_output_internal
from .Constant import ROOT_PATH, INI_PATH_PART, INI_FORMAT, PNG_FORMAT
from .Backend import image_output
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

            path=f"{ROOT_PATH}"
            f"{
                join(
                    *(
                        INI_PATH_PART,
                        file_name
                    )
                )
            }"
            f".{
                INI_FORMAT
            }",
            data=data

        )

    @staticmethod
    def png_land(
            *,
            path: list[str] | tuple[str, ...],
            data: dict
    ):
        """
        Save image as png file.
        :param path: Path to
        :param data:
        """
        image_output(

            image_data=data,
            path=f"{ROOT_PATH}"
            f"{
                join(*path)
            }"
            f".{
                PNG_FORMAT
            }"

        )
