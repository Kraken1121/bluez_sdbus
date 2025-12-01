import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Element1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Element1"):
    @dbus_method_async(method_name="MessageReceived", input_signature="qqvay", result_signature="", input_args_names=("source","key_index","destination","data",))
    async def message_received(self, source: int, key_index: int, destination: Tuple[str, Any], data: List[int]):
        """
        This method is called by bluetooth-meshd daemon when a message
        arrives addressed to the application.

        The source parameter is unicast address of the remote
        node-element that sent the message.

        The key_index parameter indicates which application key has been
        used to decode the incoming message. The same key_index should
        be used by the application when sending a response to this
        message (in case a response is expected).

        The destination parameter contains the destination address of
        received message. Underlying variant types are:

        uint16

            Destination is an unicast address, or a well known
            group address

        array{byte}

            Destination is a virtual address label

        The data parameter is the incoming message.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DevKeyMessageReceived", input_signature="qbqay", result_signature="", input_args_names=("source","remote","net_index","data",))
    async def dev_key_message_received(self, source: int, remote: bool, net_index: int, data: List[int]):
        """
        This method is called by meshd daemon when a message arrives
        addressed to the application, which was sent with the remote
        node's device key.

        The source parameter is unicast address of the remote
        node-element that sent the message.

        The remote parameter if true indicates that the device key
        used to decrypt the message was from the sender. False
        indicates that the local nodes device key was used, and the
        message has permissions to modify local states.

        The net_index parameter indicates what subnet the message was
        received on, and if a response is required, the same subnet
        must be used to send the response.

        The data parameter is the incoming message.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UpdateModelConfiguration", input_signature="qa{sv}", result_signature="", input_args_names=("model_id","config",))
    async def update_model_configuration(self, model_id: int, config: Dict[str, Tuple[str, Any]]):
        """
        This method is called by bluetooth-meshd daemon when a model's
        configuration is updated.

        The model_id parameter contains BT SIG Model Identifier or, if
        Vendor key is present in config dictionary, a 16-bit
        vendor-assigned Model Identifier.

        The config parameter is a dictionary with the following keys
        defined:

        array{uint16} Bindings

            Indices of application keys bound to the model

        uint32 PublicationPeriod

            Model publication period in milliseconds

        uint16 Vendor

            A 16-bit Bluetooth-assigned Company Identifier of the
            vendor as defined by Bluetooth SIG

        array{variant} Subscriptions

            Addresses the model is subscribed to.

            Each address is provided either as uint16 for group
            addresses, or as array{byte} for virtual labels.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Index", property_signature="y")
    def index(self) -> int:
        """
        Element index. It is required that the application follows
        sequential numbering scheme for the elements, starting with 0.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Models", property_signature="a(qa{sv})")
    def models(self) -> List[Tuple[int, Dict[str, Tuple[str, Any]]]]:
        """
        An array of SIG Models:

            id - SIG Model Identifier

            options - a dictionary that may contain additional model
            info. The following keys are defined:

                boolean Publish - indicates whether the model
                    supports publication mechanism. If not
                    present, publication is enabled.

                boolean Subscribe - indicates whether the model
                    supports subscription mechanism. If not
                    present, subscriptons are enabled.

        The array may be empty.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="VendorModels", property_signature="a(qqa{sv})")
    def vendor_models(self) -> List[Tuple[int, int, Dict[str, Tuple[str, Any]]]]:
        """
        An array of Vendor Models:

            vendor - a 16-bit Bluetooth-assigned Company ID as
            defined by Bluetooth SIG.

            id - a 16-bit vendor-assigned Model Identifier

            options - a dictionary that may contain additional model
            info. The following keys are defined:

                boolean Publish - indicates whether the model
                    supports publication mechanism

                boolean Subscribe - indicates whether the model
                    supports subscription mechanism

        The array may be empty.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Location", property_signature="q")
    def location(self) -> int:
        """
        Location descriptor as defined in the GATT Bluetooth Namespace
        Descriptors section of the Bluetooth SIG Assigned Numbers
        """
        raise NotImplementedError


class Element1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Element1"):
    @dbus_method(method_name="MessageReceived", input_signature="qqvay")
    def message_received(self, source: int, key_index: int, destination: Tuple[str, Any], data: List[int]):
        """
        This method is called by bluetooth-meshd daemon when a message
        arrives addressed to the application.

        The source parameter is unicast address of the remote
        node-element that sent the message.

        The key_index parameter indicates which application key has been
        used to decode the incoming message. The same key_index should
        be used by the application when sending a response to this
        message (in case a response is expected).

        The destination parameter contains the destination address of
        received message. Underlying variant types are:

        uint16

            Destination is an unicast address, or a well known
            group address

        array{byte}

            Destination is a virtual address label

        The data parameter is the incoming message.
        """
        raise NotImplementedError

    @dbus_method(method_name="DevKeyMessageReceived", input_signature="qbqay")
    def dev_key_message_received(self, source: int, remote: bool, net_index: int, data: List[int]):
        """
        This method is called by meshd daemon when a message arrives
        addressed to the application, which was sent with the remote
        node's device key.

        The source parameter is unicast address of the remote
        node-element that sent the message.

        The remote parameter if true indicates that the device key
        used to decrypt the message was from the sender. False
        indicates that the local nodes device key was used, and the
        message has permissions to modify local states.

        The net_index parameter indicates what subnet the message was
        received on, and if a response is required, the same subnet
        must be used to send the response.

        The data parameter is the incoming message.
        """
        raise NotImplementedError

    @dbus_method(method_name="UpdateModelConfiguration", input_signature="qa{sv}")
    def update_model_configuration(self, model_id: int, config: Dict[str, Tuple[str, Any]]):
        """
        This method is called by bluetooth-meshd daemon when a model's
        configuration is updated.

        The model_id parameter contains BT SIG Model Identifier or, if
        Vendor key is present in config dictionary, a 16-bit
        vendor-assigned Model Identifier.

        The config parameter is a dictionary with the following keys
        defined:

        array{uint16} Bindings

            Indices of application keys bound to the model

        uint32 PublicationPeriod

            Model publication period in milliseconds

        uint16 Vendor

            A 16-bit Bluetooth-assigned Company Identifier of the
            vendor as defined by Bluetooth SIG

        array{variant} Subscriptions

            Addresses the model is subscribed to.

            Each address is provided either as uint16 for group
            addresses, or as array{byte} for virtual labels.
        """
        raise NotImplementedError


    @dbus_property(property_name="Index", property_signature="y")
    def index(self) -> int:
        """
        Element index. It is required that the application follows
        sequential numbering scheme for the elements, starting with 0.
        """
        raise NotImplementedError

    @dbus_property(property_name="Models", property_signature="a(qa{sv})")
    def models(self) -> List[Tuple[int, Dict[str, Tuple[str, Any]]]]:
        """
        An array of SIG Models:

            id - SIG Model Identifier

            options - a dictionary that may contain additional model
            info. The following keys are defined:

                boolean Publish - indicates whether the model
                    supports publication mechanism. If not
                    present, publication is enabled.

                boolean Subscribe - indicates whether the model
                    supports subscription mechanism. If not
                    present, subscriptons are enabled.

        The array may be empty.
        """
        raise NotImplementedError

    @dbus_property(property_name="VendorModels", property_signature="a(qqa{sv})")
    def vendor_models(self) -> List[Tuple[int, int, Dict[str, Tuple[str, Any]]]]:
        """
        An array of Vendor Models:

            vendor - a 16-bit Bluetooth-assigned Company ID as
            defined by Bluetooth SIG.

            id - a 16-bit vendor-assigned Model Identifier

            options - a dictionary that may contain additional model
            info. The following keys are defined:

                boolean Publish - indicates whether the model
                    supports publication mechanism

                boolean Subscribe - indicates whether the model
                    supports subscription mechanism

        The array may be empty.
        """
        raise NotImplementedError

    @dbus_property(property_name="Location", property_signature="q")
    def location(self) -> int:
        """
        Location descriptor as defined in the GATT Bluetooth Namespace
        Descriptors section of the Bluetooth SIG Assigned Numbers
        """
        raise NotImplementedError


