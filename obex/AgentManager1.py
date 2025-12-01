import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class AgentManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.AgentManager1"):
    @dbus_method_async(method_name="RegisterAgent", input_signature="o", result_signature="", input_args_names=("agent",))
    async def register_agent(self, agent: str):
        """
        Registers an agent, which must implement **org.bluez.obex.Agent(5)**, to request
        authorization of the user to accept/reject objects.

        Object push service needs to authorize each received object.

        Possible errors:

        :org.bluez.obex.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterAgent", input_signature="o", result_signature="", input_args_names=("agent",))
    async def unregister_agent(self, agent: str):
        """
        Unregisters the agent that has been previously registered using
        **RegisterAgent()**.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.obex.Error.DoesNotExist:
        """
        raise NotImplementedError


class AgentManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.AgentManager1"):
    @dbus_method(method_name="RegisterAgent", input_signature="o")
    def register_agent(self, agent: str):
        """
        Registers an agent, which must implement **org.bluez.obex.Agent(5)**, to request
        authorization of the user to accept/reject objects.

        Object push service needs to authorize each received object.

        Possible errors:

        :org.bluez.obex.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterAgent", input_signature="o")
    def unregister_agent(self, agent: str):
        """
        Unregisters the agent that has been previously registered using
        **RegisterAgent()**.

        The object path parameter must match the same value that has been used on
        registration.

        Possible errors:

        :org.bluez.obex.Error.DoesNotExist:
        """
        raise NotImplementedError


