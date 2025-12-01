import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Network1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Network1"):
    @dbus_method_async(method_name="Join", input_signature="oay", result_signature="", input_args_names=("app_root","uuid",))
    async def join(self, app_root: str, uuid: List[int]):
        """
        This is the first method that an application has to call to
        become a provisioned node on a mesh network. The call will
        initiate broadcasting of Unprovisioned Device Beacon.

        The app_root parameter is a D-Bus object root path of
        the application that implements org.bluez.mesh.Application1
        interface. The application represents a node where child mesh
        elements have their own objects that implement
        org.bluez.mesh.Element1 interface. The application hierarchy
        also contains a provision agent object that implements
        org.bluez.mesh.ProvisionAgent1 interface. The standard
        DBus.ObjectManager interface must be available on the
        app_root path.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        When provisioning finishes, the daemon will call either
        JoinComplete or JoinFailed method on object implementing
        org.bluez.mesh.Application1 interface.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists,
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Cancel", input_signature="", result_signature="", input_args_names=())
    async def cancel(self):
        """
        Cancels an outstanding provisioning request initiated by Join()
        method.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Attach", input_signature="ot", result_signature="oa(ya(qa{sv}))", input_args_names=("app_root","token",))
    async def attach(self, app_root: str, token: int) -> Tuple[str, List[Tuple[int, List[Tuple[int, Dict[str, Tuple[str, Any]]]]]]]:
        """
        This is the first method that an application must call to get
        access to mesh node functionalities.

        The app_root parameter is a D-Bus object root path of
        the application that implements org.bluez.mesh.Application1
        interface. The application represents a node where child mesh
        elements have their own objects that implement
        org.bluez.mesh.Element1 interface. The standard
        DBus.ObjectManager interface must be available on the
        app_root path.

        The token parameter is a 64-bit number that has been assigned to
        the application when it first got provisioned/joined mesh
        network, i.e. upon receiving JoinComplete() method. The daemon
        uses the token to verify whether the application is authorized
        to assume the mesh node identity.

        In case of success, the method call returns mesh node object
        (see Mesh Node Hierarchy section) and current configuration
        settings. The return value of configuration parameter is an
        array, where each entry is a structure that contains element
        configuration. The element configuration structure is organized
        as follows:

        byte

            Element index, identifies the element to which this
            configuration entry pertains.

        array{struct}

            Models array where each entry is a structure with the
            following members:

            uint16

                Either a SIG Model Identifier or, if Vendor key
                is present in model configuration dictionary, a
                16-bit vendor-assigned Model Identifier

            dict

                A dictionary that contains model configuration
                with the following keys defined:

                array{uint16} Bindings

                    Indices of application keys bound to the
                    model

                uint32 PublicationPeriod

                    Model publication period in milliseconds

                uint16 Vendor

                    A 16-bit Company ID as defined by the
                    Bluetooth SIG

                array{variant} Subscriptions

                    Addresses the model is subscribed to.

                    Each address is provided either as
                    uint16 for group addresses, or
                    as array{byte} for virtual labels.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotFound,
            org.bluez.mesh.Error.AlreadyExists,
            org.bluez.mesh.Error.Busy,
            org.bluez.mesh.Error.Failed
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Leave", input_signature="t", result_signature="", input_args_names=("token",))
    async def leave(self, token: int):
        """
        This removes the configuration information about the mesh node
        identified by the 64-bit token parameter. The token parameter
        has been obtained as a result of successful Join() method call.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotFound
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CreateNetwork", input_signature="oay", result_signature="", input_args_names=("app_root","uuid",))
    async def create_network(self, app_root: str, uuid: List[int]):
        """
        This is the first method that an application calls to become
        a Provisioner node, and a Configuration Client on a newly
        created Mesh Network.

        The app_root parameter is a D-Bus object root path of the
        application that implements org.bluez.mesh.Application1
        interface, and a org.bluez.mesh.Provisioner1 interface. The
        application represents a node where child mesh elements have
        their own objects that implement org.bluez.mesh.Element1
        interface. The application hierarchy also contains a provision
        agent object that implements org.bluez.mesh.ProvisionAgent1
        interface. The standard DBus.ObjectManager interface must be
        available on the app_root path.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        The other information the bluetooth-meshd daemon will preserve
        about the initial node, is to give it the initial primary
        unicast address (0x0001), and create and assign a net_key as the
        primary network net_index (0x000).

        Upon successful processing of Create() method, the daemon
        will call JoinComplete method on object implementing
        org.bluez.mesh.Application1.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists,
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Import", input_signature="oayayayqa{sv}uq", result_signature="", input_args_names=("app_root","uuid","dev_key","net_key","net_index","flags","iv_index","unicast",))
    async def import_(self, app_root: str, uuid: List[int], dev_key: List[int], net_key: List[int], net_index: int, flags: Dict[str, Tuple[str, Any]], iv_index: int, unicast: int):
        """
        This method creates a local mesh node based on node
        configuration that has been generated outside bluetooth-meshd.

        The app_root parameter is a D-Bus object root path of the
        application that implements org.bluez.mesh.Application1
        interface.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        The dev_key parameter is the 16-byte value of the dev key of
        the imported mesh node.

        Remaining parameters correspond to provisioning data:

        The net_key and net_index parameters describe the network (or a
        subnet, if net_index is not 0) the imported mesh node belongs
        to.

        The flags parameter is a dictionary containing provisioning
        flags. Supported values are:

            boolean IvUpdate

                When true, indicates that the network is in the
                middle of IV Index Update procedure.

            boolean KeyRefresh

                When true, indicates that the specified net key
                is in the middle of a key refresh procedure.

        The iv_index parameter is the current IV Index value used by
        the network. This value is known by the provisioner.

        The unicast parameter is the primary unicast address of the
        imported node.

        Upon successful processing of Import() method, the daemon will
        call JoinComplete method on object implementing
        org.bluez.mesh.Application1 interface.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments,
            org.bluez.mesh.Error.AlreadyExists,
            org.bluez.mesh.Error.NotSupported,
            org.bluez.mesh.Error.Failed
        """
        raise NotImplementedError


class Network1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Network1"):
    @dbus_method(method_name="Join", input_signature="oay")
    def join(self, app_root: str, uuid: List[int]):
        """
        This is the first method that an application has to call to
        become a provisioned node on a mesh network. The call will
        initiate broadcasting of Unprovisioned Device Beacon.

        The app_root parameter is a D-Bus object root path of
        the application that implements org.bluez.mesh.Application1
        interface. The application represents a node where child mesh
        elements have their own objects that implement
        org.bluez.mesh.Element1 interface. The application hierarchy
        also contains a provision agent object that implements
        org.bluez.mesh.ProvisionAgent1 interface. The standard
        DBus.ObjectManager interface must be available on the
        app_root path.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        When provisioning finishes, the daemon will call either
        JoinComplete or JoinFailed method on object implementing
        org.bluez.mesh.Application1 interface.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists,
        """
        raise NotImplementedError

    @dbus_method(method_name="Cancel", input_signature="")
    def cancel(self):
        """
        Cancels an outstanding provisioning request initiated by Join()
        method.
        """
        raise NotImplementedError

    @dbus_method(method_name="Attach", input_signature="ot")
    def attach(self, app_root: str, token: int) -> Tuple[str, List[Tuple[int, List[Tuple[int, Dict[str, Tuple[str, Any]]]]]]]:
        """
        This is the first method that an application must call to get
        access to mesh node functionalities.

        The app_root parameter is a D-Bus object root path of
        the application that implements org.bluez.mesh.Application1
        interface. The application represents a node where child mesh
        elements have their own objects that implement
        org.bluez.mesh.Element1 interface. The standard
        DBus.ObjectManager interface must be available on the
        app_root path.

        The token parameter is a 64-bit number that has been assigned to
        the application when it first got provisioned/joined mesh
        network, i.e. upon receiving JoinComplete() method. The daemon
        uses the token to verify whether the application is authorized
        to assume the mesh node identity.

        In case of success, the method call returns mesh node object
        (see Mesh Node Hierarchy section) and current configuration
        settings. The return value of configuration parameter is an
        array, where each entry is a structure that contains element
        configuration. The element configuration structure is organized
        as follows:

        byte

            Element index, identifies the element to which this
            configuration entry pertains.

        array{struct}

            Models array where each entry is a structure with the
            following members:

            uint16

                Either a SIG Model Identifier or, if Vendor key
                is present in model configuration dictionary, a
                16-bit vendor-assigned Model Identifier

            dict

                A dictionary that contains model configuration
                with the following keys defined:

                array{uint16} Bindings

                    Indices of application keys bound to the
                    model

                uint32 PublicationPeriod

                    Model publication period in milliseconds

                uint16 Vendor

                    A 16-bit Company ID as defined by the
                    Bluetooth SIG

                array{variant} Subscriptions

                    Addresses the model is subscribed to.

                    Each address is provided either as
                    uint16 for group addresses, or
                    as array{byte} for virtual labels.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotFound,
            org.bluez.mesh.Error.AlreadyExists,
            org.bluez.mesh.Error.Busy,
            org.bluez.mesh.Error.Failed
        """
        raise NotImplementedError

    @dbus_method(method_name="Leave", input_signature="t")
    def leave(self, token: int):
        """
        This removes the configuration information about the mesh node
        identified by the 64-bit token parameter. The token parameter
        has been obtained as a result of successful Join() method call.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotFound
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method(method_name="CreateNetwork", input_signature="oay")
    def create_network(self, app_root: str, uuid: List[int]):
        """
        This is the first method that an application calls to become
        a Provisioner node, and a Configuration Client on a newly
        created Mesh Network.

        The app_root parameter is a D-Bus object root path of the
        application that implements org.bluez.mesh.Application1
        interface, and a org.bluez.mesh.Provisioner1 interface. The
        application represents a node where child mesh elements have
        their own objects that implement org.bluez.mesh.Element1
        interface. The application hierarchy also contains a provision
        agent object that implements org.bluez.mesh.ProvisionAgent1
        interface. The standard DBus.ObjectManager interface must be
        available on the app_root path.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        The other information the bluetooth-meshd daemon will preserve
        about the initial node, is to give it the initial primary
        unicast address (0x0001), and create and assign a net_key as the
        primary network net_index (0x000).

        Upon successful processing of Create() method, the daemon
        will call JoinComplete method on object implementing
        org.bluez.mesh.Application1.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists,
        """
        raise NotImplementedError

    @dbus_method(method_name="Import", input_signature="oayayayqa{sv}uq")
    def import_(self, app_root: str, uuid: List[int], dev_key: List[int], net_key: List[int], net_index: int, flags: Dict[str, Tuple[str, Any]], iv_index: int, unicast: int):
        """
        This method creates a local mesh node based on node
        configuration that has been generated outside bluetooth-meshd.

        The app_root parameter is a D-Bus object root path of the
        application that implements org.bluez.mesh.Application1
        interface.

        The uuid parameter is a 16-byte array that contains Device UUID.
        This UUID must be unique (at least from the daemon perspective),
        therefore attempting to call this function using already
        registered UUID results in an error. The composition of the UUID
        octets must be in compliance with RFC 4122.

        The dev_key parameter is the 16-byte value of the dev key of
        the imported mesh node.

        Remaining parameters correspond to provisioning data:

        The net_key and net_index parameters describe the network (or a
        subnet, if net_index is not 0) the imported mesh node belongs
        to.

        The flags parameter is a dictionary containing provisioning
        flags. Supported values are:

            boolean IvUpdate

                When true, indicates that the network is in the
                middle of IV Index Update procedure.

            boolean KeyRefresh

                When true, indicates that the specified net key
                is in the middle of a key refresh procedure.

        The iv_index parameter is the current IV Index value used by
        the network. This value is known by the provisioner.

        The unicast parameter is the primary unicast address of the
        imported node.

        Upon successful processing of Import() method, the daemon will
        call JoinComplete method on object implementing
        org.bluez.mesh.Application1 interface.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments,
            org.bluez.mesh.Error.AlreadyExists,
            org.bluez.mesh.Error.NotSupported,
            org.bluez.mesh.Error.Failed
        """
        raise NotImplementedError


