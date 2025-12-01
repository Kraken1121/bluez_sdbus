import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class AdvertisementMonitorManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.AdvertisementMonitorManager1"):
    @dbus_method_async(method_name="RegisterMonitor", input_signature="o", result_signature="", input_args_names=("application",))
    async def register_monitor(self, application: str):
        """
        Registers the root path of a hierarchy of advertisement monitors implementing
        **org.bluez.AdvertisementMonitor(5)**.

        The application object path together with the D-Bus ystem bus connection ID
        define the identification of the application registering advertisement monitors.

        Once a root path is registered by a client via this method, the client can
        freely expose/unexpose advertisement monitors without re-registering the root
        path again.

        After use, the client should call **UnregisterMonitor()** method to invalidate
        the advertisement monitors.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterMonitor", input_signature="o", result_signature="", input_args_names=("application",))
    async def unregister_monitor(self, application: str):
        """
        Unregisters a hierarchy of advertisement monitors that has been previously
        registered with **RegisterMonitor()**. The object path parameter must match the
        same value that has been used on registration.

        Upon unregistration, the advertisement monitor(s) should expect to receive
        **Release()** method as the signal that the advertisement monitor(s) has been
        deactivated.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="SupportedMonitorTypes", property_signature="as")
    def supported_monitor_types(self) -> List[str]:
        """
        This lists the supported types of advertisement monitors. An application
        should check this before instantiate and expose an object of
        **org.bluez.AdvertisementMonitor(5)**.

        Possible values:

        :"or_patterns":

        	Patterns with logic OR applied. With this type, property **Patterns**
        	must exist and has at least one pattern.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        This lists the features of advertisement monitoring supported by
        **bluetoothd(8)**.

        Possible values:

        :"controller-patterns":

        	If the controller is capable of performing advertisement monitoring by
        	patterns, **bluetoothd(8)** would offload the patterns to the controller
        	to reduce power consumption.
        """
        raise NotImplementedError


class AdvertisementMonitorManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.AdvertisementMonitorManager1"):
    @dbus_method(method_name="RegisterMonitor", input_signature="o")
    def register_monitor(self, application: str):
        """
        Registers the root path of a hierarchy of advertisement monitors implementing
        **org.bluez.AdvertisementMonitor(5)**.

        The application object path together with the D-Bus ystem bus connection ID
        define the identification of the application registering advertisement monitors.

        Once a root path is registered by a client via this method, the client can
        freely expose/unexpose advertisement monitors without re-registering the root
        path again.

        After use, the client should call **UnregisterMonitor()** method to invalidate
        the advertisement monitors.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterMonitor", input_signature="o")
    def unregister_monitor(self, application: str):
        """
        Unregisters a hierarchy of advertisement monitors that has been previously
        registered with **RegisterMonitor()**. The object path parameter must match the
        same value that has been used on registration.

        Upon unregistration, the advertisement monitor(s) should expect to receive
        **Release()** method as the signal that the advertisement monitor(s) has been
        deactivated.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property(property_name="SupportedMonitorTypes", property_signature="as")
    def supported_monitor_types(self) -> List[str]:
        """
        This lists the supported types of advertisement monitors. An application
        should check this before instantiate and expose an object of
        **org.bluez.AdvertisementMonitor(5)**.

        Possible values:

        :"or_patterns":

        	Patterns with logic OR applied. With this type, property **Patterns**
        	must exist and has at least one pattern.
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        This lists the features of advertisement monitoring supported by
        **bluetoothd(8)**.

        Possible values:

        :"controller-patterns":

        	If the controller is capable of performing advertisement monitoring by
        	patterns, **bluetoothd(8)** would offload the patterns to the controller
        	to reduce power consumption.
        """
        raise NotImplementedError


