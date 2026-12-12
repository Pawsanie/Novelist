from os.path import join
from os import remove, rmdir, listdir

from ..Fundamentals.Patterns import SingletonPattern
"""
Contains code responsible for OS items delete.
"""


class FileRemover(SingletonPattern):
    """
    Responsible for OS items delete.
    """
    @staticmethod
    def delete_directory(
            path: list[str] | tuple[str, ...] | str,
            *,
            allowed_file_extensions: list[str] | tuple[str, ...] | None = None
    ):
        """
        :param path: Path to directory as string or string collection
        :param allowed_file_extensions: If not specified as a default,
                                        it will be treated as a filter for permissible deletion.
        """
        real_path: str = join(path)

        for file in listdir(
                real_path
        ):
            if allowed_file_extensions is not None:
                if file.split(".")[-1] not in allowed_file_extensions:
                    continue

            try:
                remove(
                    join(
                        real_path,
                        file
                    )
                )
            except OSError:
                continue

        rmdir(
            real_path
        )
