from .Settings_Keeper import SettingsKeeper
from ..SaveLoad_system.Save_Keeper import SaveKeeper
from ..Stage_Director.Scene_Validator import SceneValidator
from ..Assets_master.Backend.Facade.Texture_master_facade import TexturesMaster
"""
Initialization part of main application layer objects.
"""


def initialization():
    """
    Prepare application to work.
    Call from GameMaster.
    """
    # Collect base game settings:
    SettingsKeeper()
    # Save and load system:
    SaveKeeper()
    # Scene Validator settings:
    SceneValidator()
    # Texture processing system:
    TexturesMaster()
