import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Device1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Device1"):
    @dbus_method_async(method_name="Connect", input_signature="", result_signature="", input_args_names=())
    async def connect(self):
        """
        Connects all profiles the remote device supports that can be connected to and
        have been flagged as auto-connectable. If only subset of profiles is already
        connected it will try to connect currently disconnected ones.

        If at least one profile was connected successfully this method will indicate
        success.

        For dual-mode devices only one bearer is connected at time, the conditions are
        in the following order:

        1. Connect the disconnected bearer if already connected.

        2. Connect first the bonded bearer. If no bearers are bonded or both are skip
           and check latest seen bearer.

        3. Connect last used bearer, in case the timestamps are the same BR/EDR
           takes precedence, or in case **PreferredBearer** has been set to a specific
           bearer then that is used instead.

        Possible errors:

        :org.bluez.Error.NotReady:
        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.AlreadyConnected:
        :org.bluez.Error.BREDR.ProfileUnavailable:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Disconnect", input_signature="", result_signature="", input_args_names=())
    async def disconnect(self):
        """
        Disconnects all connected profiles and then terminates low-level ACL connection.

        ACL connection will be terminated even if some profiles were not disconnected
        properly e.g. due to misbehaving device.

        This method can be also used to cancel a preceding Connect call before a reply
        to it has been received.

        For non-trusted devices connected over LE bearer calling this method will
        disable incoming connections until Connect method is called again.

        Possible errors:

        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ConnectProfile", input_signature="s", result_signature="", input_args_names=("uuid",))
    async def connect_profile(self, uuid: str):
        """
        Connects a specific profile of this device. The UUID provided is the remote
        service UUID for the profile.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotAvailable:
        :org.bluez.Error.NotReady:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DisconnectProfile", input_signature="s", result_signature="", input_args_names=("uuid",))
    async def disconnect_profile(self, uuid: str):
        """
        Disconnects a specific profile of this device. The profile needs to be
        registered client profile.

        There is no connection tracking for a profile, so as long as the profile is
        registered this will always succeed.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Pair", input_signature="", result_signature="", input_args_names=())
    async def pair(self):
        """
        Connects to the remote device and initiate pairing procedure then proceed with
        service discovery.

        If the application has registered its own agent, then that specific agent will
        be used. Otherwise it will use the default agent.

        Only for applications like a pairing wizard it would make sense to have its own
        agent. In almost all other cases the default agent will handle this just fine.

        In case there is no application agent and also no default agent present, this
        method will fail.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.AuthenticationCanceled:
        :org.bluez.Error.AuthenticationFailed:
        :org.bluez.Error.AuthenticationRejected:
        :org.bluez.Error.AuthenticationTimeout:
        :org.bluez.Error.ConnectionAttemptFailed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CancelPairing", input_signature="", result_signature="", input_args_names=())
    async def cancel_pairing(self):
        """
        Cancels a pairing operation initiated by the **Pair** method.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetServiceRecords", input_signature="", result_signature="aay", input_args_names=())
    async def get_service_records(self) -> List[List[int]]:
        """
        Returns all currently known BR/EDR service records for the device. Each
        individual byte array represents a raw SDP record, as defined by the Bluetooth
        Service Discovery Protocol specification.

        This method is intended to be only used by compatibility layers like Wine, that
        need to provide access to raw SDP records to support foreign Bluetooth APIs.

        General applications should instead use the Profile API for services-related
        functionality.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.NotReady:
        :org.bluez.Error.NotConnected:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Address", property_signature="s")
    def address(self) -> str:
        """
        The Bluetooth device address of the remote device.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="AddressType", property_signature="s")
    def address_type(self) -> str:
        """
        The Bluetooth device Address Type. For dual-mode and BR/EDR only devices this
        defaults to "public". Single mode LE devices may have either value.

        If remote device uses privacy than before pairing this represents address type
        used for connection and Identity Address after pairing.

        Possible values:

        :"public":

        	Public address

        :"random":

        	Random address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        The Bluetooth remote name.

        This value is only present for completeness. It is better to always use the
        **Alias** property when displaying the devices name.

        If the **Alias** property is unset, it will reflect this value which makes it
        more convenient.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Icon", property_signature="s")
    def icon(self) -> str:
        """
        Proposed icon name according to the freedesktop.org icon naming specification.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Class", property_signature="u")
    def class_(self) -> int:
        """
        The Bluetooth class of device of the remote device.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Appearance", property_signature="q")
    def appearance(self) -> int:
        """
        External appearance of device, as found on GAP service.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="UUIDs", property_signature="as")
    def uuids(self) -> List[str]:
        """
        List of 128-bit UUIDs that represents the available remote services.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Paired", property_signature="b")
    def paired(self) -> bool:
        """
        Indicates if the remote device is paired. Paired means the pairing process where
        devices exchange the information to establish an encrypted connection has been
        completed.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Bonded", property_signature="b")
    def bonded(self) -> bool:
        """
        Indicates if the remote device is bonded. Bonded means the information exchanged
        on pairing process has been stored and will be persisted.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if the remote device is currently connected.

        A PropertiesChanged signal indicate changes to this status.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Trusted", property_signature="b")
    def trusted(self) -> bool:
        """
        Indicates if the remote is seen as trusted.

        This setting can be changed by the application.
        """
        raise NotImplementedError

    @trusted.setter
    def trusted_set(self, value: bool):
        '''
        The setter method for `trusted`. DO NOT USE IT DIRECTLY,
        use `await instance.trusted.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Blocked", property_signature="b")
    def blocked(self) -> bool:
        """
        If set to true any incoming connections from the device will be immediately
        rejected.

        Any device drivers will also be removed and no new ones will be probed as long
        as the device is blocked.
        """
        raise NotImplementedError

    @blocked.setter
    def blocked_set(self, value: bool):
        '''
        The setter method for `blocked`. DO NOT USE IT DIRECTLY,
        use `await instance.blocked.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="WakeAllowed", property_signature="b")
    def wake_allowed(self) -> bool:
        """
        If set to true this device will be allowed to wake the host from system suspend.
        """
        raise NotImplementedError

    @wake_allowed.setter
    def wake_allowed_set(self, value: bool):
        '''
        The setter method for `wake_allowed`. DO NOT USE IT DIRECTLY,
        use `await instance.wake_allowed.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Alias", property_signature="s")
    def alias(self) -> str:
        """
        The name alias for the remote device. The alias can be used to have a different
        friendly name for the remote device.

        In case no alias is set, it will return the remote device name. Setting an empty
        string as alias will convert it back to the remote device name.

        When resetting the alias with an empty string, the property will default back to
        the remote name.
        """
        raise NotImplementedError

    @alias.setter
    def alias_set(self, value: str):
        '''
        The setter method for `alias`. DO NOT USE IT DIRECTLY,
        use `await instance.alias.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Adapter", property_signature="o")
    def adapter(self) -> str:
        """
        The object path of the adapter the device belongs to.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="LegacyPairing", property_signature="b")
    def legacy_pairing(self) -> bool:
        """
        Set to true if the device only supports the pre-2.1 pairing mechanism.

        This property is useful during device discovery to anticipate whether legacy or
        simple pairing will occur if pairing is initiated.

        Note that this property can exhibit false-positives in the case of Bluetooth 2.1
        (or newer) devices that have disabled Extended Inquiry Response support.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="CablePairing", property_signature="b")
    def cable_pairing(self) -> bool:
        """
        Set to true if the device was cable paired and it doesn't support the canonical
        bonding with encryption, e.g. the Sixaxis gamepad.

        If true, BlueZ will establish a connection without enforcing encryption.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Modalias", property_signature="s")
    def modalias(self) -> str:
        """
        Remote Device ID information in modalias format used by the kernel and udev.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="RSSI", property_signature="n")
    def rssi(self) -> int:
        """
        Received Signal Strength Indicator of the remote device (inquiry or
        advertising).
        """
        raise NotImplementedError

    @dbus_property_async(property_name="TxPower", property_signature="n")
    def tx_power(self) -> int:
        """
        Advertised transmitted power level (inquiry or advertising).
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ManufacturerData", property_signature="a{qv}")
    def manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer specific advertisement data. Keys are 16 bits Manufacturer ID
        followed by its byte array value.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ServiceData", property_signature="a{sv}")
    def service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service advertisement data. Keys are the UUIDs in string format followed by its
        byte array value.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ServicesResolved", property_signature="b")
    def services_resolved(self) -> bool:
        """
        Indicate whether or not service discovery has been resolved.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="AdvertisingFlags", property_signature="ay")
    def advertising_flags(self) -> List[int]:
        """
        The Advertising Data Flags of the remote device.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="AdvertisingData", property_signature="a{yv}")
    def advertising_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        The Advertising Data of the remote device. Keys are 1 byte AD Type followed by
        data as byte array.

        Note: Only types considered safe to be handled by application are exposed.

        Possible values:

        :<type>:

        	<byte array>

        Example:

        	<Transport Discovery> <Organization Flags...>
        	0x26                   0x01         0x01...
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Sets", property_signature="a{oa{sv}}")
    def sets(self) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        The object paths of the sets the device belongs to followed by a dictionary
        which can contain the following:

        :byte Rank:

        	Rank of the device in the Set.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="PreferredBearer", property_signature="s")
    def preferred_bearer(self) -> str:
        """
        Indicate the preferred bearer when initiating a connection, only available for
        dual-mode devices.

        When changing from "bredr" to "le" the device will be removed from the
        'auto-connect' list so it won't automatically be connected when advertising.

        Note: Changes only take effect when the device is disconnected.

        Possible values:

        :"last-used":

        	Connect to last used bearer first. Default.

        :"bredr":

        	Connect to BR/EDR first.

        :"le":

        	Connect to LE first.

        :"last-seen":

        	Connect to last seen bearer first.
        """
        raise NotImplementedError

    @preferred_bearer.setter
    def preferred_bearer_set(self, value: str):
        '''
        The setter method for `preferred_bearer`. DO NOT USE IT DIRECTLY,
        use `await instance.preferred_bearer.set_async(value)` instead.
        '''
        raise NotImplementedError


    @dbus_signal_async(signal_name="Disconnected", signal_signature="ss")
    def disconnected(self) -> Tuple[str, str]:
        """
        This signal is launched when a device is disconnected, with the reason of the
        disconnection.

        This could be used by client application, depending on internal policy, to try
        to reconnect to the device in case of timeout or unknown disconnection, or to
        try to connect to another device.

        Possible reasons:

        :org.bluez.Reason.Unknown:

        :org.bluez.Reason.Timeout:

        	Connection timeout.

        	The link supervision timeout has expired for a connection or the
        	synchronization timeout has expired for a broadcast.

        :org.bluez.Reason.Local:

        	Connection terminated by local host.

        	The local device terminated the connection, terminated synchronization
        	with a broadcaster, or terminated broadcasting packets.

        :org.bluez.Reason.Remote:

        	Connection terminated by remote host.

        	This disconnection can be due to:

        	- the user on the remote device either terminated the connection or
        	  stopped broadcasting packets,

        	- the remote device terminated the connection because of low
        	  resources,

        	- the remote device terminated the connection because the device is
        	  about to power off.

        :org.bluez.Reason.Authentication:

        	Connection terminated due to an authentication failure.

        :org.bluez.Reason.Suspend:

        	Connection terminated by local host for suspend.
        """
        raise NotImplementedError


class Device1Interface(DbusInterfaceCommon, interface_name="org.bluez.Device1"):
    @dbus_method(method_name="Connect", input_signature="")
    def connect(self):
        """
        Connects all profiles the remote device supports that can be connected to and
        have been flagged as auto-connectable. If only subset of profiles is already
        connected it will try to connect currently disconnected ones.

        If at least one profile was connected successfully this method will indicate
        success.

        For dual-mode devices only one bearer is connected at time, the conditions are
        in the following order:

        1. Connect the disconnected bearer if already connected.

        2. Connect first the bonded bearer. If no bearers are bonded or both are skip
           and check latest seen bearer.

        3. Connect last used bearer, in case the timestamps are the same BR/EDR
           takes precedence, or in case **PreferredBearer** has been set to a specific
           bearer then that is used instead.

        Possible errors:

        :org.bluez.Error.NotReady:
        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.AlreadyConnected:
        :org.bluez.Error.BREDR.ProfileUnavailable:
        """
        raise NotImplementedError

    @dbus_method(method_name="Disconnect", input_signature="")
    def disconnect(self):
        """
        Disconnects all connected profiles and then terminates low-level ACL connection.

        ACL connection will be terminated even if some profiles were not disconnected
        properly e.g. due to misbehaving device.

        This method can be also used to cancel a preceding Connect call before a reply
        to it has been received.

        For non-trusted devices connected over LE bearer calling this method will
        disable incoming connections until Connect method is called again.

        Possible errors:

        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError

    @dbus_method(method_name="ConnectProfile", input_signature="s")
    def connect_profile(self, uuid: str):
        """
        Connects a specific profile of this device. The UUID provided is the remote
        service UUID for the profile.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotAvailable:
        :org.bluez.Error.NotReady:
        """
        raise NotImplementedError

    @dbus_method(method_name="DisconnectProfile", input_signature="s")
    def disconnect_profile(self, uuid: str):
        """
        Disconnects a specific profile of this device. The profile needs to be
        registered client profile.

        There is no connection tracking for a profile, so as long as the profile is
        registered this will always succeed.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.NotSupported:
        """
        raise NotImplementedError

    @dbus_method(method_name="Pair", input_signature="")
    def pair(self):
        """
        Connects to the remote device and initiate pairing procedure then proceed with
        service discovery.

        If the application has registered its own agent, then that specific agent will
        be used. Otherwise it will use the default agent.

        Only for applications like a pairing wizard it would make sense to have its own
        agent. In almost all other cases the default agent will handle this just fine.

        In case there is no application agent and also no default agent present, this
        method will fail.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.Failed:
        :org.bluez.Error.AlreadyExists:
        :org.bluez.Error.AuthenticationCanceled:
        :org.bluez.Error.AuthenticationFailed:
        :org.bluez.Error.AuthenticationRejected:
        :org.bluez.Error.AuthenticationTimeout:
        :org.bluez.Error.ConnectionAttemptFailed:
        """
        raise NotImplementedError

    @dbus_method(method_name="CancelPairing", input_signature="")
    def cancel_pairing(self):
        """
        Cancels a pairing operation initiated by the **Pair** method.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="GetServiceRecords", input_signature="")
    def get_service_records(self) -> List[List[int]]:
        """
        Returns all currently known BR/EDR service records for the device. Each
        individual byte array represents a raw SDP record, as defined by the Bluetooth
        Service Discovery Protocol specification.

        This method is intended to be only used by compatibility layers like Wine, that
        need to provide access to raw SDP records to support foreign Bluetooth APIs.

        General applications should instead use the Profile API for services-related
        functionality.

        Possible errors:

        :org.bluez.Error.Failed:
        :org.bluez.Error.NotReady:
        :org.bluez.Error.NotConnected:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property(property_name="Address", property_signature="s")
    def address(self) -> str:
        """
        The Bluetooth device address of the remote device.
        """
        raise NotImplementedError

    @dbus_property(property_name="AddressType", property_signature="s")
    def address_type(self) -> str:
        """
        The Bluetooth device Address Type. For dual-mode and BR/EDR only devices this
        defaults to "public". Single mode LE devices may have either value.

        If remote device uses privacy than before pairing this represents address type
        used for connection and Identity Address after pairing.

        Possible values:

        :"public":

        	Public address

        :"random":

        	Random address
        """
        raise NotImplementedError

    @dbus_property(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        The Bluetooth remote name.

        This value is only present for completeness. It is better to always use the
        **Alias** property when displaying the devices name.

        If the **Alias** property is unset, it will reflect this value which makes it
        more convenient.
        """
        raise NotImplementedError

    @dbus_property(property_name="Icon", property_signature="s")
    def icon(self) -> str:
        """
        Proposed icon name according to the freedesktop.org icon naming specification.
        """
        raise NotImplementedError

    @dbus_property(property_name="Class", property_signature="u")
    def class_(self) -> int:
        """
        The Bluetooth class of device of the remote device.
        """
        raise NotImplementedError

    @dbus_property(property_name="Appearance", property_signature="q")
    def appearance(self) -> int:
        """
        External appearance of device, as found on GAP service.
        """
        raise NotImplementedError

    @dbus_property(property_name="UUIDs", property_signature="as")
    def uuids(self) -> List[str]:
        """
        List of 128-bit UUIDs that represents the available remote services.
        """
        raise NotImplementedError

    @dbus_property(property_name="Paired", property_signature="b")
    def paired(self) -> bool:
        """
        Indicates if the remote device is paired. Paired means the pairing process where
        devices exchange the information to establish an encrypted connection has been
        completed.
        """
        raise NotImplementedError

    @dbus_property(property_name="Bonded", property_signature="b")
    def bonded(self) -> bool:
        """
        Indicates if the remote device is bonded. Bonded means the information exchanged
        on pairing process has been stored and will be persisted.
        """
        raise NotImplementedError

    @dbus_property(property_name="Connected", property_signature="b")
    def connected(self) -> bool:
        """
        Indicates if the remote device is currently connected.

        A PropertiesChanged signal indicate changes to this status.
        """
        raise NotImplementedError

    @dbus_property(property_name="Trusted", property_signature="b")
    def trusted(self) -> bool:
        """
        Indicates if the remote is seen as trusted.

        This setting can be changed by the application.
        """
        raise NotImplementedError

    @dbus_property(property_name="Blocked", property_signature="b")
    def blocked(self) -> bool:
        """
        If set to true any incoming connections from the device will be immediately
        rejected.

        Any device drivers will also be removed and no new ones will be probed as long
        as the device is blocked.
        """
        raise NotImplementedError

    @dbus_property(property_name="WakeAllowed", property_signature="b")
    def wake_allowed(self) -> bool:
        """
        If set to true this device will be allowed to wake the host from system suspend.
        """
        raise NotImplementedError

    @dbus_property(property_name="Alias", property_signature="s")
    def alias(self) -> str:
        """
        The name alias for the remote device. The alias can be used to have a different
        friendly name for the remote device.

        In case no alias is set, it will return the remote device name. Setting an empty
        string as alias will convert it back to the remote device name.

        When resetting the alias with an empty string, the property will default back to
        the remote name.
        """
        raise NotImplementedError

    @dbus_property(property_name="Adapter", property_signature="o")
    def adapter(self) -> str:
        """
        The object path of the adapter the device belongs to.
        """
        raise NotImplementedError

    @dbus_property(property_name="LegacyPairing", property_signature="b")
    def legacy_pairing(self) -> bool:
        """
        Set to true if the device only supports the pre-2.1 pairing mechanism.

        This property is useful during device discovery to anticipate whether legacy or
        simple pairing will occur if pairing is initiated.

        Note that this property can exhibit false-positives in the case of Bluetooth 2.1
        (or newer) devices that have disabled Extended Inquiry Response support.
        """
        raise NotImplementedError

    @dbus_property(property_name="CablePairing", property_signature="b")
    def cable_pairing(self) -> bool:
        """
        Set to true if the device was cable paired and it doesn't support the canonical
        bonding with encryption, e.g. the Sixaxis gamepad.

        If true, BlueZ will establish a connection without enforcing encryption.
        """
        raise NotImplementedError

    @dbus_property(property_name="Modalias", property_signature="s")
    def modalias(self) -> str:
        """
        Remote Device ID information in modalias format used by the kernel and udev.
        """
        raise NotImplementedError

    @dbus_property(property_name="RSSI", property_signature="n")
    def rssi(self) -> int:
        """
        Received Signal Strength Indicator of the remote device (inquiry or
        advertising).
        """
        raise NotImplementedError

    @dbus_property(property_name="TxPower", property_signature="n")
    def tx_power(self) -> int:
        """
        Advertised transmitted power level (inquiry or advertising).
        """
        raise NotImplementedError

    @dbus_property(property_name="ManufacturerData", property_signature="a{qv}")
    def manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer specific advertisement data. Keys are 16 bits Manufacturer ID
        followed by its byte array value.
        """
        raise NotImplementedError

    @dbus_property(property_name="ServiceData", property_signature="a{sv}")
    def service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service advertisement data. Keys are the UUIDs in string format followed by its
        byte array value.
        """
        raise NotImplementedError

    @dbus_property(property_name="ServicesResolved", property_signature="b")
    def services_resolved(self) -> bool:
        """
        Indicate whether or not service discovery has been resolved.
        """
        raise NotImplementedError

    @dbus_property(property_name="AdvertisingFlags", property_signature="ay")
    def advertising_flags(self) -> List[int]:
        """
        The Advertising Data Flags of the remote device.
        """
        raise NotImplementedError

    @dbus_property(property_name="AdvertisingData", property_signature="a{yv}")
    def advertising_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        The Advertising Data of the remote device. Keys are 1 byte AD Type followed by
        data as byte array.

        Note: Only types considered safe to be handled by application are exposed.

        Possible values:

        :<type>:

        	<byte array>

        Example:

        	<Transport Discovery> <Organization Flags...>
        	0x26                   0x01         0x01...
        """
        raise NotImplementedError

    @dbus_property(property_name="Sets", property_signature="a{oa{sv}}")
    def sets(self) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        The object paths of the sets the device belongs to followed by a dictionary
        which can contain the following:

        :byte Rank:

        	Rank of the device in the Set.
        """
        raise NotImplementedError

    @dbus_property(property_name="PreferredBearer", property_signature="s")
    def preferred_bearer(self) -> str:
        """
        Indicate the preferred bearer when initiating a connection, only available for
        dual-mode devices.

        When changing from "bredr" to "le" the device will be removed from the
        'auto-connect' list so it won't automatically be connected when advertising.

        Note: Changes only take effect when the device is disconnected.

        Possible values:

        :"last-used":

        	Connect to last used bearer first. Default.

        :"bredr":

        	Connect to BR/EDR first.

        :"le":

        	Connect to LE first.

        :"last-seen":

        	Connect to last seen bearer first.
        """
        raise NotImplementedError


