import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaControl1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaControl1"):
    @dbus_method_async(method_name="Play", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def play(self):
        """
        Resume playback.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Pause", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def pause(self):
        """
        Pause playback.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Stop", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def stop(self):
        """
        Stop playback.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Next", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def next(self):
        """
        Next item.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Previous", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def previous(self):
        """
        Previous item.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="VolumeUp", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def volume_up(self):
        """
        Adjust remote volume one step up
        """
        raise NotImplementedError

    @dbus_method_async(method_name="VolumeDown", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def volume_down(self):
        """
        Adjust remote volume one step down
        """
        raise NotImplementedError

    @dbus_method_async(method_name="FastForward", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def fast_forward(self):
        """
        Fast forward playback, this action is only stopped when another method in this
        interface is called.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Rewind", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusDeprecatedFlag)
    async def rewind(self):
        """
        Rewind playback, this action is only stopped when another method in this
        interface is called.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(property_name="Player", property_signature="o")
    def player(self) -> str:
        """
        Addressed Player object path.
        """
        raise NotImplementedError


class MediaControl1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaControl1"):
    @dbus_method(method_name="Play", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def play(self):
        """
        Resume playback.
        """
        raise NotImplementedError

    @dbus_method(method_name="Pause", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def pause(self):
        """
        Pause playback.
        """
        raise NotImplementedError

    @dbus_method(method_name="Stop", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def stop(self):
        """
        Stop playback.
        """
        raise NotImplementedError

    @dbus_method(method_name="Next", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def next(self):
        """
        Next item.
        """
        raise NotImplementedError

    @dbus_method(method_name="Previous", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def previous(self):
        """
        Previous item.
        """
        raise NotImplementedError

    @dbus_method(method_name="VolumeUp", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def volume_up(self):
        """
        Adjust remote volume one step up
        """
        raise NotImplementedError

    @dbus_method(method_name="VolumeDown", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def volume_down(self):
        """
        Adjust remote volume one step down
        """
        raise NotImplementedError

    @dbus_method(method_name="FastForward", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def fast_forward(self):
        """
        Fast forward playback, this action is only stopped when another method in this
        interface is called.
        """
        raise NotImplementedError

    @dbus_method(method_name="Rewind", input_signature="", flags=sdbus.DbusDeprecatedFlag)
    def rewind(self):
        """
        Rewind playback, this action is only stopped when another method in this
        interface is called.
        """
        raise NotImplementedError


    @dbus_property(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        raise NotImplementedError

    @dbus_property(property_name="Player", property_signature="o")
    def player(self) -> str:
        """
        Addressed Player object path.
        """
        raise NotImplementedError


