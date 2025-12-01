import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class MessageAccess1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.MessageAccess1"):
    @dbus_method_async(method_name="SetFolder", input_signature="s", result_signature="", input_args_names=("name",))
    async def set_folder(self, name: str):
        """
        Set working directory for current session.

        Possible name:

        	Directory name or '..[/dir]'.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListFolders", input_signature="a{sv}", result_signature="aa{sv}", input_args_names=("filter",))
    async def list_folders(self, filter: Dict[str, Tuple[str, Any]]) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Returns a dictionary containing information about the current folder content.

        Possible filter:

        :uint16 Offset (default 0):

        	Offset of the first item.

        :uint16 MaxCount (default 1024):

        	Maximum number of items.

        Possible return:

        :string Name:

        	Folder name

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListFilterFields", input_signature="", result_signature="as", input_args_names=())
    async def list_filter_fields(self) -> List[str]:
        """
        Return all available fields that can be used in **Fields** filter.

        Possible values:

        :"subject":
        :"timestamp":
        :"sender":
        :"sender-address":
        :"recipient":
        :"recipient-address":
        :"type":
        :"size":
        :"status":
        :"text":
        :"attachment":
        :"priority":
        :"read":
        :"sent":
        :"protected":
        :"replyto":

        Possible errors: None
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListMessages", input_signature="sa{sv}", result_signature="a{oa{sv}}", input_args_names=("folder","filter",))
    async def list_messages(self, folder: str, filter: Dict[str, Tuple[str, Any]]) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        Returns an array containing the messages objects found in the given subfolder of
        the current folder, or in the current folder if folder is empty.

        Possible Filters:

        :uint16 Offset (default 0):

        	Offset of the first item.

        uint16 MaxCount (default 1024):

        	Maximum number of items.

        :byte SubjectLength (default 256):

        	Maximum length of the Subject property in the message.

        :array{string} Fields:

        	Message fields, default is all values.

        	See **ListFilterFields()** for possible values.

        :array{string} Types:

        	Filter messages by type.

        	Possible values:

        	:"sms":
        	:"email":
        	:"mms":

        :string PeriodBegin:

        	Filter messages by starting period.

        	Possible values:

        		Date in "YYYYMMDDTHHMMSS" format.

        :string PeriodEnd:

        	Filter messages by ending period.

        	Possible values:

        		Date in "YYYYMMDDTHHMMSS" format.

        :boolean Read:

        	Filter messages by read flag.

        	Possible values:

        		True for read or False for unread

        :string Recipient:

        	Filter messages by recipient address.

        :string Sender:

        	Filter messages by sender address.

        :boolean Priority:

        	Filter messages by priority flag.

        	Possible values:

        		True for high priority or False for non-high priority.

        Each message is represented by an object path, which implements
        **org.bluez.obex.Message(5)** interface, followed by a dictionary of its
        properties.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UpdateInbox", input_signature="", result_signature="", input_args_names=())
    async def update_inbox(self):
        """
        Requests remote to update its inbox.

        Possible errors:

        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PushMessage", input_signature="ssa{sv}", result_signature="oa{sv}", input_args_names=("sourcefile","folder","args",))
    async def push_message(self, sourcefile: str, folder: str, args: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Transfers a message (in bMessage format) to the remote device.

        The message is transferred either to the given subfolder of the current folder,
        or to the current folder if folder is empty.

        Possible args: Transparent, Retry, Charset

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


    @dbus_property_async(property_name="SupportedTypes", property_signature="as")
    def supported_types(self) -> List[str]:
        """
        List of supported message types.

        Possible values:

        :"EMAIL":

        	Email messages.

        :"SMS_GSM":

        	GSM short messages.

        :"SMS_CDMA":

        	CDMA short messages.

        :"MMS":

        	MMS messages.

        :"IM":

        	Instant messaging.
        """
        raise NotImplementedError


class MessageAccess1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.MessageAccess1"):
    @dbus_method(method_name="SetFolder", input_signature="s")
    def set_folder(self, name: str):
        """
        Set working directory for current session.

        Possible name:

        	Directory name or '..[/dir]'.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ListFolders", input_signature="a{sv}")
    def list_folders(self, filter: Dict[str, Tuple[str, Any]]) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Returns a dictionary containing information about the current folder content.

        Possible filter:

        :uint16 Offset (default 0):

        	Offset of the first item.

        :uint16 MaxCount (default 1024):

        	Maximum number of items.

        Possible return:

        :string Name:

        	Folder name

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ListFilterFields", input_signature="")
    def list_filter_fields(self) -> List[str]:
        """
        Return all available fields that can be used in **Fields** filter.

        Possible values:

        :"subject":
        :"timestamp":
        :"sender":
        :"sender-address":
        :"recipient":
        :"recipient-address":
        :"type":
        :"size":
        :"status":
        :"text":
        :"attachment":
        :"priority":
        :"read":
        :"sent":
        :"protected":
        :"replyto":

        Possible errors: None
        """
        raise NotImplementedError

    @dbus_method(method_name="ListMessages", input_signature="sa{sv}")
    def list_messages(self, folder: str, filter: Dict[str, Tuple[str, Any]]) -> Dict[str, Dict[str, Tuple[str, Any]]]:
        """
        Returns an array containing the messages objects found in the given subfolder of
        the current folder, or in the current folder if folder is empty.

        Possible Filters:

        :uint16 Offset (default 0):

        	Offset of the first item.

        uint16 MaxCount (default 1024):

        	Maximum number of items.

        :byte SubjectLength (default 256):

        	Maximum length of the Subject property in the message.

        :array{string} Fields:

        	Message fields, default is all values.

        	See **ListFilterFields()** for possible values.

        :array{string} Types:

        	Filter messages by type.

        	Possible values:

        	:"sms":
        	:"email":
        	:"mms":

        :string PeriodBegin:

        	Filter messages by starting period.

        	Possible values:

        		Date in "YYYYMMDDTHHMMSS" format.

        :string PeriodEnd:

        	Filter messages by ending period.

        	Possible values:

        		Date in "YYYYMMDDTHHMMSS" format.

        :boolean Read:

        	Filter messages by read flag.

        	Possible values:

        		True for read or False for unread

        :string Recipient:

        	Filter messages by recipient address.

        :string Sender:

        	Filter messages by sender address.

        :boolean Priority:

        	Filter messages by priority flag.

        	Possible values:

        		True for high priority or False for non-high priority.

        Each message is represented by an object path, which implements
        **org.bluez.obex.Message(5)** interface, followed by a dictionary of its
        properties.
        """
        raise NotImplementedError

    @dbus_method(method_name="UpdateInbox", input_signature="")
    def update_inbox(self):
        """
        Requests remote to update its inbox.

        Possible errors:

        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="PushMessage", input_signature="ssa{sv}")
    def push_message(self, sourcefile: str, folder: str, args: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Transfers a message (in bMessage format) to the remote device.

        The message is transferred either to the given subfolder of the current folder,
        or to the current folder if folder is empty.

        Possible args: Transparent, Retry, Charset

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


    @dbus_property(property_name="SupportedTypes", property_signature="as")
    def supported_types(self) -> List[str]:
        """
        List of supported message types.

        Possible values:

        :"EMAIL":

        	Email messages.

        :"SMS_GSM":

        	GSM short messages.

        :"SMS_CDMA":

        	CDMA short messages.

        :"MMS":

        	MMS messages.

        :"IM":

        	Instant messaging.
        """
        raise NotImplementedError


