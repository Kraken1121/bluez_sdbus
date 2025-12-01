import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class HealthManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.HealthManager1"):
    @dbus_method_async(method_name="CreateApplication", input_signature="a{sv}", result_signature="o", input_args_names=("config",))
    async def create_application(self, config: Dict[str, Tuple[str, Any]]) -> str:
        """
        Returns the path of the new registered application.
        Application will be closed by the call or implicitly
        when the programs leaves the bus.

        config:
            uint16 DataType:

                Mandatory

            string Role:

                Mandatory. Possible values: "source",
                                "sink"

            string Description:

                Optional

            ChannelType:

                Optional, just for sources. Possible
                values: "reliable", "streaming"

        Possible Errors: org.bluez.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DestroyApplication", input_signature="o", result_signature="", input_args_names=("application",))
    async def destroy_application(self, application: str):
        """
        Closes the HDP application identified by the object
        path. Also application will be closed if the process
        that started it leaves the bus. Only the creator of the
        application will be able to destroy it.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.NotFound
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


class HealthManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.HealthManager1"):
    @dbus_method(method_name="CreateApplication", input_signature="a{sv}")
    def create_application(self, config: Dict[str, Tuple[str, Any]]) -> str:
        """
        Returns the path of the new registered application.
        Application will be closed by the call or implicitly
        when the programs leaves the bus.

        config:
            uint16 DataType:

                Mandatory

            string Role:

                Mandatory. Possible values: "source",
                                "sink"

            string Description:

                Optional

            ChannelType:

                Optional, just for sources. Possible
                values: "reliable", "streaming"

        Possible Errors: org.bluez.Error.InvalidArguments
        """
        raise NotImplementedError

    @dbus_method(method_name="DestroyApplication", input_signature="o")
    def destroy_application(self, application: str):
        """
        Closes the HDP application identified by the object
        path. Also application will be closed if the process
        that started it leaves the bus. Only the creator of the
        application will be able to destroy it.

        Possible errors: org.bluez.Error.InvalidArguments
                 org.bluez.Error.NotFound
                 org.bluez.Error.NotAllowed
        """
        raise NotImplementedError


