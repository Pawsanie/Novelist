from os.path import join
from os import remove, rmdir, listdir

from ..Fundamentals.Patterns import SingletonPattern


class FileRemover(SingletonPattern):
    @staticmethod
    def delete_directory(
            path: list[str] | tuple[str, ...] | str,
            *,
            allowed_file_extensions: list[str] | tuple[str, ...] | None = None
    ) -> None | Exception:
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

        try:
            rmdir(
                real_path
            )
        except Exception as error:
            return error
