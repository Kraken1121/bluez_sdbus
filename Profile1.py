import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Profile1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.Profile1"):
    @dbus_method_async(method_name="Release", input_signature="", result_signature="", input_args_names=(), flags=sdbus.DbusNoReplyFlag)
    async def release(self):
        """
        This method gets called when **bluetoothd(8)** unregisters the profile.

        A profile can use it to do cleanup tasks. There is no need to unregister the
        profile, because when this method gets called it has already been unregistered.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="NewConnection", input_signature="oha{sv}", result_signature="", input_args_names=("device","fd","fd_properties",))
    async def new_connection(self, device: str, fd: int, fd_properties: Dict[str, Tuple[str, Any]]):
        """
        This method gets called when a new service level connection has been made and
        authorized.

        Possible fd_properties values:

        :uint16 Version [optional]:

        	Profile version.

        :uint16 Features [optional]:

        	Profile features.

        Possible errors:

        :org.bluez.Error.Rejected:
        :org.bluez.Error.Canceled:
        """
        raise NotImplementedError


class Profile1Interface(DbusInterfaceCommon, interface_name="org.bluez.Profile1"):
    @dbus_method(method_name="Release", input_signature="", flags=sdbus.DbusNoReplyFlag)
    def release(self):
        """
        This method gets called when **bluetoothd(8)** unregisters the profile.

        A profile can use it to do cleanup tasks. There is no need to unregister the
        profile, because when this method gets called it has already been unregistered.
        """
        raise NotImplementedError

    @dbus_method(method_name="NewConnection", input_signature="oha{sv}")
    def new_connection(self, device: str, fd: int, fd_properties: Dict[str, Tuple[str, Any]]):
        """
        This method gets called when a new service level connection has been made and
        authorized.

        Possible fd_properties values:

        :uint16 Version [optional]:

        	Profile version.

        :uint16 Features [optional]:

        	Profile features.

        Possible errors:

        :org.bluez.Error.Rejected:
        :org.bluez.Error.Canceled:
        """
        raise NotImplementedError


