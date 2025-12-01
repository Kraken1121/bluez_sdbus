import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class NetworkServer1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.NetworkServer1"):
    @dbus_method_async(method_name="Register", input_signature="ss", result_signature="", input_args_names=("uuid","bridge",))
    async def register(self, uuid: str, bridge: str):
        """
        Registers server for the provided UUID.

        Every new connection to this server will be added the bridge interface.

        Possible uuid values:

        :"panu", "00001115-0000-1000-8000-00805f9b34fb":

        	Personal Network User role.

        :"nap", "00001116-0000-1000-8000-00805f9b34fb":

        	Network Access Point role.

        :"gn", "00001117-0000-1000-8000-00805f9b34fb":

        	Group Network role.

        Initially no network server SDP is provided. Only after this method a SDP record
        will be available and the BNEP server will be ready for incoming connections.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Unregister", input_signature="s", result_signature="", input_args_names=("uuid",))
    async def unregister(self, uuid: str):
        """
        Unregisters the server for provided UUID which was previously registered with
        **Register()** method.

        All servers will be automatically unregistered when the calling application
        terminates.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


class NetworkServer1Interface(DbusInterfaceCommon, interface_name="org.bluez.NetworkServer1"):
    @dbus_method(method_name="Register", input_signature="ss")
    def register(self, uuid: str, bridge: str):
        """
        Registers server for the provided UUID.

        Every new connection to this server will be added the bridge interface.

        Possible uuid values:

        :"panu", "00001115-0000-1000-8000-00805f9b34fb":

        	Personal Network User role.

        :"nap", "00001116-0000-1000-8000-00805f9b34fb":

        	Network Access Point role.

        :"gn", "00001117-0000-1000-8000-00805f9b34fb":

        	Group Network role.

        Initially no network server SDP is provided. Only after this method a SDP record
        will be available and the BNEP server will be ready for incoming connections.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Unregister", input_signature="s")
    def unregister(self, uuid: str):
        """
        Unregisters the server for provided UUID which was previously registered with
        **Register()** method.

        All servers will be automatically unregistered when the calling application
        terminates.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


