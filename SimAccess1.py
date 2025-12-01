import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class SimAccess1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.SimAccess1"):
    @dbus_method_async(method_name="Disconnect", input_signature="", result_signature="", input_args_names=())
    async def disconnect(self):
        """
        Disconnects SAP client from the server.

        Possible errors: org.bluez.Error.Failed
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if SAP client is connected to the server.
        """
        raise NotImplementedError


class SimAccess1Interface(DbusInterfaceCommon, interface_name="org.bluez.SimAccess1"):
    @dbus_method(method_name="Disconnect", input_signature="")
    def disconnect(self):
        """
        Disconnects SAP client from the server.

        Possible errors: org.bluez.Error.Failed
        """
        raise NotImplementedError


    @dbus_property(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if SAP client is connected to the server.
        """
        raise NotImplementedError


