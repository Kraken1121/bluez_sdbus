import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Media1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Media1"):
    @dbus_method_async(method_name="RegisterEndpoint", input_signature="oa{sv}", result_signature="", input_args_names=("endpoint","properties",))
    async def register_endpoint(self, endpoint: str, properties: Dict[str, Tuple[str, Any]]):
        """
        Register a local end point to sender, the sender can register as many end points
        as it likes.

        Note: If the sender disconnects the end points are automatically unregistered.

        possible properties:

        :string UUID:

        	UUID of the profile which the endpoint is for.

        	UUID must be in the list of SupportedUUIDS.

        :byte Codec:

        	Assigned number of codec that the endpoint implements. The
        	values should match the profile specification which is
        	indicated by the UUID.

        :uint32_t Vendor [Optional]:

        	Vendor-specific Company ID, Codec ID tuple that the endpoint implements.

        	It shall be set to appropriate value when Vendor Specific Codec (0xff)
        	is used.

        :array{byte} Capabilities:

        	Capabilities blob, it is used as it is so the size and byte order must
        	match.

        :array{byte} Metadata [Optional]:

        	Metadata blob, it is used as it is so the size and byte order must
        	match.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:

        	emitted when interface for the end-point is disabled
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterEndpoint", input_signature="o", result_signature="", input_args_names=("endpoint",))
    async def unregister_endpoint(self, endpoint: str):
        """
        Unregister sender end point.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="RegisterPlayer", input_signature="oa{sv}", result_signature="", input_args_names=("player","properties",))
    async def register_player(self, player: str, properties: Dict[str, Tuple[str, Any]]):
        """
        Register a media player object to sender, the sender can register as many
        objects as it likes.

        Object must implement at least **org.mpris.MediaPlayer2.Player** as defined in
        MPRIS 2.2 spec:

        http://specifications.freedesktop.org/mpris-spec/latest/

        Note: If the sender disconnects its objects are automatically unregistered.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterPlayer", input_signature="o", result_signature="", input_args_names=("player",))
    async def unregister_player(self, player: str):
        """
        Unregister sender media player.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="RegisterApplication", input_signature="oa{sv}", result_signature="", input_args_names=("root","options",))
    async def register_application(self, root: str, options: Dict[str, Tuple[str, Any]]):
        """
        Register endpoints an player objects within root object which must implement
        **org.freedesktop.DBus.ObjectManager**.

        The application object path together with the D-Bus system bus connection ID
        define the identification of the application.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterApplication", input_signature="o", result_signature="", input_args_names=("application",))
    async def unregister_application(self, application: str):
        """
        This unregisters the services that has been previously registered.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="SupportedUUIDs", property_signature="as")
    def supported_uuids(self) -> List[str]:
        """
        List of 128-bit UUIDs that represents the supported Endpoint registration.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        List of strings that represent supported special features.

        Possible values:

        :"tx-timestamping":

        	Bluetooth TX timestamping in media stream sockets is supported by BlueZ
        	and kernel.  Applications may check kernel support for specific
        	timestamp types via SIOCETHTOOL.
        """
        raise NotImplementedError


class Media1Interface(DbusInterfaceCommon, interface_name="org.bluez.Media1"):
    @dbus_method(method_name="RegisterEndpoint", input_signature="oa{sv}")
    def register_endpoint(self, endpoint: str, properties: Dict[str, Tuple[str, Any]]):
        """
        Register a local end point to sender, the sender can register as many end points
        as it likes.

        Note: If the sender disconnects the end points are automatically unregistered.

        possible properties:

        :string UUID:

        	UUID of the profile which the endpoint is for.

        	UUID must be in the list of SupportedUUIDS.

        :byte Codec:

        	Assigned number of codec that the endpoint implements. The
        	values should match the profile specification which is
        	indicated by the UUID.

        :uint32_t Vendor [Optional]:

        	Vendor-specific Company ID, Codec ID tuple that the endpoint implements.

        	It shall be set to appropriate value when Vendor Specific Codec (0xff)
        	is used.

        :array{byte} Capabilities:

        	Capabilities blob, it is used as it is so the size and byte order must
        	match.

        :array{byte} Metadata [Optional]:

        	Metadata blob, it is used as it is so the size and byte order must
        	match.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:

        	emitted when interface for the end-point is disabled
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterEndpoint", input_signature="o")
    def unregister_endpoint(self, endpoint: str):
        """
        Unregister sender end point.
        """
        raise NotImplementedError

    @dbus_method(method_name="RegisterPlayer", input_signature="oa{sv}")
    def register_player(self, player: str, properties: Dict[str, Tuple[str, Any]]):
        """
        Register a media player object to sender, the sender can register as many
        objects as it likes.

        Object must implement at least **org.mpris.MediaPlayer2.Player** as defined in
        MPRIS 2.2 spec:

        http://specifications.freedesktop.org/mpris-spec/latest/

        Note: If the sender disconnects its objects are automatically unregistered.

        Possible Errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterPlayer", input_signature="o")
    def unregister_player(self, player: str):
        """
        Unregister sender media player.
        """
        raise NotImplementedError

    @dbus_method(method_name="RegisterApplication", input_signature="oa{sv}")
    def register_application(self, root: str, options: Dict[str, Tuple[str, Any]]):
        """
        Register endpoints an player objects within root object which must implement
        **org.freedesktop.DBus.ObjectManager**.

        The application object path together with the D-Bus system bus connection ID
        define the identification of the application.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterApplication", input_signature="o")
    def unregister_application(self, application: str):
        """
        This unregisters the services that has been previously registered.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property(property_name="SupportedUUIDs", property_signature="as")
    def supported_uuids(self) -> List[str]:
        """
        List of 128-bit UUIDs that represents the supported Endpoint registration.
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        List of strings that represent supported special features.

        Possible values:

        :"tx-timestamping":

        	Bluetooth TX timestamping in media stream sockets is supported by BlueZ
        	and kernel.  Applications may check kernel support for specific
        	timestamp types via SIOCETHTOOL.
        """
        raise NotImplementedError


