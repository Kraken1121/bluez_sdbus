import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class ThermometerManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.ThermometerManager1"):
    @dbus_method_async(method_name="RegisterWatcher", input_signature="o", result_signature="", input_args_names=("agent",))
    async def register_watcher(self, agent: str):
        """
        Registers a watcher to monitor scanned measurements.
        This agent will be notified about final temperature
        measurements.

        Possible Errors: org.bluez.Error.InvalidArguments

        UnregisterWatcher(object agent)

        Unregisters a watcher.

        EnableIntermediateMeasurement(object agent)

        Enables intermediate measurement notifications
        for this agent. Intermediate measurements will
        be enabled only for thermometers which support it.

        Possible Errors: org.bluez.Error.InvalidArguments

        DisableIntermediateMeasurement(object agent)

        Disables intermediate measurement notifications
        for this agent. It will disable notifications in
        thermometers when the last agent removes the
        watcher for intermediate measurements.

        Possible Errors: org.bluez.Error.InvalidArguments
                org.bluez.Error.NotFound
        """
        raise NotImplementedError


class ThermometerManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.ThermometerManager1"):
    @dbus_method(method_name="RegisterWatcher", input_signature="o")
    def register_watcher(self, agent: str):
        """
        Registers a watcher to monitor scanned measurements.
        This agent will be notified about final temperature
        measurements.

        Possible Errors: org.bluez.Error.InvalidArguments

        UnregisterWatcher(object agent)

        Unregisters a watcher.

        EnableIntermediateMeasurement(object agent)

        Enables intermediate measurement notifications
        for this agent. Intermediate measurements will
        be enabled only for thermometers which support it.

        Possible Errors: org.bluez.Error.InvalidArguments

        DisableIntermediateMeasurement(object agent)

        Disables intermediate measurement notifications
        for this agent. It will disable notifications in
        thermometers when the last agent removes the
        watcher for intermediate measurements.

        Possible Errors: org.bluez.Error.InvalidArguments
                org.bluez.Error.NotFound
        """
        raise NotImplementedError


