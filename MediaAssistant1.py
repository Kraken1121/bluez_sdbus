import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaAssistant1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaAssistant1"):
    @dbus_method_async(method_name="Push", input_signature="a{sv}", result_signature="", input_args_names=("properties",))
    async def push(self, properties: Dict[str, Tuple[str, Any]]):
        """
        Send stream information to the remote device.

        :dict properties:

        Indicate stream properties that will be sent to the peer.

        Values:

        	:array{byte} Metadata [ISO only]:

        		See Metadata property.

        	:dict QoS [ISO only]:

        		See QoS property.

        	:object Device [ISO only, State=local only]:

        		Push to a specific device. Device must be connected and with
        		an active BASS session.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="State", property_signature="s")
    def state(self) -> str:
        """
        Indicates the state of the assistant object. Possible values are:

        :"idle": assistant object was created for the stream
        :"pending": assistant object was pushed (stream information was sent to the peer)
        :"requesting": remote device requires Broadcast_Code
        :"active": remote device started receiving stream
        :"local": assistant object was created for a local stream
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Metadata", property_signature="ay")
    def metadata(self) -> List[int]:
        """
        Indicates stream Metadata.
        """
        raise NotImplementedError

    @metadata.setter
    def metadata_set(self, value: List[int]):
        '''
        The setter method for `metadata`. DO NOT USE IT DIRECTLY,
        use `await instance.metadata.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="QoS", property_signature="a{sv}")
    def qo_s(self) -> Dict[str, Tuple[str, Any]]:
        """
        Indicates stream QoS capabilities.

        Values:

        :byte Encryption:

        	Indicates whether the stream is encrypted.

        :array{byte} BCode

        	Indicates Broadcast_Code to decrypt stream.
        """
        raise NotImplementedError

    @qo_s.setter
    def qo_s_set(self, value: Dict[str, Tuple[str, Any]]):
        '''
        The setter method for `qo_s`. DO NOT USE IT DIRECTLY,
        use `await instance.qo_s.set_async(value)` instead.
        '''
        raise NotImplementedError


class MediaAssistant1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaAssistant1"):
    @dbus_method(method_name="Push", input_signature="a{sv}")
    def push(self, properties: Dict[str, Tuple[str, Any]]):
        """
        Send stream information to the remote device.

        :dict properties:

        Indicate stream properties that will be sent to the peer.

        Values:

        	:array{byte} Metadata [ISO only]:

        		See Metadata property.

        	:dict QoS [ISO only]:

        		See QoS property.

        	:object Device [ISO only, State=local only]:

        		Push to a specific device. Device must be connected and with
        		an active BASS session.
        """
        raise NotImplementedError


    @dbus_property(property_name="State", property_signature="s")
    def state(self) -> str:
        """
        Indicates the state of the assistant object. Possible values are:

        :"idle": assistant object was created for the stream
        :"pending": assistant object was pushed (stream information was sent to the peer)
        :"requesting": remote device requires Broadcast_Code
        :"active": remote device started receiving stream
        :"local": assistant object was created for a local stream
        """
        raise NotImplementedError

    @dbus_property(property_name="Metadata", property_signature="ay")
    def metadata(self) -> List[int]:
        """
        Indicates stream Metadata.
        """
        raise NotImplementedError

    @dbus_property(property_name="QoS", property_signature="a{sv}")
    def qo_s(self) -> Dict[str, Tuple[str, Any]]:
        """
        Indicates stream QoS capabilities.

        Values:

        :byte Encryption:

        	Indicates whether the stream is encrypted.

        :array{byte} BCode

        	Indicates Broadcast_Code to decrypt stream.
        """
        raise NotImplementedError


