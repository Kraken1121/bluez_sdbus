import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Network1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Network1"):
    @dbus_method_async(method_name="Connect", input_signature="s", result_signature="s", input_args_names=("uuid",))
    async def connect(self, uuid: str) -> str:
        """
        Connects to the network device and return the network interface name.

        Possible uuid values:

        :"panu", "00001115-0000-1000-8000-00805f9b34fb":

        	Personal Network User role.

        :"nap", "00001116-0000-1000-8000-00805f9b34fb":

        	Network Access Point role.

        :"gn", "00001117-0000-1000-8000-00805f9b34fb":

        	Group Network role.

        The connection will be closed and network device released either upon calling
        **Disconnect()** or when the client disappears from the message bus.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Disconnect", input_signature="", result_signature="", input_args_names=())
    async def disconnect(self):
        """
        Disconnects from the network device.

        To abort a connection attempt in case of errors or timeouts in the client it is
        fine to call this method.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if the device is connected.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Interface", property_signature="s")
    def interface(self) -> str:
        """
        Indicates the network interface name when available.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        Indicates the connection role when available.
        """
        raise NotImplementedError


class Network1Interface(DbusInterfaceCommon, interface_name="org.bluez.Network1"):
    @dbus_method(method_name="Connect", input_signature="s")
    def connect(self, uuid: str) -> str:
        """
        Connects to the network device and return the network interface name.

        Possible uuid values:

        :"panu", "00001115-0000-1000-8000-00805f9b34fb":

        	Personal Network User role.

        :"nap", "00001116-0000-1000-8000-00805f9b34fb":

        	Network Access Point role.

        :"gn", "00001117-0000-1000-8000-00805f9b34fb":

        	Group Network role.

        The connection will be closed and network device released either upon calling
        **Disconnect()** or when the client disappears from the message bus.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Disconnect", input_signature="")
    def disconnect(self):
        """
        Disconnects from the network device.

        To abort a connection attempt in case of errors or timeouts in the client it is
        fine to call this method.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError


    @dbus_property(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if the device is connected.
        """
        raise NotImplementedError

    @dbus_property(property_name="Interface", property_signature="s")
    def interface(self) -> str:
        """
        Indicates the network interface name when available.
        """
        raise NotImplementedError

    @dbus_property(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        Indicates the connection role when available.
        """
        raise NotImplementedError


