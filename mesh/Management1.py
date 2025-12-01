import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Management1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Management1"):
    @dbus_method_async(method_name="UnprovisionedScan", input_signature="a{sv}", result_signature="", input_args_names=("options",))
    async def unprovisioned_scan(self, options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to start listening
        (scanning) for unprovisioned devices in the area.

        The options parameter is a dictionary with the following keys
        defined:

        uint16 Seconds
            Specifies number of seconds for scanning to be active.
            If set to 0 or if this key is not present, then the
            scanning will continue until UnprovisionedScanCancel()
            or AddNode() methods are called. If not present, and a
            remote server is specified, the default timeout will be
            60 seconds.

        uint16 Server
            Specifies a remote server on which to perform scanning.
            If not present, scanning will be local. If present,
            the timeout must be between 1 and 60 seconds.

        uint16 Subnet
            Specifies a subnet for the remote server. If not
            present, primary subnet will be used. If Server not
            present, the Subnet will be ignored.

        array{byte}[16] Filter
            Specifies a specific UUID to search for. If not
            present, all found UUIDs will be returned.

        uint8 array Extended
            Specifies variable number of Bluetooth AD types to
            return with scan result. Only valid if a Filter has been
            specified.

        Each time a unique unprovisioned beacon is heard, the
        ScanResult() method on the app will be called with the result.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnprovisionedScanCancel", input_signature="", result_signature="", input_args_names=())
    async def unprovisioned_scan_cancel(self):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to stop listening
        (scanning) for unprovisioned devices in the area.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method_async(method_name="AddNode", input_signature="aya{sv}", result_signature="", input_args_names=("uuid","options",))
    async def add_node(self, uuid: List[int], options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to add the
        unprovisioned device specified by uuid, to the Network.

        The uuid parameter is a 16-byte array that contains Device UUID
        of the unprovisioned device to be added to the network.

        The options parameter is a dictionary that may contain
        additional optional configuration info:

        uint16 Server
            Specifies a remote server to perform provisioning on. If
            not present, provisioning will be done locally.

        uint16 Subnet
            Specifies a subnet for the remote server. If not
            present, primary subnet will be used. If Server not
            present Subnet will be ignored.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Reprovision", input_signature="qa{sv}", result_signature="", input_args_names=("unicast","options",))
    async def reprovision(self, unicast: int, options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to perform one of the
        Node Provisioning Protocol Interface procedures with a remote
        node to refresh its device key, unicast address, and
        composition. Remote node being reprovisioned must have the
        Remote Provisioning Server model.

        The unicast parameter is the 16-bit primary node address of
        the remote node being reprovisioned.

        The options parameter is a dictionary that may contain
        additional optional configuration info:

        uint8 NPPI
            Specifies the Node Provisioning Protocol Interface
            procedure, as defined in the Mesh Profile Specification:
                0 - Device Key Refresh Only
                1 - Node Address Refresh
                2 - Node Composition Refresh

            If not present, procedure 0 will be used.

        uint16 Subnet
            Specifies the subnet remote node is on. If not
            present, primary subnet will be tried.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CreateSubnet", input_signature="q", result_signature="", input_args_names=("net_index",))
    async def create_subnet(self, net_index: int):
        """
        This method is used by the application to generate and add a new
        network subnet key.

        The net_index parameter is a 12-bit value (0x001-0xFFF)
        specifying which net key to add.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ImportSubnet", input_signature="qay", result_signature="", input_args_names=("net_index","net_key",))
    async def import_subnet(self, net_index: int, net_key: List[int]):
        """
        This method is used by the application to add a network subnet
        key, that was originally generated by a remote Config Client.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to add.

        The net_key parameter is the 16-byte value of the net key being
        imported.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UpdateSubnet", input_signature="q", result_signature="", input_args_names=("net_index",))
    async def update_subnet(self, net_index: int):
        """
        This method is used by the application to generate a new network
        subnet key, and set it's key refresh state to Phase 1.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to update. Note that the subnet must
        exist prior to updating.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DeleteSubnet", input_signature="q", result_signature="", input_args_names=("net_index",))
    async def delete_subnet(self, net_index: int):
        """
        This method is used by the application that to delete a subnet.

        The net_index parameter is a 12-bit value (0x001-0xFFF)
        specifying which net key to delete. The primary net key (0x000)
        may not be deleted.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method_async(method_name="SetKeyPhase", input_signature="qy", result_signature="", input_args_names=("net_index","phase",))
    async def set_key_phase(self, net_index: int, phase: int):
        """
        to CompleteAppKeyUpdate() on all app keys that have been
        updated during the procedure prior to setting phase 3.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which subnet phase to set.

        The phase parameter is used to cycle the local key database
        through the phases as defined by the Mesh Profile Specification.
        Allowed values:
            0 - Cancel Key Refresh (May only be called from Phase 1,
                and should never be called once the new key has
                started propagating)
            1 - Invalid Argument (see NetKeyUpdate method)
            2 - Go to Phase 2 (May only be called from Phase 1)
            3 - Complete Key Refresh procedure (May only be called
                from Phase 2)

        This call affects the local bluetooth-meshd key database only.
        It is the responsibility of the application to maintain the key
        refresh phases per the Mesh Profile Specification.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CreateAppKey", input_signature="qq", result_signature="", input_args_names=("net_index","app_index",))
    async def create_app_key(self, net_index: int, app_index: int):
        """
        This method is used by the application to generate and add a new
        application key.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to bind the application key to.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to add.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ImportAppKey", input_signature="qqay", result_signature="", input_args_names=("net_index","app_index","app_key",))
    async def import_app_key(self, net_index: int, app_index: int, app_key: List[int]):
        """
        This method is used by the application to add an application
        key, that was originally generated by a remote Config Client.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to bind the application key to.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to import.

        The app_key parameter is the 16-byte value of the key being
        imported.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UpdateAppKey", input_signature="q", result_signature="", input_args_names=("app_index",))
    async def update_app_key(self, app_index: int):
        """
        This method is used by the application to generate a new
        application key.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to update. Note that the subnet that
        the key is bound to must exist and be in Phase 1.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
            org.bluez.mesh.Error.InProgress
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DeleteAppKey", input_signature="q", result_signature="", input_args_names=("app_index",))
    async def delete_app_key(self, app_index: int):
        """
        This method is used by the application to delete an application
        key.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to delete.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ImportRemoteNode", input_signature="qyay", result_signature="", input_args_names=("primary","count","device_key",))
    async def import_remote_node(self, primary: int, count: int, device_key: List[int]):
        """
        This method is used by the application to import a remote node
        that has been provisioned by an external process.

        The primary parameter specifies the unicast address of the
        the node being imported.

        The count parameter specifies the number of elements that are
        assigned to this remote node.

        The device_key parameter is the access layer key that will be
        used to decrypt privileged messages from this remote node.

        This call affects the local bluetooth-meshd key database only.

        It is an error to call this with address range overlapping
        with local element addresses.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DeleteRemoteNode", input_signature="qy", result_signature="", input_args_names=("primary","count",))
    async def delete_remote_node(self, primary: int, count: int):
        """
        This method is used by the application to delete a remote node
        from the local device key database.

        The primary parameter specifies the unicast address of the
        the node being deleted.

        The count parameter specifies the number of elements that were
        assigned to the remote node.

        This call affects the local bluetooth-meshd key database only.

        It is an error to call this with address range overlapping
        with local element addresses.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ExportKeys", input_signature="", result_signature="a(qaya{sv})a(qay)", input_args_names=())
    async def export_keys(self) -> Tuple[List[Tuple[int, List[int], Dict[str, Tuple[str, Any]]]], List[Tuple[int, List[int]]]]:
        """
        This method is used by the application to export information
        about network keys, application keys and device keys present
        in the local key database.

        dict
            A dictionary that contains information for the keys
            stored in the keyring with the following keys defined:

            NetKeys:
                array{struct} net_keys:

                uint16 index
                    Subnet index

                array{byte}[16] key

                dict:
                    A dictionary that contains optional
                    key info with the following keys
                    defined:

                    uint8 Phase
                        Key Refresh phase of the subnet

                    array{byte}[16] OldKey

                    array{struct} AppKeys:

                        uint16 index

                            Application key index

                        array{byte}[16] key

                        dict:
                            A dictionary of optional
                            key info with the
                            following keys defined:

                            array{byte}[16] OldKey

            DevKeys:
                array{struct} dev_keys:

                Device Key information for known remote
                nodes in the configured Mesh network

                uint16 unicast

                    Unicast address of the node's primary
                    element

                array{byte}[16] key
        """
        raise NotImplementedError


class Management1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Management1"):
    @dbus_method(method_name="UnprovisionedScan", input_signature="a{sv}")
    def unprovisioned_scan(self, options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to start listening
        (scanning) for unprovisioned devices in the area.

        The options parameter is a dictionary with the following keys
        defined:

        uint16 Seconds
            Specifies number of seconds for scanning to be active.
            If set to 0 or if this key is not present, then the
            scanning will continue until UnprovisionedScanCancel()
            or AddNode() methods are called. If not present, and a
            remote server is specified, the default timeout will be
            60 seconds.

        uint16 Server
            Specifies a remote server on which to perform scanning.
            If not present, scanning will be local. If present,
            the timeout must be between 1 and 60 seconds.

        uint16 Subnet
            Specifies a subnet for the remote server. If not
            present, primary subnet will be used. If Server not
            present, the Subnet will be ignored.

        array{byte}[16] Filter
            Specifies a specific UUID to search for. If not
            present, all found UUIDs will be returned.

        uint8 array Extended
            Specifies variable number of Bluetooth AD types to
            return with scan result. Only valid if a Filter has been
            specified.

        Each time a unique unprovisioned beacon is heard, the
        ScanResult() method on the app will be called with the result.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method(method_name="UnprovisionedScanCancel", input_signature="")
    def unprovisioned_scan_cancel(self):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to stop listening
        (scanning) for unprovisioned devices in the area.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method(method_name="AddNode", input_signature="aya{sv}")
    def add_node(self, uuid: List[int], options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to add the
        unprovisioned device specified by uuid, to the Network.

        The uuid parameter is a 16-byte array that contains Device UUID
        of the unprovisioned device to be added to the network.

        The options parameter is a dictionary that may contain
        additional optional configuration info:

        uint16 Server
            Specifies a remote server to perform provisioning on. If
            not present, provisioning will be done locally.

        uint16 Subnet
            Specifies a subnet for the remote server. If not
            present, primary subnet will be used. If Server not
            present Subnet will be ignored.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method(method_name="Reprovision", input_signature="qa{sv}")
    def reprovision(self, unicast: int, options: Dict[str, Tuple[str, Any]]):
        """
        This method is used by the application that supports
        org.bluez.mesh.Provisioner1 interface to perform one of the
        Node Provisioning Protocol Interface procedures with a remote
        node to refresh its device key, unicast address, and
        composition. Remote node being reprovisioned must have the
        Remote Provisioning Server model.

        The unicast parameter is the 16-bit primary node address of
        the remote node being reprovisioned.

        The options parameter is a dictionary that may contain
        additional optional configuration info:

        uint8 NPPI
            Specifies the Node Provisioning Protocol Interface
            procedure, as defined in the Mesh Profile Specification:
                0 - Device Key Refresh Only
                1 - Node Address Refresh
                2 - Node Composition Refresh

            If not present, procedure 0 will be used.

        uint16 Subnet
            Specifies the subnet remote node is on. If not
            present, primary subnet will be tried.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.NotAuthorized
        """
        raise NotImplementedError

    @dbus_method(method_name="CreateSubnet", input_signature="q")
    def create_subnet(self, net_index: int):
        """
        This method is used by the application to generate and add a new
        network subnet key.

        The net_index parameter is a 12-bit value (0x001-0xFFF)
        specifying which net key to add.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
        """
        raise NotImplementedError

    @dbus_method(method_name="ImportSubnet", input_signature="qay")
    def import_subnet(self, net_index: int, net_key: List[int]):
        """
        This method is used by the application to add a network subnet
        key, that was originally generated by a remote Config Client.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to add.

        The net_key parameter is the 16-byte value of the net key being
        imported.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
        """
        raise NotImplementedError

    @dbus_method(method_name="UpdateSubnet", input_signature="q")
    def update_subnet(self, net_index: int):
        """
        This method is used by the application to generate a new network
        subnet key, and set it's key refresh state to Phase 1.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to update. Note that the subnet must
        exist prior to updating.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
            org.bluez.mesh.Error.Busy
        """
        raise NotImplementedError

    @dbus_method(method_name="DeleteSubnet", input_signature="q")
    def delete_subnet(self, net_index: int):
        """
        This method is used by the application that to delete a subnet.

        The net_index parameter is a 12-bit value (0x001-0xFFF)
        specifying which net key to delete. The primary net key (0x000)
        may not be deleted.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method(method_name="SetKeyPhase", input_signature="qy")
    def set_key_phase(self, net_index: int, phase: int):
        """
        to CompleteAppKeyUpdate() on all app keys that have been
        updated during the procedure prior to setting phase 3.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which subnet phase to set.

        The phase parameter is used to cycle the local key database
        through the phases as defined by the Mesh Profile Specification.
        Allowed values:
            0 - Cancel Key Refresh (May only be called from Phase 1,
                and should never be called once the new key has
                started propagating)
            1 - Invalid Argument (see NetKeyUpdate method)
            2 - Go to Phase 2 (May only be called from Phase 1)
            3 - Complete Key Refresh procedure (May only be called
                from Phase 2)

        This call affects the local bluetooth-meshd key database only.
        It is the responsibility of the application to maintain the key
        refresh phases per the Mesh Profile Specification.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method(method_name="CreateAppKey", input_signature="qq")
    def create_app_key(self, net_index: int, app_index: int):
        """
        This method is used by the application to generate and add a new
        application key.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to bind the application key to.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to add.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method(method_name="ImportAppKey", input_signature="qqay")
    def import_app_key(self, net_index: int, app_index: int, app_key: List[int]):
        """
        This method is used by the application to add an application
        key, that was originally generated by a remote Config Client.

        The net_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which net key to bind the application key to.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to import.

        The app_key parameter is the 16-byte value of the key being
        imported.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.AlreadyExists
            org.bluez.mesh.Error.DoesNotExist
        """
        raise NotImplementedError

    @dbus_method(method_name="UpdateAppKey", input_signature="q")
    def update_app_key(self, app_index: int):
        """
        This method is used by the application to generate a new
        application key.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to update. Note that the subnet that
        the key is bound to must exist and be in Phase 1.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
            org.bluez.mesh.Error.DoesNotExist
            org.bluez.mesh.Error.InProgress
        """
        raise NotImplementedError

    @dbus_method(method_name="DeleteAppKey", input_signature="q")
    def delete_app_key(self, app_index: int):
        """
        This method is used by the application to delete an application
        key.

        The app_index parameter is a 12-bit value (0x000-0xFFF)
        specifying which app key to delete.

        This call affects the local bluetooth-meshd key database only.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method(method_name="ImportRemoteNode", input_signature="qyay")
    def import_remote_node(self, primary: int, count: int, device_key: List[int]):
        """
        This method is used by the application to import a remote node
        that has been provisioned by an external process.

        The primary parameter specifies the unicast address of the
        the node being imported.

        The count parameter specifies the number of elements that are
        assigned to this remote node.

        The device_key parameter is the access layer key that will be
        used to decrypt privileged messages from this remote node.

        This call affects the local bluetooth-meshd key database only.

        It is an error to call this with address range overlapping
        with local element addresses.

        PossibleErrors:
            org.bluez.mesh.Error.Failed
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method(method_name="DeleteRemoteNode", input_signature="qy")
    def delete_remote_node(self, primary: int, count: int):
        """
        This method is used by the application to delete a remote node
        from the local device key database.

        The primary parameter specifies the unicast address of the
        the node being deleted.

        The count parameter specifies the number of elements that were
        assigned to the remote node.

        This call affects the local bluetooth-meshd key database only.

        It is an error to call this with address range overlapping
        with local element addresses.

        PossibleErrors:
            org.bluez.mesh.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method(method_name="ExportKeys", input_signature="")
    def export_keys(self) -> Tuple[List[Tuple[int, List[int], Dict[str, Tuple[str, Any]]]], List[Tuple[int, List[int]]]]:
        """
        This method is used by the application to export information
        about network keys, application keys and device keys present
        in the local key database.

        dict
            A dictionary that contains information for the keys
            stored in the keyring with the following keys defined:

            NetKeys:
                array{struct} net_keys:

                uint16 index
                    Subnet index

                array{byte}[16] key

                dict:
                    A dictionary that contains optional
                    key info with the following keys
                    defined:

                    uint8 Phase
                        Key Refresh phase of the subnet

                    array{byte}[16] OldKey

                    array{struct} AppKeys:

                        uint16 index

                            Application key index

                        array{byte}[16] key

                        dict:
                            A dictionary of optional
                            key info with the
                            following keys defined:

                            array{byte}[16] OldKey

            DevKeys:
                array{struct} dev_keys:

                Device Key information for known remote
                nodes in the configured Mesh network

                uint16 unicast

                    Unicast address of the node's primary
                    element

                array{byte}[16] key
        """
        raise NotImplementedError


