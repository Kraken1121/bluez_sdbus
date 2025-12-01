import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class BatteryProvider1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.BatteryProvider1"):
    @dbus_property_async(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        The object path of the device that has this battery.
        """
        raise NotImplementedError


class BatteryProvider1Interface(DbusInterfaceCommon, interface_name="org.bluez.BatteryProvider1"):
    @dbus_property(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        The object path of the device that has this battery.
        """
        raise NotImplementedError


