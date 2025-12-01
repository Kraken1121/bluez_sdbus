import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class LEAdvertisingManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.LEAdvertisingManager1"):
    @dbus_method_async(method_name="RegisterAdvertisement", input_signature="oa{sv}", result_signature="", input_args_names=("advertisement","options",))
    async def register_advertisement(self, advertisement: str, options: Dict[str, Tuple[str, Any]]):
        """
        Registers an advertisement object to be sent over the LE Advertising channel.

        The service must implement **org.bluez.LEAdvertisement(5)** interface.

        Possible errors:

        :org.bluez.Error.InvalidArguments:

        	Indicates that the object has invalid or conflicting properties.

        :org.bluez.Error.AlreadyExists:

        	Indicates the object is already registered.

        :org.bluez.Error.InvalidLength:

        	Indicates that the data provided generates a data packet which is too
        	long.

        :org.bluez.Error.NotPermitted:

        	Indicates the maximum number of advertisement instances has been
        	reached.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterAdvertisement", input_signature="o", result_signature="", input_args_names=("advertisement",))
    async def unregister_advertisement(self, advertisement: str):
        """
        Unregisters an advertisement that has been previously registered using
        **RegisterAdvertisement()**.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="ActiveInstances", property_signature="y")
    def active_instances(self) -> int:
        """
        Number of active advertising instances.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedInstances", property_signature="y")
    def supported_instances(self) -> int:
        """
        Number of available advertising instances.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedIncludes", property_signature="as")
    def supported_includes(self) -> List[str]:
        """
        List of supported system includes.

        Possible values:

        :"tx-power":
        :"appearance":
        :"local-name":
        :"rsi":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedSecondaryChannels", property_signature="as")
    def supported_secondary_channels(self) -> List[str]:
        """
        List of supported Secondary channels. Secondary channels can be used to
        advertise with the corresponding PHY.

        Possible values:

        :"1M":
        :"2M":
        :"Coded":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedCapabilities", property_signature="a{sv}")
    def supported_capabilities(self) -> Dict[str, Tuple[str, Any]]:
        """
        Enumerates Advertising-related controller capabilities useful to the client.

        Possible Values:

        :byte MaxAdvLen:

        	Max advertising data length

        :byte MaxScnRspLen:

        	Max advertising scan response length

        :int16 MinTxPower:

        	Min advertising tx power (dBm)

        :int16 MaxTxPower:

        	Max advertising tx power (dBm)
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        List of supported platform features. If no features are available on the
        platform, the SupportedFeatures array will be empty.

        Possible values:

        :"CanSetTxPower":

        	Indicates whether platform can specify tx power on each advertising
        	instance.

        :"HardwareOffload":

        	Indicates whether multiple advertising will be offloaded to the
        	controller.
        """
        raise NotImplementedError


class LEAdvertisingManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.LEAdvertisingManager1"):
    @dbus_method(method_name="RegisterAdvertisement", input_signature="oa{sv}")
    def register_advertisement(self, advertisement: str, options: Dict[str, Tuple[str, Any]]):
        """
        Registers an advertisement object to be sent over the LE Advertising channel.

        The service must implement **org.bluez.LEAdvertisement(5)** interface.

        Possible errors:

        :org.bluez.Error.InvalidArguments:

        	Indicates that the object has invalid or conflicting properties.

        :org.bluez.Error.AlreadyExists:

        	Indicates the object is already registered.

        :org.bluez.Error.InvalidLength:

        	Indicates that the data provided generates a data packet which is too
        	long.

        :org.bluez.Error.NotPermitted:

        	Indicates the maximum number of advertisement instances has been
        	reached.
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterAdvertisement", input_signature="o")
    def unregister_advertisement(self, advertisement: str):
        """
        Unregisters an advertisement that has been previously registered using
        **RegisterAdvertisement()**.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


    @dbus_property(property_name="ActiveInstances", property_signature="y")
    def active_instances(self) -> int:
        """
        Number of active advertising instances.
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedInstances", property_signature="y")
    def supported_instances(self) -> int:
        """
        Number of available advertising instances.
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedIncludes", property_signature="as")
    def supported_includes(self) -> List[str]:
        """
        List of supported system includes.

        Possible values:

        :"tx-power":
        :"appearance":
        :"local-name":
        :"rsi":
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedSecondaryChannels", property_signature="as")
    def supported_secondary_channels(self) -> List[str]:
        """
        List of supported Secondary channels. Secondary channels can be used to
        advertise with the corresponding PHY.

        Possible values:

        :"1M":
        :"2M":
        :"Coded":
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedCapabilities", property_signature="a{sv}")
    def supported_capabilities(self) -> Dict[str, Tuple[str, Any]]:
        """
        Enumerates Advertising-related controller capabilities useful to the client.

        Possible Values:

        :byte MaxAdvLen:

        	Max advertising data length

        :byte MaxScnRspLen:

        	Max advertising scan response length

        :int16 MinTxPower:

        	Min advertising tx power (dBm)

        :int16 MaxTxPower:

        	Max advertising tx power (dBm)
        """
        raise NotImplementedError

    @dbus_property(property_name="SupportedFeatures", property_signature="as")
    def supported_features(self) -> List[str]:
        """
        List of supported platform features. If no features are available on the
        platform, the SupportedFeatures array will be empty.

        Possible values:

        :"CanSetTxPower":

        	Indicates whether platform can specify tx power on each advertising
        	instance.

        :"HardwareOffload":

        	Indicates whether multiple advertising will be offloaded to the
        	controller.
        """
        raise NotImplementedError


