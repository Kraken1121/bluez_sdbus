import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Synchronization1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Synchronization1"):
    @dbus_method_async(method_name="SetLocation", input_signature="s", result_signature="", input_args_names=("location",))
    async def set_location(self, location: str):
        """
        Sets the phonebook object store location for other operations. Should be called
        before all the other operations.

        Possible location:

        :"int" ( "internal" which is default ):

        	Store in the interval memory.

        :"sim{#}":

        	Store in sim card number #.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetPhonebook", input_signature="s", result_signature="oa{sv}", input_args_names=("targetfile",))
    async def get_phonebook(self, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves an entire Phonebook Object store from remote device, and stores it in
        a local file.

        If an empty target file is given, a name will be automatically calculated for
        the temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PutPhonebook", input_signature="s", result_signature="oa{sv}", input_args_names=("sourcefile",))
    async def put_phonebook(self, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Sends an entire Phonebook Object store to remote device.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


class Synchronization1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Synchronization1"):
    @dbus_method(method_name="SetLocation", input_signature="s")
    def set_location(self, location: str):
        """
        Sets the phonebook object store location for other operations. Should be called
        before all the other operations.

        Possible location:

        :"int" ( "internal" which is default ):

        	Store in the interval memory.

        :"sim{#}":

        	Store in sim card number #.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        """
        raise NotImplementedError

    @dbus_method(method_name="GetPhonebook", input_signature="s")
    def get_phonebook(self, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves an entire Phonebook Object store from remote device, and stores it in
        a local file.

        If an empty target file is given, a name will be automatically calculated for
        the temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="PutPhonebook", input_signature="s")
    def put_phonebook(self, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Sends an entire Phonebook Object store to remote device.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


