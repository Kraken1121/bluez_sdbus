import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class AdminPolicySet1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.AdminPolicySet1"):
    """
    This API provides methods to control the behavior of **bluetoothd(8)** as an
    administrator.

    Interface AdminPolicySet1 provides methods to set policies. Once the policy is
    set successfully, it will affect all clients and stay persistently even after
    restarting **bluetoothd(8)**. The only way to clear it is to overwrite the
    policy with the same method.
    """

    @dbus_method_async(method_name="SetServiceAllowList", input_signature="as", result_signature="", input_args_names=("UUIDs",))
    async def set_service_allow_list(self, UUIDs: List[str]):
        """
        Sets the service allowlist by specifying service UUIDs.

        When called, **bluetoothd(8)** will block incoming and outgoing connections to
        the service not in UUIDs for all of the clients.

        Any subsequent calls to this method will supersede any previously set allowlist
        values.  Calling this method with an empty array will allow any service UUIDs to
        be used.

        The default value is an empty array.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


class AdminPolicySet1Interface(DbusInterfaceCommon, interface_name="org.bluez.AdminPolicySet1"):
    """
    This API provides methods to control the behavior of **bluetoothd(8)** as an
    administrator.

    Interface AdminPolicySet1 provides methods to set policies. Once the policy is
    set successfully, it will affect all clients and stay persistently even after
    restarting **bluetoothd(8)**. The only way to clear it is to overwrite the
    policy with the same method.
    """

    @dbus_method(method_name="SetServiceAllowList", input_signature="as")
    def set_service_allow_list(self, UUIDs: List[str]):
        """
        Sets the service allowlist by specifying service UUIDs.

        When called, **bluetoothd(8)** will block incoming and outgoing connections to
        the service not in UUIDs for all of the clients.

        Any subsequent calls to this method will supersede any previously set allowlist
        values.  Calling this method with an empty array will allow any service UUIDs to
        be used.

        The default value is an empty array.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError


