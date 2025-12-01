import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class GattDescriptor1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.GattDescriptor1"):
    """
    GATT local/server and remote/client descriptor attribute representation
    share the same high-level D-Bus API.

    Local/Server refers to GATT based descriptors exported by a plugin or an
    external application.

    Remote/Client refers to GATT descriptors exported by the peer.
    """

    @dbus_method_async(method_name="ReadValue", input_signature="a{sv}", result_signature="ay", input_args_names=("flags",))
    async def read_value(self, flags: Dict[str, Tuple[str, Any]]) -> List[int]:
        """
        Issues a request to read the value of the descriptor and returns the value if
        the operation was successful.

        Possible options:

        :uint16 offset:

        	Read start offset in bytes.

        :object device (server only):

        	Device object.

        :string link:

        	Link type (Server only).

        	Possible values:

        	:"BR/EDR":
        	:"LE":

        Possible Errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.NotPermitted:
        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="WriteValue", input_signature="aya{sv}", result_signature="", input_args_names=("value","flags",))
    async def write_value(self, value: List[int], flags: Dict[str, Tuple[str, Any]]):
        """
        Issues a request to write the value of the descriptor.

        Possible flags:

        :uint16 offset:

        	Write start offset in bytes.

        :uint16 mtu:

        	Exchanged MTU (Server only).

        :object device:

        	Device path (Server only).

        :string link:

        	Link type (Server only).

        	Possible values:

        	:"BR/EDR":
        	:"LE":

        :boolean prepare-authorize:

        	True if prepare authorization request.

        Possible Errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.NotPermitted:
        :org.bluez.Error.InvalidValueLength:
        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.ImproperlyConfigured:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        128-bit descriptor UUID.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Characteristic", property_signature="o")
    def characteristic(self) -> str:
        """
        Object path of the GATT characteristic the descriptor belongs to.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Value", property_signature="ay")
    def value(self) -> List[int]:
        """
        The cached value of the descriptor. This property gets updated only after a
        successful read request, upon which a PropertiesChanged signal will be emitted.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Flags", property_signature="as")
    def flags(self) -> List[str]:
        """
        Defines how the descriptor value can be used.

        Possible values:

        :"read":
        :"write":
        :"encrypt-read":
        :"encrypt-write":
        :"encrypt-authenticated-read":
        :"encrypt-authenticated-write":
        :"secure-read" (Server Only):
        :"secure-write" (Server Only):
        :"authorize":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Handle", property_signature="q")
    def handle(self) -> int:
        """
        Descriptor handle. When available in the server it would attempt to use to
        Descriptor handle.

        Descriptor handle. When available in the server it would attempt to use to
        allocate into the database which may fail, to auto allocate the value 0x0000
        shall be used which will cause the allocated handle to be set once registered.
        """
        raise NotImplementedError


class GattDescriptor1Interface(DbusInterfaceCommon, interface_name="org.bluez.GattDescriptor1"):
    """
    GATT local/server and remote/client descriptor attribute representation
    share the same high-level D-Bus API.

    Local/Server refers to GATT based descriptors exported by a plugin or an
    external application.

    Remote/Client refers to GATT descriptors exported by the peer.
    """

    @dbus_method(method_name="ReadValue", input_signature="a{sv}")
    def read_value(self, flags: Dict[str, Tuple[str, Any]]) -> List[int]:
        """
        Issues a request to read the value of the descriptor and returns the value if
        the operation was successful.

        Possible options:

        :uint16 offset:

        	Read start offset in bytes.

        :object device (server only):

        	Device object.

        :string link:

        	Link type (Server only).

        	Possible values:

        	:"BR/EDR":
        	:"LE":

        Possible Errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.NotPermitted:
        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method(method_name="WriteValue", input_signature="aya{sv}")
    def write_value(self, value: List[int], flags: Dict[str, Tuple[str, Any]]):
        """
        Issues a request to write the value of the descriptor.

        Possible flags:

        :uint16 offset:

        	Write start offset in bytes.

        :uint16 mtu:

        	Exchanged MTU (Server only).

        :object device:

        	Device path (Server only).

        :string link:

        	Link type (Server only).

        	Possible values:

        	:"BR/EDR":
        	:"LE":

        :boolean prepare-authorize:

        	True if prepare authorization request.

        Possible Errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.NotPermitted:
        :org.bluez.Error.InvalidValueLength:
        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.NotSupported:
        :org.bluez.Error.ImproperlyConfigured:
        """
        raise NotImplementedError


    @dbus_property(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        128-bit descriptor UUID.
        """
        raise NotImplementedError

    @dbus_property(property_name="Characteristic", property_signature="o")
    def characteristic(self) -> str:
        """
        Object path of the GATT characteristic the descriptor belongs to.
        """
        raise NotImplementedError

    @dbus_property(property_name="Value", property_signature="ay")
    def value(self) -> List[int]:
        """
        The cached value of the descriptor. This property gets updated only after a
        successful read request, upon which a PropertiesChanged signal will be emitted.
        """
        raise NotImplementedError

    @dbus_property(property_name="Flags", property_signature="as")
    def flags(self) -> List[str]:
        """
        Defines how the descriptor value can be used.

        Possible values:

        :"read":
        :"write":
        :"encrypt-read":
        :"encrypt-write":
        :"encrypt-authenticated-read":
        :"encrypt-authenticated-write":
        :"secure-read" (Server Only):
        :"secure-write" (Server Only):
        :"authorize":
        """
        raise NotImplementedError

    @dbus_property(property_name="Handle", property_signature="q")
    def handle(self) -> int:
        """
        Descriptor handle. When available in the server it would attempt to use to
        Descriptor handle.

        Descriptor handle. When available in the server it would attempt to use to
        allocate into the database which may fail, to auto allocate the value 0x0000
        shall be used which will cause the allocated handle to be set once registered.
        """
        raise NotImplementedError


