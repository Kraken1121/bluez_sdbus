import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaFolder1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaFolder1"):
    @dbus_method_async(method_name="Search", input_signature="sa{sv}", result_signature="o", input_args_names=("value","filter",))
    async def search(self, value: str, filter: Dict[str, Tuple[str, Any]]) -> str:
        """
        Return a folder object containing the search result.

        To list the items found use the folder object returned and pass to
        **ChangeFolder**.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListItems", input_signature="a{sv}", result_signature="a{oa{sv}}", input_args_names=("filter",))
    async def list_items(self, filter: Dict[str, Tuple[str, Any]]) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        Return a list of items found

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ChangeFolder", input_signature="o", result_signature="", input_args_names=("folder",))
    async def change_folder(self, folder: str):
        """
        Change current folder.

        Note: By changing folder the items of previous folder might be destroyed and
        have to be listed again, the exception is NowPlaying folder which should be
        always present while the player is active.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="NumberOfItems", property_signature="u")
    def number_of_items(self) -> int:
        """
        Number of items in the folder
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Folder name:

        Possible values:

        :"/Filesystem/...":

        	Filesystem scope

        :"/NowPlaying/...":

        	NowPlaying scope

        Note: /NowPlaying folder might not be listed if player is stopped, folders
        created by Search are virtual so once another Search is perform or the folder is
        changed using ChangeFolder it will no longer be listed.
        """
        raise NotImplementedError


class MediaFolder1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaFolder1"):
    @dbus_method(method_name="Search", input_signature="sa{sv}")
    def search(self, value: str, filter: Dict[str, Tuple[str, Any]]) -> str:
        """
        Return a folder object containing the search result.

        To list the items found use the folder object returned and pass to
        **ChangeFolder**.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ListItems", input_signature="a{sv}")
    def list_items(self, filter: Dict[str, Tuple[str, Any]]) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        Return a list of items found

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ChangeFolder", input_signature="o")
    def change_folder(self, folder: str):
        """
        Change current folder.

        Note: By changing folder the items of previous folder might be destroyed and
        have to be listed again, the exception is NowPlaying folder which should be
        always present while the player is active.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property(property_name="NumberOfItems", property_signature="u")
    def number_of_items(self) -> int:
        """
        Number of items in the folder
        """
        raise NotImplementedError

    @dbus_property(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Folder name:

        Possible values:

        :"/Filesystem/...":

        	Filesystem scope

        :"/NowPlaying/...":

        	NowPlaying scope

        Note: /NowPlaying folder might not be listed if player is stopped, folders
        created by Search are virtual so once another Search is perform or the folder is
        changed using ChangeFolder it will no longer be listed.
        """
        raise NotImplementedError


