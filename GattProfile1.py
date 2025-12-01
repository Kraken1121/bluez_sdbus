import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class GattProfile1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.GattProfile1"):
    """
    Local profile (GATT client) instance. By registering this type of object
    an application effectively indicates support for a specific GATT profile
    and requests automatic connections to be established to devices
    supporting it.
    """

    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=())
    async def release(self):
        """
        This method gets called when **bluetoothd(8)** unregisters the profile. The
        profile can use it to do cleanup tasks.

        There is no need to unregister the profile, because when this method gets called
        it has already been unregistered.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="UUIDs", property_signature="as")
    def uuids(self) -> List[str]:
        """
        128-bit GATT service UUIDs to auto connect.
        """
        raise NotImplementedError


class GattProfile1Interface(DbusInterfaceCommon, interface_name="org.bluez.GattProfile1"):
    """
    Local profile (GATT client) instance. By registering this type of object
    an application effectively indicates support for a specific GATT profile
    and requests automatic connections to be established to devices
    supporting it.
    """

    @dbus_method(method_name="Release", input_signature="")
    def release(self):
        """
        This method gets called when **bluetoothd(8)** unregisters the profile. The
        profile can use it to do cleanup tasks.

        There is no need to unregister the profile, because when this method gets called
        it has already been unregistered.
        """
        raise NotImplementedError


    @dbus_property(property_name="UUIDs", property_signature="as")
    def uuids(self) -> List[str]:
        """
        128-bit GATT service UUIDs to auto connect.
        """
        raise NotImplementedError


