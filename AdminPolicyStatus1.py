import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class AdminPolicyStatus1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.AdminPolicyStatus1"):
    """
    Interface AdminPolicyStatus1 provides readonly properties to indicate the
    current values of admin policy affecting the Adapter and Device objects.
    """

    @dbus_property_async(property_name="ServiceAllowList", property_signature="as")
    def service_allow_list(self) -> List[str]:
        """
        Current value of service allow list.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="IsAffectedByPolicy", property_signature="b")
    def is_affected_by_policy(self) -> bool:
        """
        Indicate if there is any auto-connect profile in this device is not allowed by
        admin policy.
        """
        raise NotImplementedError


class AdminPolicyStatus1Interface(DbusInterfaceCommon, interface_name="org.bluez.AdminPolicyStatus1"):
    """
    Interface AdminPolicyStatus1 provides readonly properties to indicate the
    current values of admin policy affecting the Adapter and Device objects.
    """

    @dbus_property(property_name="ServiceAllowList", property_signature="as")
    def service_allow_list(self) -> List[str]:
        """
        Current value of service allow list.
        """
        raise NotImplementedError

    @dbus_property(property_name="IsAffectedByPolicy", property_signature="b")
    def is_affected_by_policy(self) -> bool:
        """
        Indicate if there is any auto-connect profile in this device is not allowed by
        admin policy.
        """
        raise NotImplementedError


