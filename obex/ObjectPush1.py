import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class ObjectPush1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.ObjectPush1"):
    @dbus_method_async(method_name="SendFile", input_signature="s", result_signature="oa{sv}", input_args_names=("sourcefile",))
    async def send_file(self, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Sends local file to the remote device.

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

    @dbus_method_async(method_name="PullBusinessCard", input_signature="s", result_signature="oa{sv}", input_args_names=("targetfile",))
    async def pull_business_card(self, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Request the business card from a remote device and store it in the local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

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

    @dbus_method_async(method_name="ExchangeBusinessCards", input_signature="ss", result_signature="oa{sv}", input_args_names=("clientfile","targetfile",))
    async def exchange_business_cards(self, clientfile: str, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Push the client's business card to the remote device and then retrieve the
        remote business card and store it in a local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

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


class ObjectPush1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.ObjectPush1"):
    @dbus_method(method_name="SendFile", input_signature="s")
    def send_file(self, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Sends local file to the remote device.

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

    @dbus_method(method_name="PullBusinessCard", input_signature="s")
    def pull_business_card(self, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Request the business card from a remote device and store it in the local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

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

    @dbus_method(method_name="ExchangeBusinessCards", input_signature="ss")
    def exchange_business_cards(self, clientfile: str, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Push the client's business card to the remote device and then retrieve the
        remote business card and store it in a local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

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


