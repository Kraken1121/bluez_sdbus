import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Thermometer1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Thermometer1"):
    @dbus_property_async(property_name="Intermediate", property_signature="b")
    def intermediate(self) -> bool:
        """
        True if the thermometer supports intermediate
        measurement notifications.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Interval", property_signature="q")
    def interval(self) -> int:
        """
        The Measurement Interval defines the time (in
        seconds) between measurements. This interval is
        not related to the intermediate measurements and
        must be defined into a valid range. Setting it
        to zero means that no periodic measurements will
        be taken.
        """
        raise NotImplementedError

    @interval.setter
    def interval_set(self, value: int):
        '''
        The setter method for `interval`. DO NOT USE IT DIRECTLY,
        use `await instance.interval.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Maximum", property_signature="q")
    def maximum(self) -> int:
        """
        Defines the maximum value allowed for the interval
        between periodic measurements.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Minimum", property_signature="q")
    def minimum(self) -> int:
        """
        Defines the minimum value allowed for the interval
        between periodic measurements.
        """
        raise NotImplementedError


class Thermometer1Interface(DbusInterfaceCommon, interface_name="org.bluez.Thermometer1"):
    @dbus_property(property_name="Intermediate", property_signature="b")
    def intermediate(self) -> bool:
        """
        True if the thermometer supports intermediate
        measurement notifications.
        """
        raise NotImplementedError

    @dbus_property(property_name="Interval", property_signature="q")
    def interval(self) -> int:
        """
        The Measurement Interval defines the time (in
        seconds) between measurements. This interval is
        not related to the intermediate measurements and
        must be defined into a valid range. Setting it
        to zero means that no periodic measurements will
        be taken.
        """
        raise NotImplementedError

    @dbus_property(property_name="Maximum", property_signature="q")
    def maximum(self) -> int:
        """
        Defines the maximum value allowed for the interval
        between periodic measurements.
        """
        raise NotImplementedError

    @dbus_property(property_name="Minimum", property_signature="q")
    def minimum(self) -> int:
        """
        Defines the minimum value allowed for the interval
        between periodic measurements.
        """
        raise NotImplementedError


