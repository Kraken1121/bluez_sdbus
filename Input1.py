import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Input1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Input1"):
    @dbus_property_async(property_name="ReconnectMode", property_signature="s")
    def reconnect_mode(self) -> str:
        """
        Indicates the Connectability mode of the HID device as defined by the HID
        Profile specification, Section 5.4.2.

        This mode is based in the two properties HIDReconnectInitiate (see Section
        5.3.4.6) and HIDNormallyConnectable (see Section 5.3.4.14) which define the
        following four possible values:

        :"none":

        	Device and host are not required to automatically restore the
        	connection.

        :"host":

        	Bluetooth HID host restores connection.

        :"device":

        	Bluetooth HID device restores connection.

        :"any":

        	Bluetooth HID device shall attempt to restore the lost connection, but
        	Bluetooth HID Host may also restore the connection.
        """
        raise NotImplementedError


class Input1Interface(DbusInterfaceCommon, interface_name="org.bluez.Input1"):
    @dbus_property(property_name="ReconnectMode", property_signature="s")
    def reconnect_mode(self) -> str:
        """
        Indicates the Connectability mode of the HID device as defined by the HID
        Profile specification, Section 5.4.2.

        This mode is based in the two properties HIDReconnectInitiate (see Section
        5.3.4.6) and HIDNormallyConnectable (see Section 5.3.4.14) which define the
        following four possible values:

        :"none":

        	Device and host are not required to automatically restore the
        	connection.

        :"host":

        	Bluetooth HID host restores connection.

        :"device":

        	Bluetooth HID device restores connection.

        :"any":

        	Bluetooth HID device shall attempt to restore the lost connection, but
        	Bluetooth HID Host may also restore the connection.
        """
        raise NotImplementedError


