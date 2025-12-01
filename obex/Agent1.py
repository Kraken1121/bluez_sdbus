import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Agent1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Agent1"):
    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=())
    async def release(self):
        """
        This method gets called when **obexd(8)** daemon unregisters the agent.

        An agent can use it to do cleanup tasks. There is no need to unregister the
        agent, because when this method gets called it has already been unregistered.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="AuthorizePush", input_signature="o", result_signature="s", input_args_names=("transfer",))
    async def authorize_push(self, transfer: str) -> str:
        """
        This method gets called when the **obexd(8)** needs to accept/reject a Bluetooth
        object push request.

        Returns the full path (including the filename) or the folder name suffixed with
        '/' where the object shall be stored.

        The transfer object, see **org.bluez.obex.Transfer(5)** will contain a Filename
        property that contains the default location and name that can be returned.

        Possible errors:

        :org.bluez.obex.Error.Rejected:
        :org.bluez.obex.Error.Canceled:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Cancel", input_signature="", result_signature="", input_args_names=())
    async def cancel(self):
        """
        This method gets called to indicate that the agent request failed before a reply
        was returned. It cancels the previous request.
        """
        raise NotImplementedError


class Agent1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Agent1"):
    @dbus_method(method_name="Release", input_signature="")
    def release(self):
        """
        This method gets called when **obexd(8)** daemon unregisters the agent.

        An agent can use it to do cleanup tasks. There is no need to unregister the
        agent, because when this method gets called it has already been unregistered.
        """
        raise NotImplementedError

    @dbus_method(method_name="AuthorizePush", input_signature="o")
    def authorize_push(self, transfer: str) -> str:
        """
        This method gets called when the **obexd(8)** needs to accept/reject a Bluetooth
        object push request.

        Returns the full path (including the filename) or the folder name suffixed with
        '/' where the object shall be stored.

        The transfer object, see **org.bluez.obex.Transfer(5)** will contain a Filename
        property that contains the default location and name that can be returned.

        Possible errors:

        :org.bluez.obex.Error.Rejected:
        :org.bluez.obex.Error.Canceled:
        """
        raise NotImplementedError

    @dbus_method(method_name="Cancel", input_signature="")
    def cancel(self):
        """
        This method gets called to indicate that the agent request failed before a reply
        was returned. It cancels the previous request.
        """
        raise NotImplementedError


