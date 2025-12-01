import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MediaTransport1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.MediaTransport1"):
    @dbus_method_async(method_name="Acquire", input_signature="", result_signature="hqq", input_args_names=())
    async def acquire(self) -> Tuple[int, int, int]:
        """
        Acquire transport file descriptor and the MTU for read and write respectively.

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="TryAcquire", input_signature="", result_signature="hqq", input_args_names=())
    async def try_acquire(self) -> Tuple[int, int, int]:
        """
        Acquire transport file descriptor only if the transport is in "pending" state at
        the time the message is received by BlueZ. Otherwise no request will be sent to
        the remote device and the function will just fail with
        **org.bluez.Error.NotAvailable**.

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.Failed:
        :org.bluez.Error.NotAvailable:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=())
    async def release(self):
        """
        Releases file descriptor.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Select", input_signature="", result_signature="", input_args_names=())
    async def select(self):
        """
        Applicable only for transports created by a broadcast sink. This moves the
        transport from "idle" to "broadcasting".

        This allows callers to select which BISes he wishes to sync to via a 2 step
        process:

        1. the user calls the method, changing the transport's state to broadcasting

        2. the audio server detects that the transport is in the 'broadcasting' state
           and automatically acquires it

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Unselect", input_signature="", result_signature="", input_args_names=())
    async def unselect(self):
        """
        Applicable only for transports created by a broadcast sink. This moves the
        transport from "broadcasting" or "active" to "idle".

        This allows callers to terminate the sync to a BIS to via a 2 step process:

        1. the user calls this method, changing the transport's state to idle

        2. the audio server detects this event and releases the transport

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Device object which the transport is connected to.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        UUID of the profile which the transport is for.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Codec", property_signature="y")
    def codec(self) -> int:
        """
        Assigned number of codec that the transport support.

        The values should match the profile specification which is indicated by the
        UUID.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Configuration", property_signature="ay")
    def configuration(self) -> List[int]:
        """
        Configuration blob, it is used as it is so the size and byte order must match.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="State", property_signature="s")
    def state(self) -> str:
        """
        Indicates the state of the transport. Possible values are:

        :"idle": not streaming
        :"pending": streaming but not acquired
        :"broadcasting":
        	streaming but not acquired, applicable only for transports created by a
        	broadcast sink
        :"active": streaming and acquired
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Delay", property_signature="q")
    def delay(self) -> int:
        """
        Transport delay in 1/10 of millisecond, this property is only writeable when the
        transport corresponds to a sink endpoint and it was acquired by the sender.
        """
        raise NotImplementedError

    @delay.setter
    def delay_set(self, value: int):
        '''
        The setter method for `delay`. DO NOT USE IT DIRECTLY,
        use `await instance.delay.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Volume", property_signature="q")
    def volume(self) -> int:
        """
        Indicates volume level of the transport, this property is only writeable
        when the transport was acquired by the sender.

        Possible Values:

        :0-127 (A2DP):
        :0-255 (BAP):
        """
        raise NotImplementedError

    @volume.setter
    def volume_set(self, value: int):
        '''
        The setter method for `volume`. DO NOT USE IT DIRECTLY,
        use `await instance.volume.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Endpoint", property_signature="o")
    def endpoint(self) -> str:
        """
        Endpoint object which the transport is associated with.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Location", property_signature="u")
    def location(self) -> int:
        """
        Indicates transport Audio Location.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Metadata", property_signature="ay")
    def metadata(self) -> List[int]:
        """
        Indicates transport Metadata.
        """
        raise NotImplementedError

    @metadata.setter
    def metadata_set(self, value: List[int]):
        '''
        The setter method for `metadata`. DO NOT USE IT DIRECTLY,
        use `await instance.metadata.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Links", property_signature="ao")
    def links(self) -> List[str]:
        """
        Linked transport objects which the transport is associated with.

        For a Broadcast Sink, the BIG sync procedure requires all desired streams to be
        enumerated from the start and it cannot be later reconfigured by adding or
        removing BISes.

        To avoid terminating and recreating the BIG sync every time a new transport is
        selected for acquire, all transports selected via **Select** need to be linked
        together.

        When the first transport is acquired via Transport.Acquire, all links are
        included in the BIG sync command.

        An acquired transport will create and set fds for all its links. Then, each link
        needs to be acquired separately, to get the fd and start receiving audio.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="QoS", property_signature="a{sv}")
    def qo_s(self) -> Dict[str, Tuple[str, Any]]:
        """
        Only present when QoS is configured.

        Possible values for Unicast:

        :byte CIG:

        	Indicates configured CIG.

        	Possible values:

        	:0x00 - 0xef:

        		Valid ID range.

        	:0xff:

        		Auto allocate.

        :byte CIS:

        	Indicates configured CIS.

        	Possible values:

        	:0x00 - 0xef:

        	Valid ID range.

        	:0xff:

        		Auto allocate.

        :byte Framing:

        	Indicates configured framing.

        	Possible values:

        	:0x00:

        		Unframed.

        	:0x01:

        		Framed.

        :uint32 PresentationDelay:

        	Indicates configured transport presentation delay (us).

        :byte TargetLatency:

        	Indicates the requested target latency.

        	Possible values:

        	:0x01:

        		Low Latency.

        	:0x02:

        		Balanced Latency/Reliability.

        	:0x03:

        		High Reliability.

        Possible values for Broadcast:

        :byte BIG:

        	Indicates configured QoS BIG.

        :byte BIS:

        	Indicates configured BIS.

        :byte SyncFactor:

        	Indicates configured broadcast sync factor.

        :byte Packing:

        	Indicates configured packing.

        :byte Framing:

        	Indicates configured framing.

        :array{byte} BCode:

        	Indicates the string used for encryption/decryption.

        :byte encryption:

        	Indicates if the stream is encrypted.

        :byte Options:

        	Indicates configured broadcast options.

        :uint16 Skip:

        	Indicates configured broadcast skip.

        :byte SyncTimeout:

        	Indicates configured broadcast sync timeout.

        :byte SyncType:

        	Indicates configured broadcast sync CTE type.

        :byte MSE:

        	Indicates configured broadcast MSE.

        :uint16 Timeout:

        	Indicates configured broadcast timeout.

        Possible values for both Unicast and Broadcast:

        :uint32 Interval:

        	Indicates configured ISO interval (us).

        :uint16 Latency:

        	Indicates configured transport latency (ms).

        :uint16 SDU:

        	Indicates configured maximum SDU.

        :byte PHY:

        	Indicates configured PHY.

        	Possible values:

        	:bit 0:

        		LE 1M

        	:bit 1:

        		LE 2M

        	:bit 2:

        		LE Coded

        :byte Retransmissions:

        	Indicates configured retransmissions.
        """
        raise NotImplementedError

    @qo_s.setter
    def qo_s_set(self, value: Dict[str, Tuple[str, Any]]):
        '''
        The setter method for `qo_s`. DO NOT USE IT DIRECTLY,
        use `await instance.qo_s.set_async(value)` instead.
        '''
        raise NotImplementedError


class MediaTransport1Interface(DbusInterfaceCommon, interface_name="org.bluez.MediaTransport1"):
    @dbus_method(method_name="Acquire", input_signature="")
    def acquire(self) -> Tuple[int, int, int]:
        """
        Acquire transport file descriptor and the MTU for read and write respectively.

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="TryAcquire", input_signature="")
    def try_acquire(self) -> Tuple[int, int, int]:
        """
        Acquire transport file descriptor only if the transport is in "pending" state at
        the time the message is received by BlueZ. Otherwise no request will be sent to
        the remote device and the function will just fail with
        **org.bluez.Error.NotAvailable**.

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        :org.bluez.Error.Failed:
        :org.bluez.Error.NotAvailable:
        """
        raise NotImplementedError

    @dbus_method(method_name="Release", input_signature="")
    def release(self):
        """
        Releases file descriptor.
        """
        raise NotImplementedError

    @dbus_method(method_name="Select", input_signature="")
    def select(self):
        """
        Applicable only for transports created by a broadcast sink. This moves the
        transport from "idle" to "broadcasting".

        This allows callers to select which BISes he wishes to sync to via a 2 step
        process:

        1. the user calls the method, changing the transport's state to broadcasting

        2. the audio server detects that the transport is in the 'broadcasting' state
           and automatically acquires it

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        """
        raise NotImplementedError

    @dbus_method(method_name="Unselect", input_signature="")
    def unselect(self):
        """
        Applicable only for transports created by a broadcast sink. This moves the
        transport from "broadcasting" or "active" to "idle".

        This allows callers to terminate the sync to a BIS to via a 2 step process:

        1. the user calls this method, changing the transport's state to idle

        2. the audio server detects this event and releases the transport

        Possible Errors:

        :org.bluez.Error.NotAuthorized:
        """
        raise NotImplementedError


    @dbus_property(property_name="Device", property_signature="o")
    def device(self) -> str:
        """
        Device object which the transport is connected to.
        """
        raise NotImplementedError

    @dbus_property(property_name="UUID", property_signature="s")
    def uuid(self) -> str:
        """
        UUID of the profile which the transport is for.
        """
        raise NotImplementedError

    @dbus_property(property_name="Codec", property_signature="y")
    def codec(self) -> int:
        """
        Assigned number of codec that the transport support.

        The values should match the profile specification which is indicated by the
        UUID.
        """
        raise NotImplementedError

    @dbus_property(property_name="Configuration", property_signature="ay")
    def configuration(self) -> List[int]:
        """
        Configuration blob, it is used as it is so the size and byte order must match.
        """
        raise NotImplementedError

    @dbus_property(property_name="State", property_signature="s")
    def state(self) -> str:
        """
        Indicates the state of the transport. Possible values are:

        :"idle": not streaming
        :"pending": streaming but not acquired
        :"broadcasting":
        	streaming but not acquired, applicable only for transports created by a
        	broadcast sink
        :"active": streaming and acquired
        """
        raise NotImplementedError

    @dbus_property(property_name="Delay", property_signature="q")
    def delay(self) -> int:
        """
        Transport delay in 1/10 of millisecond, this property is only writeable when the
        transport corresponds to a sink endpoint and it was acquired by the sender.
        """
        raise NotImplementedError

    @dbus_property(property_name="Volume", property_signature="q")
    def volume(self) -> int:
        """
        Indicates volume level of the transport, this property is only writeable
        when the transport was acquired by the sender.

        Possible Values:

        :0-127 (A2DP):
        :0-255 (BAP):
        """
        raise NotImplementedError

    @dbus_property(property_name="Endpoint", property_signature="o")
    def endpoint(self) -> str:
        """
        Endpoint object which the transport is associated with.
        """
        raise NotImplementedError

    @dbus_property(property_name="Location", property_signature="u")
    def location(self) -> int:
        """
        Indicates transport Audio Location.
        """
        raise NotImplementedError

    @dbus_property(property_name="Metadata", property_signature="ay")
    def metadata(self) -> List[int]:
        """
        Indicates transport Metadata.
        """
        raise NotImplementedError

    @dbus_property(property_name="Links", property_signature="ao")
    def links(self) -> List[str]:
        """
        Linked transport objects which the transport is associated with.

        For a Broadcast Sink, the BIG sync procedure requires all desired streams to be
        enumerated from the start and it cannot be later reconfigured by adding or
        removing BISes.

        To avoid terminating and recreating the BIG sync every time a new transport is
        selected for acquire, all transports selected via **Select** need to be linked
        together.

        When the first transport is acquired via Transport.Acquire, all links are
        included in the BIG sync command.

        An acquired transport will create and set fds for all its links. Then, each link
        needs to be acquired separately, to get the fd and start receiving audio.
        """
        raise NotImplementedError

    @dbus_property(property_name="QoS", property_signature="a{sv}")
    def qo_s(self) -> Dict[str, Tuple[str, Any]]:
        """
        Only present when QoS is configured.

        Possible values for Unicast:

        :byte CIG:

        	Indicates configured CIG.

        	Possible values:

        	:0x00 - 0xef:

        		Valid ID range.

        	:0xff:

        		Auto allocate.

        :byte CIS:

        	Indicates configured CIS.

        	Possible values:

        	:0x00 - 0xef:

        	Valid ID range.

        	:0xff:

        		Auto allocate.

        :byte Framing:

        	Indicates configured framing.

        	Possible values:

        	:0x00:

        		Unframed.

        	:0x01:

        		Framed.

        :uint32 PresentationDelay:

        	Indicates configured transport presentation delay (us).

        :byte TargetLatency:

        	Indicates the requested target latency.

        	Possible values:

        	:0x01:

        		Low Latency.

        	:0x02:

        		Balanced Latency/Reliability.

        	:0x03:

        		High Reliability.

        Possible values for Broadcast:

        :byte BIG:

        	Indicates configured QoS BIG.

        :byte BIS:

        	Indicates configured BIS.

        :byte SyncFactor:

        	Indicates configured broadcast sync factor.

        :byte Packing:

        	Indicates configured packing.

        :byte Framing:

        	Indicates configured framing.

        :array{byte} BCode:

        	Indicates the string used for encryption/decryption.

        :byte encryption:

        	Indicates if the stream is encrypted.

        :byte Options:

        	Indicates configured broadcast options.

        :uint16 Skip:

        	Indicates configured broadcast skip.

        :byte SyncTimeout:

        	Indicates configured broadcast sync timeout.

        :byte SyncType:

        	Indicates configured broadcast sync CTE type.

        :byte MSE:

        	Indicates configured broadcast MSE.

        :uint16 Timeout:

        	Indicates configured broadcast timeout.

        Possible values for both Unicast and Broadcast:

        :uint32 Interval:

        	Indicates configured ISO interval (us).

        :uint16 Latency:

        	Indicates configured transport latency (ms).

        :uint16 SDU:

        	Indicates configured maximum SDU.

        :byte PHY:

        	Indicates configured PHY.

        	Possible values:

        	:bit 0:

        		LE 1M

        	:bit 1:

        		LE 2M

        	:bit 2:

        		LE Coded

        :byte Retransmissions:

        	Indicates configured retransmissions.
        """
        raise NotImplementedError


