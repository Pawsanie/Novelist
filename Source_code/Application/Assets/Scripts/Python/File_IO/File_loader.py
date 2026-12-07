from os.path import join

from ..Fundamentals.Patterns import SingletonPattern
from .Backend import (
    FontProtocol,
    TextureProtocol,
    load_font,
    load_texture,
    load_sound
)
from .Internal import (
    json_load_internal,
    csv_load_internal,
    ini_load_internal
)
from .Constant import (

    ROOT_PATH,
    INI_PATH_PART,
    FONT_PATH_PART,
    Localisation_PATH_PART,
    JSON_PATH_PART,

    JSON_FORMAT,
    CSV_FORMAT,
    INI_FORMAT,
    MPEG3_FORMAT,
    PNG_FORMAT,
    JPG_FORMAT,
    TTF_FORMAT

)
"""
Contains code responsible for assets load.
"""


class FileLoader(SingletonPattern):
    """
    Responsible for assets load.
    """
    def __init__(self):
        self.__sound_formats: dict[str, str] = {
            "Voice": MPEG3_FORMAT,
            "Music": MPEG3_FORMAT,
            "Effects": MPEG3_FORMAT
        }

        self.__image_formats: dict[str, dict[str, str | bool]] = {
            "Characters": {
                "file_format": PNG_FORMAT,
                "alpha_chanel": True
            },
            "User_Interface": {
                "file_format": PNG_FORMAT,
                "alpha_chanel": True
            },
            "Backgrounds": {
                "file_format": JPG_FORMAT,
                "alpha_chanel": False
            },
            "Saves": {
                "file_format": PNG_FORMAT,
                "alpha_chanel": False
            }
        }

    @staticmethod
    def ini_load(
            file_name: str
    ) -> dict:
        """
        Load INI config file.
        :param file_name: File name without file format.
        """
        return ini_load_internal(

            f"{ROOT_PATH}"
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
            }"

        )

    @staticmethod
    def json_load(
            path_list: list[str] | tuple[str] | None = None,
            *,
            absolute_path: str | None = None
    ) -> dict:
        """
        Load json config file.
        :param path_list: list with strings of folders names and file name without file format.
        :param absolute_path: Absolute path to file as string without file format.
        """
        return json_load_internal(

            f"{
                join(
                    *(
                        ROOT_PATH, 
                        JSON_PATH_PART
                    )
                )
            }"
            f"{join(*path_list)}"
            f".{JSON_FORMAT}"
            if type(absolute_path) is not str

            else
            f"{absolute_path}"
            f".{JSON_FORMAT}"

        )

    def csv_load(
            self,
            path: list[str] | tuple[str]
    ) -> tuple[
        list[str],
        list[list[str]]
    ]:
        """
        Load csv table file from file system.
        :param path: list with strings of folders names and file name without file format.
                     Or path to file without root path as string.
        """
        return csv_load_internal(
            f"{ROOT_PATH}"
            f"{
                join(
                    *(
                        Localisation_PATH_PART, 
                        self._convert_path(
                            path
                        )
                    )
                )
            }.{
                CSV_FORMAT
            }"
        )

    def image_load(
            self, *,
            asset_type: str,
            path: list[str] | tuple[str] | str
    ) -> TextureProtocol:
        """
        Load image from file system and return it as raw Texture for image rendering.
        :param asset_type: "Characters|User_Interface|Backgrounds|Saves"
        :param path: list with strings of folders names and file name without file format.
                     Or path to file without root path as string.
        """
        return load_texture(
            path=f"{
                    ROOT_PATH
                }{
                    join(
                        *(
                            "Images" if type(path) is not str 
                            else "", 
                            self._convert_path(
                                path
                            )
                        )
                    )
                 }.{
                    self.__image_formats[
                        asset_type
                    ][
                        'file_format'
                    ]
                 }",
            alpha_chanel=self.__image_formats[
                asset_type
            ][
                "alpha_chanel"
            ]
        )

    def sound_load(
            self, *,
            asset_type: str,
            path: list[str] | tuple[str] | str
    ) -> bytes:
        """
        Load sound from file system and return it as bytes for sound system.
        :param asset_type: "Voice|Music|Effects".
        :param path: list with strings of folders names and file name without file format.
                     Or path to file without root path as string.
        """
        return load_sound(
            path=f"{
                    ROOT_PATH
                }{
                    join(
                        *(
                            "Sounds" if type(path) is not str 
                            else "", 
                            self._convert_path(path)
                        )
                    )
                 }.{
                    self.__sound_formats[
                        asset_type
                    ]
                 }"
        )

    def font_load(
            self, *,
            path: list[str] | tuple[str] | str,
            size: int
    ) -> FontProtocol:
        """
        Load font from file system.
        :param path: Must be collection of font family and font file name, without format.
        :param size: The size at which the Font will be baked.
        """
        return load_font(
            path=f"{
                    ROOT_PATH
                }{
                    join(
                        *(
                            FONT_PATH_PART, 
                            self._convert_path(
                                path
                            )
                        )
                    )
                }.{
                    TTF_FORMAT
                }",
            size=size
        )

    @staticmethod
    def _convert_path(path: list[str] | tuple[str] | str):
        """
        Provides a file path to the contract for loading.
        :param path: String or file name strings collection.
        """
        if type(path) is str:
            return path

        return join(*path)
