import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class AgentManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.AgentManager1"):
    @dbus_method_async(method_name="RegisterAgent", input_signature="os", result_signature="", input_args_names=("agent","capability",))
    async def register_agent(self, agent: str, capability: str):
        """
        Registers pairing agent.

        The object path defines the path of the agent that will be called when user
        input is needed and must implement **org.bluez.Agent(5)** interface.

        Every application can register its own agent and for all actions triggered by
        that application its agent is used.

        It is not required by an application to register an agent. If an application
        does chooses to not register an agent, the default agent is used. This is on
        most cases a good idea. Only application like a pairing wizard should register
        their own agent.

        An application can only register one agent. Multiple agents per application is
        not supported.

        Possible capability values:

        :"":

        	Fallback to "KeyboardDisplay".

        :"DisplayOnly":
        :"DisplayYesNo":
        :"KeyboardOnly":
        :"NoInputNoOutput":
        :"KeyboardDisplay":

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterAgent", input_signature="o", result_signature="", input_args_names=("agent",))
    async def unregister_agent(self, agent: str):
        """
        Unregisters an agent that has been previously registered using
        **RegisterAgent**. The object path parameter must match the same value that has
        been used on registration.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="RequestDefaultAgent", input_signature="o", result_signature="", input_args_names=("agent",))
    async def request_default_agent(self, agent: str):
        """
        Requests to make the application agent the default agent. The application is
        required to register an agent.

        Special permission might be required to become the default agent.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


class AgentManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.AgentManager1"):
    @dbus_method(method_name="RegisterAgent", input_signature="os")
    def register_agent(self, agent: str, capability: str):
        """
        Registers pairing agent.

        The object path defines the path of the agent that will be called when user
        input is needed and must implement **org.bluez.Agent(5)** interface.

        Every application can register its own agent and for all actions triggered by
        that application its agent is used.

        It is not required by an application to register an agent. If an application
        does chooses to not register an agent, the default agent is used. This is on
        most cases a good idea. Only application like a pairing wizard should register
        their own agent.

        An application can only register one agent. Multiple agents per application is
        not supported.

        Possible capability values:

        :"":

        	Fallback to "KeyboardDisplay".

        :"DisplayOnly":
        :"DisplayYesNo":
        :"KeyboardOnly":
        :"NoInputNoOutput":
        :"KeyboardDisplay":

        Possible errors:

        :org.bluez.Error.InvalidArguments:
        :org.bluez.Error.AlreadyExists:
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterAgent", input_signature="o")
    def unregister_agent(self, agent: str):
        """
        Unregisters an agent that has been previously registered using
        **RegisterAgent**. The object path parameter must match the same value that has
        been used on registration.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError

    @dbus_method(method_name="RequestDefaultAgent", input_signature="o")
    def request_default_agent(self, agent: str):
        """
        Requests to make the application agent the default agent. The application is
        required to register an agent.

        Special permission might be required to become the default agent.

        Possible errors:

        :org.bluez.Error.DoesNotExist:
        """
        raise NotImplementedError


