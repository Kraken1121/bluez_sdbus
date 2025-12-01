import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Attention1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Attention1"):
    """
    This is an optional interface that implements health attention timer.
    """

    @dbus_method_async(method_name="SetTimer", input_signature="yq", result_signature="", input_args_names=("element_index","time",))
    async def set_timer(self, element_index: int, time: int):
        """
        The element_index parameter is the element's index within the
        node where the health server model is hosted.

        The time parameter indicates how many seconds the attention
        state shall be on.

        PossibleErrors:
            org.bluez.mesh.Error.NotSupported
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetTimer", input_signature="q", result_signature="q", input_args_names=("element",))
    async def get_timer(self, element: int) -> int:
        """
        The element parameter is the unicast address within the node
        where the health server model is hosted.

        Returns the number of seconds for how long the attention action
        remains staying on.

        PossibleErrors:
            org.bluez.mesh.Error.NotSupported
        """
        raise NotImplementedError


class Attention1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Attention1"):
    """
    This is an optional interface that implements health attention timer.
    """

    @dbus_method(method_name="SetTimer", input_signature="yq")
    def set_timer(self, element_index: int, time: int):
        """
        The element_index parameter is the element's index within the
        node where the health server model is hosted.

        The time parameter indicates how many seconds the attention
        state shall be on.

        PossibleErrors:
            org.bluez.mesh.Error.NotSupported
        """
        raise NotImplementedError

    @dbus_method(method_name="GetTimer", input_signature="q")
    def get_timer(self, element: int) -> int:
        """
        The element parameter is the unicast address within the node
        where the health server model is hosted.

        Returns the number of seconds for how long the attention action
        remains staying on.

        PossibleErrors:
            org.bluez.mesh.Error.NotSupported
        """
        raise NotImplementedError


