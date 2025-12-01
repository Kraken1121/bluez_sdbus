import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaPlayer1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaPlayer1"):
    @dbus_method_async(method_name="Play", input_signature="", result_signature="", input_args_names=())
    async def play(self):
        """
        Resume playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Pause", input_signature="", result_signature="", input_args_names=())
    async def pause(self):
        """
        Pause playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Stop", input_signature="", result_signature="", input_args_names=())
    async def stop(self):
        """
        Stop playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Next", input_signature="", result_signature="", input_args_names=())
    async def next(self):
        """
        Next item.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Previous", input_signature="", result_signature="", input_args_names=())
    async def previous(self):
        """
        Previous item.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="FastForward", input_signature="", result_signature="", input_args_names=())
    async def fast_forward(self):
        """
        Fast forward playback, this action is only stopped when another method in this
        interface is called.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Rewind", input_signature="", result_signature="", input_args_names=())
    async def rewind(self):
        """
        Rewind playback, this action is only stopped when another method in this
        interface is called.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Press", input_signature="y", result_signature="", input_args_names=("avc_key",))
    async def press(self, avc_key: int):
        """
        Press a specific key to send as passthrough command.

        The key will be released automatically. Use Hold() instead if the intention is
        to hold down the key.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Hold", input_signature="y", result_signature="", input_args_names=("avc_key",))
    async def hold(self, avc_key: int):
        """
        Press and hold a specific key to send as passthrough command. It is the
        responsibility of the caller to make sure that Release() is called after calling
        this method.

        The held key will also be released when any other method in this interface is
        called.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=())
    async def release(self):
        """
        Release the previously held key invoked using Hold().

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Equalizer", property_signature="s")
    def equalizer(self) -> str:
        """
        Indicates Player Equalizer setting.

        Possible values:

        :"off":
        :"on":
        """
        raise NotImplementedError

    @equalizer.setter
    def equalizer_set(self, value: str):
        '''
        The setter method for `equalizer`. DO NOT USE IT DIRECTLY,
        use `await instance.equalizer.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Repeat", property_signature="s")
    def repeat(self) -> str:
        """
        Indicates Player Repeat setting.

        Possible values:

        :"off":
        :"singletrack":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @repeat.setter
    def repeat_set(self, value: str):
        '''
        The setter method for `repeat`. DO NOT USE IT DIRECTLY,
        use `await instance.repeat.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Shuffle", property_signature="s")
    def shuffle(self) -> str:
        """
        Indicates Player Suffle setting.

        Possible values:

        :"off":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @shuffle.setter
    def shuffle_set(self, value: str):
        '''
        The setter method for `shuffle`. DO NOT USE IT DIRECTLY,
        use `await instance.shuffle.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Scan", property_signature="s")
    def scan(self) -> str:
        """
        Indicates Player Scan setting.

        Possible values:

        :"off":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @scan.setter
    def scan_set(self, value: str):
        '''
        The setter method for `scan`. DO NOT USE IT DIRECTLY,
        use `await instance.scan.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Indicates Player Status setting.

        Possible status:

        :"playing":
        :"stopped":
        :"paused":
        :"forward-seek":
        :"reverse-seek":
        :"error":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Position", property_signature="u")
    def position(self) -> int:
        """
        Playback position in milliseconds.

        Changing the position may generate additional events that will be sent to the
        remote device. When position is 0 it means the track is starting and when it's
        greater than or equal to track's duration the track has ended.

        Note that even if duration is not available in metadata it's possible to signal
        its end by setting position to the maximum uint32 value.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Track", property_signature="a{sv}")
    def track(self) -> Dict[str, Tuple[str, Any]]:
        """
        Track metadata.

        Possible values:

        :string Title:

        	Track title name

        :string Artist:

        	Track artist name

        :string Album:

        	Track album name

        :string Genre:

        	Track genre name

        :uint32 NumberOfTracks:

        	Number of tracks in total

        :uint32 TrackNumber:

        	Track number

        :uint32 Duration:

        	Track duration in milliseconds

        :string ImgHandle: [experimental]

        	Track image handle, available and valid only during the lifetime of an
        	OBEX BIP connection to the ObexPort.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Device object path.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Player name.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Player type.

        Possible values:

        :"Audio":
        :"Video":
        :"Audio Broadcasting":
        :"Video Broadcasting":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Subtype", property_signature="s")
    def subtype(self) -> str:
        """
        Player subtype.

        Possible values:

        :"Audio Book":
        :"Podcast":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Browsable", property_signature="b")
    def browsable(self) -> bool:
        """
        If present indicates the player can be browsed using MediaFolder interface.

        Possible values:

        :True:

        	Supported and active

        :False:

        	Supported but inactive

        Note: If supported but inactive clients can enable it by using
        **org.bluez.MediaFolder(5)** interface but it might interfere in the playback of
        other players.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Searchable", property_signature="b")
    def searchable(self) -> bool:
        """
        If present indicates the player can be searched using MediaFolder interface.

        Possible values:

        :True:

        	Supported and active

        :False:

        	Supported but inactive

        Note: If supported but inactive clients can enable it by using
        **org.bluez.MediaFolder(5)** interface but it might interfere in the playback of
        other players.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Playlist", property_signature="o")
    def playlist(self) -> str:
        """
        Playlist object path.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ObexPort", property_signature="q")
    def obex_port(self) -> int:
        """
        If present indicates the player can get cover art using BIP over OBEX on this
        PSM port.
        """
        raise NotImplementedError


class MediaPlayer1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaPlayer1"):
    @dbus_method(method_name="Play", input_signature="")
    def play(self):
        """
        Resume playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Pause", input_signature="")
    def pause(self):
        """
        Pause playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Stop", input_signature="")
    def stop(self):
        """
        Stop playback.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Next", input_signature="")
    def next(self):
        """
        Next item.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Previous", input_signature="")
    def previous(self):
        """
        Previous item.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="FastForward", input_signature="")
    def fast_forward(self):
        """
        Fast forward playback, this action is only stopped when another method in this
        interface is called.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Rewind", input_signature="")
    def rewind(self):
        """
        Rewind playback, this action is only stopped when another method in this
        interface is called.

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Press", input_signature="y")
    def press(self, avc_key: int):
        """
        Press a specific key to send as passthrough command.

        The key will be released automatically. Use Hold() instead if the intention is
        to hold down the key.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Hold", input_signature="y")
    def hold(self, avc_key: int):
        """
        Press and hold a specific key to send as passthrough command. It is the
        responsibility of the caller to make sure that Release() is called after calling
        this method.

        The held key will also be released when any other method in this interface is
        called.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Release", input_signature="")
    def release(self):
        """
        Release the previously held key invoked using Hold().

        Possible Errors:

        :org.bluez.Error.NotSupported:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property(property_name="Equalizer", property_signature="s")
    def equalizer(self) -> str:
        """
        Indicates Player Equalizer setting.

        Possible values:

        :"off":
        :"on":
        """
        raise NotImplementedError

    @dbus_property(property_name="Repeat", property_signature="s")
    def repeat(self) -> str:
        """
        Indicates Player Repeat setting.

        Possible values:

        :"off":
        :"singletrack":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @dbus_property(property_name="Shuffle", property_signature="s")
    def shuffle(self) -> str:
        """
        Indicates Player Suffle setting.

        Possible values:

        :"off":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @dbus_property(property_name="Scan", property_signature="s")
    def scan(self) -> str:
        """
        Indicates Player Scan setting.

        Possible values:

        :"off":
        :"alltracks":
        :"group":
        """
        raise NotImplementedError

    @dbus_property(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Indicates Player Status setting.

        Possible status:

        :"playing":
        :"stopped":
        :"paused":
        :"forward-seek":
        :"reverse-seek":
        :"error":
        """
        raise NotImplementedError

    @dbus_property(property_name="Position", property_signature="u")
    def position(self) -> int:
        """
        Playback position in milliseconds.

        Changing the position may generate additional events that will be sent to the
        remote device. When position is 0 it means the track is starting and when it's
        greater than or equal to track's duration the track has ended.

        Note that even if duration is not available in metadata it's possible to signal
        its end by setting position to the maximum uint32 value.
        """
        raise NotImplementedError

    @dbus_property(property_name="Track", property_signature="a{sv}")
    def track(self) -> Dict[str, Tuple[str, Any]]:
        """
        Track metadata.

        Possible values:

        :string Title:

        	Track title name

        :string Artist:

        	Track artist name

        :string Album:

        	Track album name

        :string Genre:

        	Track genre name

        :uint32 NumberOfTracks:

        	Number of tracks in total

        :uint32 TrackNumber:

        	Track number

        :uint32 Duration:

        	Track duration in milliseconds

        :string ImgHandle: [experimental]

        	Track image handle, available and valid only during the lifetime of an
        	OBEX BIP connection to the ObexPort.
        """
        raise NotImplementedError

    @dbus_property(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Device object path.
        """
        raise NotImplementedError

    @dbus_property(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Player name.
        """
        raise NotImplementedError

    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Player type.

        Possible values:

        :"Audio":
        :"Video":
        :"Audio Broadcasting":
        :"Video Broadcasting":
        """
        raise NotImplementedError

    @dbus_property(property_name="Subtype", property_signature="s")
    def subtype(self) -> str:
        """
        Player subtype.

        Possible values:

        :"Audio Book":
        :"Podcast":
        """
        raise NotImplementedError

    @dbus_property(property_name="Browsable", property_signature="b")
    def browsable(self) -> bool:
        """
        If present indicates the player can be browsed using MediaFolder interface.

        Possible values:

        :True:

        	Supported and active

        :False:

        	Supported but inactive

        Note: If supported but inactive clients can enable it by using
        **org.bluez.MediaFolder(5)** interface but it might interfere in the playback of
        other players.
        """
        raise NotImplementedError

    @dbus_property(property_name="Searchable", property_signature="b")
    def searchable(self) -> bool:
        """
        If present indicates the player can be searched using MediaFolder interface.

        Possible values:

        :True:

        	Supported and active

        :False:

        	Supported but inactive

        Note: If supported but inactive clients can enable it by using
        **org.bluez.MediaFolder(5)** interface but it might interfere in the playback of
        other players.
        """
        raise NotImplementedError

    @dbus_property(property_name="Playlist", property_signature="o")
    def playlist(self) -> str:
        """
        Playlist object path.
        """
        raise NotImplementedError

    @dbus_property(property_name="ObexPort", property_signature="q")
    def obex_port(self) -> int:
        """
        If present indicates the player can get cover art using BIP over OBEX on this
        PSM port.
        """
        raise NotImplementedError


