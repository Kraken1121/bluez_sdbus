import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Session1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Session1"):
    @dbus_method_async(method_name="GetCapabilities", input_signature="", result_signature="s", input_args_names=())
    async def get_capabilities(self) -> str:
        """
        Get remote device capabilities.

        Possible errors:

        :org.bluez.obex.Error.NotSupported:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Source", property_signature="s")
    def source(self) -> str:
        """
        Bluetooth adapter address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Destination", property_signature="s")
    def destination(self) -> str:
        """
        Bluetooth device address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Channel", property_signature="y")
    def channel(self) -> int:
        """
        Bluetooth channel
        """
        raise NotImplementedError

    @dbus_property_async(property_name="PSM", property_signature="q")
    def psm(self) -> int:
        """
        Bluetooth L2CAP PSM
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Target", property_signature="s")
    def target(self) -> str:
        """
        Target UUID
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Root", property_signature="s")
    def root(self) -> str:
        """
        Root path
        """
        raise NotImplementedError


class Session1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Session1"):
    @dbus_method(method_name="GetCapabilities", input_signature="")
    def get_capabilities(self) -> str:
        """
        Get remote device capabilities.

        Possible errors:

        :org.bluez.obex.Error.NotSupported:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


    @dbus_property(property_name="Source", property_signature="s")
    def source(self) -> str:
        """
        Bluetooth adapter address
        """
        raise NotImplementedError

    @dbus_property(property_name="Destination", property_signature="s")
    def destination(self) -> str:
        """
        Bluetooth device address
        """
        raise NotImplementedError

    @dbus_property(property_name="Channel", property_signature="y")
    def channel(self) -> int:
        """
        Bluetooth channel
        """
        raise NotImplementedError

    @dbus_property(property_name="PSM", property_signature="q")
    def psm(self) -> int:
        """
        Bluetooth L2CAP PSM
        """
        raise NotImplementedError

    @dbus_property(property_name="Target", property_signature="s")
    def target(self) -> str:
        """
        Target UUID
        """
        raise NotImplementedError

    @dbus_property(property_name="Root", property_signature="s")
    def root(self) -> str:
        """
        Root path
        """
        raise NotImplementedError


