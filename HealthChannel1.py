import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class HealthChannel1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.HealthChannel1"):
    """
    Only the process that created the data channel or the creator of the
    HealthApplication that received it will be able to call these methods.
    """

    @dbus_method_async(method_name="Acquire", input_signature="", result_signature="h", input_args_names=())
    async def acquire(self) -> int:
        """
        Returns the file descriptor for this data channel. If
        the data channel is not connected it will also
        reconnect.

        Possible Errors: org.bluez.Error.NotConnected
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=())
    async def release(self):
        """
        Releases the fd. Application should also need to
        close() it.

        Possible Errors: org.bluez.Error.NotAcquired
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        The quality of service of the data channel. ("reliable"
        or "streaming")
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Identifies the Remote Device that is connected with.
        Maps with a HealthDevice object.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Application", property_signature="o")
    def application(self) -> str:
        """
        Identifies the HealthApplication to which this channel
        is related to (which indirectly defines its role and
        data type).
        """
        raise NotImplementedError


class HealthChannel1Interface(DbusInterfaceCommon, interface_name="org.bluez.HealthChannel1"):
    """
    Only the process that created the data channel or the creator of the
    HealthApplication that received it will be able to call these methods.
    """

    @dbus_method(method_name="Acquire", input_signature="")
    def acquire(self) -> int:
        """
        Returns the file descriptor for this data channel. If
        the data channel is not connected it will also
        reconnect.

        Possible Errors: org.bluez.Error.NotConnected
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError

    @dbus_method(method_name="Release", input_signature="")
    def release(self):
        """
        Releases the fd. Application should also need to
        close() it.

        Possible Errors: org.bluez.Error.NotAcquired
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        The quality of service of the data channel. ("reliable"
        or "streaming")
        """
        raise NotImplementedError

    @dbus_property(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Identifies the Remote Device that is connected with.
        Maps with a HealthDevice object.
        """
        raise NotImplementedError

    @dbus_property(property_name="Application", property_signature="o")
    def application(self) -> str:
        """
        Identifies the HealthApplication to which this channel
        is related to (which indirectly defines its role and
        data type).
        """
        raise NotImplementedError


