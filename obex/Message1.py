import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Message1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Message1"):
    @dbus_method_async(method_name="Get", input_signature="sb", result_signature="oa{sv}", input_args_names=("targetfile","attachment",))
    async def get(self, targetfile: str, attachment: bool) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Download message and store it in the target file.

        If an empty target file is given, a temporary file will be automatically
        generated.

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


    @dbus_property_async(property_name="Folder", property_signature="s")
    def folder(self) -> str:
        """
        Folder which the message belongs to
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Subject", property_signature="s")
    def subject(self) -> str:
        """
        Message subject
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Timestamp", property_signature="s")
    def timestamp(self) -> str:
        """
        Message timestamp
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Sender", property_signature="s")
    def sender(self) -> str:
        """
        Message sender name
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SenderAddress", property_signature="s")
    def sender_address(self) -> str:
        """
        Message sender address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ReplyTo", property_signature="s")
    def reply_to(self) -> str:
        """
        Message Reply-To address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Recipient", property_signature="s")
    def recipient(self) -> str:
        """
        Message recipient name
        """
        raise NotImplementedError

    @dbus_property_async(property_name="RecipientAddress", property_signature="s")
    def recipient_address(self) -> str:
        """
        Message recipient address
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Message type

        Possible values:

        :"email":
        :"sms-gsm":
        :"sms-cdma":
        :"mms":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Size", property_signature="t")
    def size(self) -> int:
        """
        Message size in bytes
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Message reception status

        Possible values:

        :"complete":
        :"fractioned":
        :"notification":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Priority", property_signature="b")
    def priority(self) -> bool:
        """
        Message priority flag
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Read", property_signature="b")
    def read(self) -> bool:
        """
        Message read flag
        """
        raise NotImplementedError

    @read.setter
    def read_set(self, value: bool):
        '''
        The setter method for `read`. DO NOT USE IT DIRECTLY,
        use `await instance.read.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Deleted", property_signature="b")
    def deleted(self) -> bool:
        """
        Message deleted flag
        """
        raise NotImplementedError

    @deleted.setter
    def deleted_set(self, value: bool):
        '''
        The setter method for `deleted`. DO NOT USE IT DIRECTLY,
        use `await instance.deleted.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Sent", property_signature="b")
    def sent(self) -> bool:
        """
        Message sent flag
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Protected", property_signature="b")
    def protected(self) -> bool:
        """
        Message protected flag
        """
        raise NotImplementedError

    @dbus_property_async(property_name="DeliveryStatus", property_signature="s")
    def delivery_status(self) -> str:
        """
        Message delivery status

        Possible values:

        :"delivered":
        :"sent":
        :"unknown":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ConversationId", property_signature="t")
    def conversation_id(self) -> int:
        """
        Message conversation id sent by Server which servers as Unique identification of
        the conversation.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ConversationName", property_signature="s")
    def conversation_name(self) -> str:
        """
        Human readable name of the conversation
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Direction", property_signature="s")
    def direction(self) -> str:
        """
        Indicate the direction of the message

        Possible values:

        :"incoming":
        :"outgoing":
        :"outgoingdraft":
        :"outgoingpending":
        """
        raise NotImplementedError

    @dbus_property_async(property_name="AttachmentMimeTypes", property_signature="s")
    def attachment_mime_types(self) -> str:
        """
        MIME type of the attachment
        """
        raise NotImplementedError


class Message1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Message1"):
    @dbus_method(method_name="Get", input_signature="sb")
    def get(self, targetfile: str, attachment: bool) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Download message and store it in the target file.

        If an empty target file is given, a temporary file will be automatically
        generated.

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


    @dbus_property(property_name="Folder", property_signature="s")
    def folder(self) -> str:
        """
        Folder which the message belongs to
        """
        raise NotImplementedError

    @dbus_property(property_name="Subject", property_signature="s")
    def subject(self) -> str:
        """
        Message subject
        """
        raise NotImplementedError

    @dbus_property(property_name="Timestamp", property_signature="s")
    def timestamp(self) -> str:
        """
        Message timestamp
        """
        raise NotImplementedError

    @dbus_property(property_name="Sender", property_signature="s")
    def sender(self) -> str:
        """
        Message sender name
        """
        raise NotImplementedError

    @dbus_property(property_name="SenderAddress", property_signature="s")
    def sender_address(self) -> str:
        """
        Message sender address
        """
        raise NotImplementedError

    @dbus_property(property_name="ReplyTo", property_signature="s")
    def reply_to(self) -> str:
        """
        Message Reply-To address
        """
        raise NotImplementedError

    @dbus_property(property_name="Recipient", property_signature="s")
    def recipient(self) -> str:
        """
        Message recipient name
        """
        raise NotImplementedError

    @dbus_property(property_name="RecipientAddress", property_signature="s")
    def recipient_address(self) -> str:
        """
        Message recipient address
        """
        raise NotImplementedError

    @dbus_property(property_name="Type", property_signature="s")
    def type(self) -> str:
        """
        Message type

        Possible values:

        :"email":
        :"sms-gsm":
        :"sms-cdma":
        :"mms":
        """
        raise NotImplementedError

    @dbus_property(property_name="Size", property_signature="t")
    def size(self) -> int:
        """
        Message size in bytes
        """
        raise NotImplementedError

    @dbus_property(property_name="Status", property_signature="s")
    def status(self) -> str:
        """
        Message reception status

        Possible values:

        :"complete":
        :"fractioned":
        :"notification":
        """
        raise NotImplementedError

    @dbus_property(property_name="Priority", property_signature="b")
    def priority(self) -> bool:
        """
        Message priority flag
        """
        raise NotImplementedError

    @dbus_property(property_name="Read", property_signature="b")
    def read(self) -> bool:
        """
        Message read flag
        """
        raise NotImplementedError

    @dbus_property(property_name="Deleted", property_signature="b")
    def deleted(self) -> bool:
        """
        Message deleted flag
        """
        raise NotImplementedError

    @dbus_property(property_name="Sent", property_signature="b")
    def sent(self) -> bool:
        """
        Message sent flag
        """
        raise NotImplementedError

    @dbus_property(property_name="Protected", property_signature="b")
    def protected(self) -> bool:
        """
        Message protected flag
        """
        raise NotImplementedError

    @dbus_property(property_name="DeliveryStatus", property_signature="s")
    def delivery_status(self) -> str:
        """
        Message delivery status

        Possible values:

        :"delivered":
        :"sent":
        :"unknown":
        """
        raise NotImplementedError

    @dbus_property(property_name="ConversationId", property_signature="t")
    def conversation_id(self) -> int:
        """
        Message conversation id sent by Server which servers as Unique identification of
        the conversation.
        """
        raise NotImplementedError

    @dbus_property(property_name="ConversationName", property_signature="s")
    def conversation_name(self) -> str:
        """
        Human readable name of the conversation
        """
        raise NotImplementedError

    @dbus_property(property_name="Direction", property_signature="s")
    def direction(self) -> str:
        """
        Indicate the direction of the message

        Possible values:

        :"incoming":
        :"outgoing":
        :"outgoingdraft":
        :"outgoingpending":
        """
        raise NotImplementedError

    @dbus_property(property_name="AttachmentMimeTypes", property_signature="s")
    def attachment_mime_types(self) -> str:
        """
        MIME type of the attachment
        """
        raise NotImplementedError


