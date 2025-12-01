import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaItem1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaItem1"):
    @dbus_method_async(method_name="Play", input_signature="", result_signature="", input_args_names=())
    async def play(self):
        """
        Play item

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="AddtoNowPlaying", input_signature="", result_signature="", input_args_names=())
    async def addto_now_playing(self):
        """
        Add item to now playing list

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Player", property_signature="o")
    def player(self) -> str:
        """
        Player object path the item belongs to
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Item displayable name
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Item type

        Possible values:

        :"video":
        :"audio":
        :"folder":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="FolderType", property_signature="s")
    def folder_type(self) -> str:
        """
        Folder type.

        Available if property Type is "Folder"

        Possible values:

        :"mixed":
        :"titles":
        :"albums":
        :"artists":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Playable", property_signature="b")
    def playable(self) -> bool:
        """
        Indicates if the item can be played

        Available if property Type is "folder"
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Metadata", property_signature="a{sv}")
    def metadata(self) -> Dict[str, Tuple[str, Any]]:
        """
        Item metadata.

        Possible values:

        :string Title:

        	Item title name

        	Available if property Type is "audio" or "video"

        :string Artist:

        	Item artist name

        	Available if property Type is "audio" or "video"

        :string Album:

        	Item album name

        	Available if property Type is "audio" or "video"

        :string Genre:

        	Item genre name

        	Available if property Type is "audio" or "video"

        :uint32 NumberOfTracks:

        	Item album number of tracks in total

        	Available if property Type is "audio" or "video"

        :uint32 Number:

        	Item album number

        	Available if property Type is "audio" or "video"

        :uint32 Duration:

        	Item duration in milliseconds

        	Available if property Type is "audio" or "video"
        """
        raise NotImplementedError


class MediaItem1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaItem1"):
    @dbus_method(method_name="Play", input_signature="")
    def play(self):
        """
        Play item

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="AddtoNowPlaying", input_signature="")
    def addto_now_playing(self):
        """
        Add item to now playing list

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property(property_name="Player", property_signature="o")
    def player(self) -> str:
        """
        Player object path the item belongs to
        """
        raise NotImplementedError

    @dbus_property(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Item displayable name
        """
        raise NotImplementedError

    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Item type

        Possible values:

        :"video":
        :"audio":
        :"folder":
        """
        raise NotImplementedError

    @dbus_property(property_name="FolderType", property_signature="s")
    def folder_type(self) -> str:
        """
        Folder type.

        Available if property Type is "Folder"

        Possible values:

        :"mixed":
        :"titles":
        :"albums":
        :"artists":
        """
        raise NotImplementedError

    @dbus_property(property_name="Playable", property_signature="b")
    def playable(self) -> bool:
        """
        Indicates if the item can be played

        Available if property Type is "folder"
        """
        raise NotImplementedError

    @dbus_property(property_name="Metadata", property_signature="a{sv}")
    def metadata(self) -> Dict[str, Tuple[str, Any]]:
        """
        Item metadata.

        Possible values:

        :string Title:

        	Item title name

        	Available if property Type is "audio" or "video"

        :string Artist:

        	Item artist name

        	Available if property Type is "audio" or "video"

        :string Album:

        	Item album name

        	Available if property Type is "audio" or "video"

        :string Genre:

        	Item genre name

        	Available if property Type is "audio" or "video"

        :uint32 NumberOfTracks:

        	Item album number of tracks in total

        	Available if property Type is "audio" or "video"

        :uint32 Number:

        	Item album number

        	Available if property Type is "audio" or "video"

        :uint32 Duration:

        	Item duration in milliseconds

        	Available if property Type is "audio" or "video"
        """
        raise NotImplementedError


