import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class GattService1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.GattService1"):
    """
    GATT local/server and remote/client services share the same high-level D-Bus
    API.

    Local/Server refers to GATT based service exported by a plugin or an external
    application.

    Remote/Client refers to GATT services exported by the peer.
    """

    @dbus_property_async(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        128-bit service UUID.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Primary", property_signature="b")
    def primary(self) -> bool:
        """
        Indicates whether or not this GATT service is a primary service. If false, the
        service is secondary.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Object path of the Bluetooth device the service belongs to. Only present on
        services from remote devices.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Includes", property_signature="ao")
    def includes(self) -> List[str]:
        """
        Array of object paths representing the included services of this service.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Handle", property_signature="q")
    def handle(self) -> int:
        """
        Service handle. When available in the server it would attempt to use to allocate
        Service handle.

        Service handle. When available in the server it would attempt to use to allocate
        into the database which may fail, to auto allocate the value 0x0000 shall be
        used which will cause the allocated handle to be set once registered.
        """
        raise NotImplementedError


class GattService1Interface(DbusInterfaceCommon, interface_name="org.bluez.GattService1"):
    """
    GATT local/server and remote/client services share the same high-level D-Bus
    API.

    Local/Server refers to GATT based service exported by a plugin or an external
    application.

    Remote/Client refers to GATT services exported by the peer.
    """

    @dbus_property(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        128-bit service UUID.
        """
        raise NotImplementedError

    @dbus_property(property_name="Primary", property_signature="b")
    def primary(self) -> bool:
        """
        Indicates whether or not this GATT service is a primary service. If false, the
        service is secondary.
        """
        raise NotImplementedError

    @dbus_property(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Object path of the Bluetooth device the service belongs to. Only present on
        services from remote devices.
        """
        raise NotImplementedError

    @dbus_property(property_name="Includes", property_signature="ao")
    def includes(self) -> List[str]:
        """
        Array of object paths representing the included services of this service.
        """
        raise NotImplementedError

    @dbus_property(property_name="Handle", property_signature="q")
    def handle(self) -> int:
        """
        Service handle. When available in the server it would attempt to use to allocate
        Service handle.

        Service handle. When available in the server it would attempt to use to allocate
        into the database which may fail, to auto allocate the value 0x0000 shall be
        used which will cause the allocated handle to be set once registered.
        """
        raise NotImplementedError


