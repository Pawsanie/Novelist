from logging import critical

from Assets.Scripts.Python.Core.Game_Master import GameMaster
from Assets.Scripts.Python.Fundamentals.Logging import logging_config, text_for_logging
"""
Contains app shell code.
"""

if __name__ == '__main__':
    logging_config(
        log_path="log_file.txt",
        log_level=30
    )
    try:
        GameMaster()()
    except Exception as error:
        critical(
            text_for_logging(
                log_text="The program launch ended with an error!",
                log_error=error
            )
        )
        raise error
