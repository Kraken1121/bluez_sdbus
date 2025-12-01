import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Client1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Client1"):
    @dbus_method_async(method_name="CreateSession", input_signature="sa{sv}", result_signature="o", input_args_names=("destination","args",))
    async def create_session(self, destination: str, args: Dict[str, Tuple[str, Any]]) -> str:
        """
        Connects to the destination address and then proceed to create an OBEX session
        object which implements **org.bluez.obex.Session(5)** interface.

        The last parameter is a dictionary to hold optional or type-specific parameters.

        Possible args values:

        :string Target:

        	Type of session to be created.

        	Possible values:

        	:"ftp":
        	:"map":
        	:"opp":
        	:"pbap":
        	:"sync":
        	:"bip-avrcp":

        :string Source:

        	Local address to be used.

        :byte Channel:

        	Channel to be used.

        :uint16 PSM:

        	L2CAP PSM to be used.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="RemoveSession", input_signature="o", result_signature="", input_args_names=("session",))
    async def remove_session(self, session: str):
        """
        Disconnects and removes session previously created by **CreateSession()**
        aborting any pending transfers.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.NotAuthorized:
        """
        raise NotImplementedError


class Client1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Client1"):
    @dbus_method(method_name="CreateSession", input_signature="sa{sv}")
    def create_session(self, destination: str, args: Dict[str, Tuple[str, Any]]) -> str:
        """
        Connects to the destination address and then proceed to create an OBEX session
        object which implements **org.bluez.obex.Session(5)** interface.

        The last parameter is a dictionary to hold optional or type-specific parameters.

        Possible args values:

        :string Target:

        	Type of session to be created.

        	Possible values:

        	:"ftp":
        	:"map":
        	:"opp":
        	:"pbap":
        	:"sync":
        	:"bip-avrcp":

        :string Source:

        	Local address to be used.

        :byte Channel:

        	Channel to be used.

        :uint16 PSM:

        	L2CAP PSM to be used.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="RemoveSession", input_signature="o")
    def remove_session(self, session: str):
        """
        Disconnects and removes session previously created by **CreateSession()**
        aborting any pending transfers.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.NotAuthorized:
        """
        raise NotImplementedError


