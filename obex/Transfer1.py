import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Transfer1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Transfer1"):
    @dbus_method_async(method_name="Cancel", input_signature="", result_signature="", input_args_names=())
    async def cancel(self):
        """
        Cancels the current transference.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.InProgress:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Suspend", input_signature="", result_signature="", input_args_names=())
    async def suspend(self):
        """
        Suspends transference.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.NotInProgress:

        	If transfer is still in with **Status** **"queued"**.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Resume", input_signature="", result_signature="", input_args_names=())
    async def resume(self):
        """
        Resumes transference previously suspended with use of **Suspend()** method.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.NotInProgress:

        	If transfer is still in with **Status** **"queued"**.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Indicates the current status of the transfer.

        Possible values:

        	:"queued":
        	:"active":
        	:"suspended":
        	:"complete":
        	:"error":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Session", property_signature="o")
    def session(self) -> str:
        """
        The object path of the session the transfer belongs to.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Name of the object being transferred.

        Either Name or Type or both will be present.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Type of the object transferred being transferred.

        Either Name or Type or both will be present.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Time", property_signature="t")
    def time(self) -> int:
        """
        Time of the object being transferred if this is provided by the remote party.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Size", property_signature="t")
    def size(self) -> int:
        """
        Size of the object being transferred.

        If the size is unknown, then this property will not be present.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Transferred", property_signature="t")
    def transferred(self) -> int:
        """
        Number of bytes transferred.

        For transfers with **Status** set to **"queued"**, this value will not be
        present.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Filename", property_signature="s")
    def filename(self) -> str:
        """
        Complete name of the file being received or sent.

        For incoming object push transaction, this will be the proposed default location
        and name. It can be overwritten by the **AuthorizePush()** in
        **org.bluez.obex.Agent(5)** and will be then updated accordingly.
        """
        raise NotImplementedError


class Transfer1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Transfer1"):
    @dbus_method(method_name="Cancel", input_signature="")
    def cancel(self):
        """
        Cancels the current transference.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.InProgress:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Suspend", input_signature="")
    def suspend(self):
        """
        Suspends transference.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.NotInProgress:

        	If transfer is still in with **Status** **"queued"**.
        """
        raise NotImplementedError

    @dbus_method(method_name="Resume", input_signature="")
    def resume(self):
        """
        Resumes transference previously suspended with use of **Suspend()** method.

        Possible errors:

        :org.bluez.obex.Error.NotAuthorized:
        :org.bluez.obex.Error.NotInProgress:

        	If transfer is still in with **Status** **"queued"**.
        """
        raise NotImplementedError


    @dbus_property(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Indicates the current status of the transfer.

        Possible values:

        	:"queued":
        	:"active":
        	:"suspended":
        	:"complete":
        	:"error":
        """
        raise NotImplementedError

    @dbus_property(property_name="Session", property_signature="o")
    def session(self) -> str:
        """
        The object path of the session the transfer belongs to.
        """
        raise NotImplementedError

    @dbus_property(property_name="Name", property_signature="s")
    def name(self) -> str:
        """
        Name of the object being transferred.

        Either Name or Type or both will be present.
        """
        raise NotImplementedError

    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Type of the object transferred being transferred.

        Either Name or Type or both will be present.
        """
        raise NotImplementedError

    @dbus_property(property_name="Time", property_signature="t")
    def time(self) -> int:
        """
        Time of the object being transferred if this is provided by the remote party.
        """
        raise NotImplementedError

    @dbus_property(property_name="Size", property_signature="t")
    def size(self) -> int:
        """
        Size of the object being transferred.

        If the size is unknown, then this property will not be present.
        """
        raise NotImplementedError

    @dbus_property(property_name="Transferred", property_signature="t")
    def transferred(self) -> int:
        """
        Number of bytes transferred.

        For transfers with **Status** set to **"queued"**, this value will not be
        present.
        """
        raise NotImplementedError

    @dbus_property(property_name="Filename", property_signature="s")
    def filename(self) -> str:
        """
        Complete name of the file being received or sent.

        For incoming object push transaction, this will be the proposed default location
        and name. It can be overwritten by the **AuthorizePush()** in
        **org.bluez.obex.Agent(5)** and will be then updated accordingly.
        """
        raise NotImplementedError


