import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class HealthDevice1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.HealthDevice1"):
    @dbus_method_async(method_name="Echo", input_signature="", result_signature="b", input_args_names=())
    async def echo(self) -> bool:
        """
        Sends an echo petition to the remote service. Returns
        True if response matches with the buffer sent. If some
        error is detected False value is returned.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.OutOfRange
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CreateChannel", input_signature="os", result_signature="o", input_args_names=("application","configuration",))
    async def create_channel(self, application: str, configuration: str) -> str:
        """
        Creates a new data channel.  The configuration should
        indicate the channel quality of service using one of
        this values "reliable", "streaming", "any".

        Returns the object path that identifies the data
        channel that is already connected.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.HealthError
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DestroyChannel", input_signature="o", result_signature="", input_args_names=("channel",))
    async def destroy_channel(self, channel: str):
        """
        Destroys the data channel object. Only the creator of
        the channel or the creator of the HealthApplication
        that received the data channel will be able to destroy
        it.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.NotFound
                     org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


    @dbus_property_async(property_name="MainChannel", property_signature="o")
    def main_channel(self) -> str:
        """
        The first reliable channel opened. It is needed by
        upper applications in order to send specific protocol
        data units. The first reliable can change after a
        reconnection.
        """
        raise NotImplementedError


    @dbus_signal_async(signal_name="ChannelConnected", signal_signature="o")
    def channel_connected(self) -> str:
        """
        This signal is launched when a new data channel is
        created or when a known data channel is reconnected.
        """
        raise NotImplementedError

    @dbus_signal_async(signal_name="ChannelDeleted", signal_signature="o")
    def channel_deleted(self) -> str:
        """
        This signal is launched when a data channel is deleted.

        After this signal the data channel path will not be
        valid and its path can be reused for future data
        channels.
        """
        raise NotImplementedError


class HealthDevice1Interface(DbusInterfaceCommon, interface_name="org.bluez.HealthDevice1"):
    @dbus_method(method_name="Echo", input_signature="")
    def echo(self) -> bool:
        """
        Sends an echo petition to the remote service. Returns
        True if response matches with the buffer sent. If some
        error is detected False value is returned.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.OutOfRange
        """
        raise NotImplementedError

    @dbus_method(method_name="CreateChannel", input_signature="os")
    def create_channel(self, application: str, configuration: str) -> str:
        """
        Creates a new data channel.  The configuration should
        indicate the channel quality of service using one of
        this values "reliable", "streaming", "any".

        Returns the object path that identifies the data
        channel that is already connected.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.HealthError
        """
        raise NotImplementedError

    @dbus_method(method_name="DestroyChannel", input_signature="o")
    def destroy_channel(self, channel: str):
        """
        Destroys the data channel object. Only the creator of
        the channel or the creator of the HealthApplication
        that received the data channel will be able to destroy
        it.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.NotFound
                     org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


    @dbus_property(property_name="MainChannel", property_signature="o")
    def main_channel(self) -> str:
        """
        The first reliable channel opened. It is needed by
        upper applications in order to send specific protocol
        data units. The first reliable can change after a
        reconnection.
        """
        raise NotImplementedError


