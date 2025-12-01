import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class LEAdvertisement1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.LEAdvertisement1"):
    """
    Advertising packets are structured data which is broadcast on the LE Advertising
    channels and available for all devices in range.  Because of the limited space
    available in LE Advertising packets, each packet's contents must be carefully
    controlled.

    **bluetoothd(8)** acts as a store for the Advertisement Data which is meant to
    be sent. It constructs the correct Advertisement Data from the structured
    data and configured the kernel to send the correct advertisement.
    """

    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusNoReplyFlag)
    async def release(self):
        """
        This method gets called when the **bluetoothd(8)** removes the Advertisement.

        A client can use it to do cleanup tasks. There is no need to call
        **UnregisterAdvertisement()** because when this method gets called it has
        already been unregistered.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Determines the type of advertising packet requested.

        Possible values:

        :"broadcast":
        :"peripheral":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ServiceUUIDs", property_signature="as")
    def service_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service UUID" field of the Advertising Data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ManufacturerData", property_signature="a{qv}")
    def manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer Data fields to include in the Advertising Data.

        Keys are the Manufacturer ID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SolicitUUIDs", property_signature="as")
    def solicit_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service Solicitation" field of the Advertising
        Data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ServiceData", property_signature="a{sv}")
    def service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service Data elements to include in the Advertising Data.

        The keys are the UUID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Data", property_signature="a{yv}")
    def data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Advertising Data to include.

        Key is the advertising type and value is the data as byte array.

        Note: Types already handled by other properties shall not be used.

        Possible values:

        :<type>:

        	<byte array>

        Example:
        	<Transport Discovery> <Organization Flags...>
        	0x26                   0x01         0x01...
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ScanResponseServiceUUIDs", property_signature="as")
    def scan_response_service_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service UUID" field of the Scan Response Data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ScanResponseManufacturerData", property_signature="a{qv}")
    def scan_response_manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer Data fields to include in the Scan Response Data.

        Keys are the Manufacturer ID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ScanResponseSolicitUUIDs", property_signature="as")
    def scan_response_solicit_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service Solicitation" field of the Scan
        Response Data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ScanResponseServiceData", property_signature="a{sv}")
    def scan_response_service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service Data elements to include in the Scan Response Data.

        The keys are the UUID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ScanResponseData", property_signature="a{yv}")
    def scan_response_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Scan Response Data to include.

        Key is the advertising type and value is the data as byte array.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Discoverable", property_signature="b")
    def discoverable(self) -> bool:
        """
        Advertise as general discoverable. When present this will override adapter
        Discoverable property.

        Note: This property shall not be set when **Type** is set to "broadcast".
        """
        raise NotImplementedError

    @dbus_property_async(property_name="DiscoverableTimeout", property_signature="q")
    def discoverable_timeout(self) -> int:
        """
        The discoverable timeout in seconds. A value of zero means that the timeout is
        disabled and it will stay in discoverable/limited mode forever.

        Note: This property shall not be set when **Type** is set to "broadcast".
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Includes", property_signature="as")
    def includes(self) -> List[str]:
        """
        List of features to be included in the advertising packet.

        Possible values:

        See **org.bluez.LEAdvertisingManager(5)** **SupportedIncludes** property.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="LocalName", property_signature="s")
    def local_name(self) -> str:
        """
        Local name to be used in the advertising report. If the string is too big to
        fit into the packet it will be truncated.

        If this property is available 'local-name' cannot be present in the
        **Includes**.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Appearance", property_signature="q")
    def appearance(self) -> int:
        """
        Appearance to be used in the advertising report.

        Possible values: as found on GAP Service.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Duration", property_signature="q")
    def duration(self) -> int:
        """
        Rotation duration of the advertisement in seconds.

        If there are other applications advertising no duration is set the default is
        2 seconds.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Timeout", property_signature="q")
    def timeout(self) -> int:
        """
        Timeout of the advertisement in seconds. This defines the lifetime of the
        advertisement.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SecondaryChannel", property_signature="s")
    def secondary_channel(self) -> str:
        """
        Secondary channel to be used.

        Primary channel is always set to "1M" except when "Coded" is set.

        Possible value:

        :"1M" (default):
        :"2M":
        :"Coded":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="MinInterval", property_signature="u")
    def min_interval(self) -> int:
        """
        Minimum advertising interval to be used by the advertising set, in milliseconds.

        Acceptable values are in the range [20ms, 10,485s].

        If the provided MinInterval is larger than the provided MaxInterval, the
        registration will return failure.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="MaxInterval", property_signature="u")
    def max_interval(self) -> int:
        """
        Maximum advertising interval to be used by the advertising set, in milliseconds.

        Acceptable values are in the range [20ms, 10,485s].

        If the provided MinInterval is larger than the provided MaxInterval, the
        registration will return failure.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="TxPower", property_signature="n")
    def tx_power(self) -> int:
        """
        Requested transmission power of this advertising set.

        The provided value is used only if the "CanSetTxPower" feature is enabled on the
        **org.bluez.LEAdvertisingManager(5)**.

        Values must be in range [-127 to +20], where units are in dBm.
        """
        raise NotImplementedError


class LEAdvertisement1Interface(DbusInterfaceCommon, interface_name="org.bluez.LEAdvertisement1"):
    """
    Advertising packets are structured data which is broadcast on the LE Advertising
    channels and available for all devices in range.  Because of the limited space
    available in LE Advertising packets, each packet's contents must be carefully
    controlled.

    **bluetoothd(8)** acts as a store for the Advertisement Data which is meant to
    be sent. It constructs the correct Advertisement Data from the structured
    data and configured the kernel to send the correct advertisement.
    """

    @dbus_method(method_name="Release", input_signature="", flags=sdbus.DbusNoReplyFlag)
    def release(self):
        """
        This method gets called when the **bluetoothd(8)** removes the Advertisement.

        A client can use it to do cleanup tasks. There is no need to call
        **UnregisterAdvertisement()** because when this method gets called it has
        already been unregistered.
        """
        raise NotImplementedError


    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Determines the type of advertising packet requested.

        Possible values:

        :"broadcast":
        :"peripheral":
        """
        raise NotImplementedError

    @dbus_property(property_name="ServiceUUIDs", property_signature="as")
    def service_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service UUID" field of the Advertising Data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ManufacturerData", property_signature="a{qv}")
    def manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer Data fields to include in the Advertising Data.

        Keys are the Manufacturer ID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property(property_name="SolicitUUIDs", property_signature="as")
    def solicit_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service Solicitation" field of the Advertising
        Data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ServiceData", property_signature="a{sv}")
    def service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service Data elements to include in the Advertising Data.

        The keys are the UUID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property(property_name="Data", property_signature="a{yv}")
    def data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Advertising Data to include.

        Key is the advertising type and value is the data as byte array.

        Note: Types already handled by other properties shall not be used.

        Possible values:

        :<type>:

        	<byte array>

        Example:
        	<Transport Discovery> <Organization Flags...>
        	0x26                   0x01         0x01...
        """
        raise NotImplementedError

    @dbus_property(property_name="ScanResponseServiceUUIDs", property_signature="as")
    def scan_response_service_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service UUID" field of the Scan Response Data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ScanResponseManufacturerData", property_signature="a{qv}")
    def scan_response_manufacturer_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Manufacturer Data fields to include in the Scan Response Data.

        Keys are the Manufacturer ID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ScanResponseSolicitUUIDs", property_signature="as")
    def scan_response_solicit_uuids(self) -> List[str]:
        """
        List of UUIDs to include in the "Service Solicitation" field of the Scan
        Response Data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ScanResponseServiceData", property_signature="a{sv}")
    def scan_response_service_data(self) -> Dict[str, Tuple[str, Any]]:
        """
        Service Data elements to include in the Scan Response Data.

        The keys are the UUID to associate with the data.
        """
        raise NotImplementedError

    @dbus_property(property_name="ScanResponseData", property_signature="a{yv}")
    def scan_response_data(self) -> Dict[int, Tuple[str, Any]]:
        """
        Scan Response Data to include.

        Key is the advertising type and value is the data as byte array.
        """
        raise NotImplementedError

    @dbus_property(property_name="Discoverable", property_signature="b")
    def discoverable(self) -> bool:
        """
        Advertise as general discoverable. When present this will override adapter
        Discoverable property.

        Note: This property shall not be set when **Type** is set to "broadcast".
        """
        raise NotImplementedError

    @dbus_property(property_name="DiscoverableTimeout", property_signature="q")
    def discoverable_timeout(self) -> int:
        """
        The discoverable timeout in seconds. A value of zero means that the timeout is
        disabled and it will stay in discoverable/limited mode forever.

        Note: This property shall not be set when **Type** is set to "broadcast".
        """
        raise NotImplementedError

    @dbus_property(property_name="Includes", property_signature="as")
    def includes(self) -> List[str]:
        """
        List of features to be included in the advertising packet.

        Possible values:

        See **org.bluez.LEAdvertisingManager(5)** **SupportedIncludes** property.
        """
        raise NotImplementedError

    @dbus_property(property_name="LocalName", property_signature="s")
    def local_name(self) -> str:
        """
        Local name to be used in the advertising report. If the string is too big to
        fit into the packet it will be truncated.

        If this property is available 'local-name' cannot be present in the
        **Includes**.
        """
        raise NotImplementedError

    @dbus_property(property_name="Appearance", property_signature="q")
    def appearance(self) -> int:
        """
        Appearance to be used in the advertising report.

        Possible values: as found on GAP Service.
        """
        raise NotImplementedError

    @dbus_property(property_name="Duration", property_signature="q")
    def duration(self) -> int:
        """
        Rotation duration of the advertisement in seconds.

        If there are other applications advertising no duration is set the default is
        2 seconds.
        """
        raise NotImplementedError

    @dbus_property(property_name="Timeout", property_signature="q")
    def timeout(self) -> int:
        """
        Timeout of the advertisement in seconds. This defines the lifetime of the
        advertisement.
        """
        raise NotImplementedError

    @dbus_property(property_name="SecondaryChannel", property_signature="s")
    def secondary_channel(self) -> str:
        """
        Secondary channel to be used.

        Primary channel is always set to "1M" except when "Coded" is set.

        Possible value:

        :"1M" (default):
        :"2M":
        :"Coded":
        """
        raise NotImplementedError

    @dbus_property(property_name="MinInterval", property_signature="u")
    def min_interval(self) -> int:
        """
        Minimum advertising interval to be used by the advertising set, in milliseconds.

        Acceptable values are in the range [20ms, 10,485s].

        If the provided MinInterval is larger than the provided MaxInterval, the
        registration will return failure.
        """
        raise NotImplementedError

    @dbus_property(property_name="MaxInterval", property_signature="u")
    def max_interval(self) -> int:
        """
        Maximum advertising interval to be used by the advertising set, in milliseconds.

        Acceptable values are in the range [20ms, 10,485s].

        If the provided MinInterval is larger than the provided MaxInterval, the
        registration will return failure.
        """
        raise NotImplementedError

    @dbus_property(property_name="TxPower", property_signature="n")
    def tx_power(self) -> int:
        """
        Requested transmission power of this advertising set.

        The provided value is used only if the "CanSetTxPower" feature is enabled on the
        **org.bluez.LEAdvertisingManager(5)**.

        Values must be in range [-127 to +20], where units are in dBm.
        """
        raise NotImplementedError


