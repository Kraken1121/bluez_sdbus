import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Battery1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Battery1"):
    @dbus_property_async(property_name="Percentage", property_signature="y")
    def percentage(self) -> int:
        """
        The percentage of battery left as an unsigned 8-bit integer.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Source", property_signature="s")
    def source(self) -> str:
        """
        Describes where the battery information comes from.

        This property is informational only and may be useful for debugging purposes.

        Providers from **org.bluez.BatteryProvider(5)** may make use of this property to
        indicate where the battery report comes from (e.g. "HFP 1.7", "HID", or the
        profile UUID).
        """
        raise NotImplementedError


class Battery1Interface(DbusInterfaceCommon, interface_name="org.bluez.Battery1"):
    @dbus_property(property_name="Percentage", property_signature="y")
    def percentage(self) -> int:
        """
        The percentage of battery left as an unsigned 8-bit integer.
        """
        raise NotImplementedError

    @dbus_property(property_name="Source", property_signature="s")
    def source(self) -> str:
        """
        Describes where the battery information comes from.

        This property is informational only and may be useful for debugging purposes.

        Providers from **org.bluez.BatteryProvider(5)** may make use of this property to
        indicate where the battery report comes from (e.g. "HFP 1.7", "HID", or the
        profile UUID).
        """
        raise NotImplementedError


