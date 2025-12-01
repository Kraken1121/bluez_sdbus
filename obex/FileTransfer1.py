import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class FileTransfer1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.FileTransfer1"):
    @dbus_method_async(method_name="ChangeFolder", input_signature="s", result_signature="", input_args_names=("folder",))
    async def change_folder(self, folder: str):
        """
        Changes the current folder of the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="CreateFolder", input_signature="s", result_signature="", input_args_names=("folder",))
    async def create_folder(self, folder: str):
        """
        Creates a new folder in the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListFolder", input_signature="", result_signature="aa{sv}", input_args_names=())
    async def list_folder(self) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Returns a dictionary containing information about the current folder content.

        Possible return values:

        :string Name:

        	Object name in UTF-8 format.

        :string Type:

        	Either "folder" or "file".

        :uint64 Size:

        	Object size or number of items in folder.

        :string Permission:

        	Group, owner and other permission.

        :uint64 Modified:

        	Last change.

        :uint64 Accessed:

        	Last access.

        :uint64 Created:

        	Creation date.

        Possible errors:

        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetFile", input_signature="ss", result_signature="oa{sv}", input_args_names=("targetfile","sourcefile",))
    async def get_file(self, targetfile: str, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Copies the contents of the source file (from remote device) to the target file
        (on local filesystem).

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

    @dbus_method_async(method_name="PutFile", input_signature="ss", result_signature="oa{sv}", input_args_names=("sourcefile","targetfile",))
    async def put_file(self, sourcefile: str, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Copies the contents of the source file (from local filesystem) to the target
        file (on remote device).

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

    @dbus_method_async(method_name="CopyFile", input_signature="ss", result_signature="", input_args_names=("sourcefile","targetfile",))
    async def copy_file(self, sourcefile: str, targetfile: str):
        """
        Copies the contents from source file to target file on the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="MoveFile", input_signature="ss", result_signature="", input_args_names=("sourcefile","targetfile",))
    async def move_file(self, sourcefile: str, targetfile: str):
        """
        Moves a file within the remote device from source file to the target file.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Delete", input_signature="s", result_signature="", input_args_names=("file",))
    async def delete(self, file: str):
        """
        Deletes the specified file/folder.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


class FileTransfer1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.FileTransfer1"):
    @dbus_method(method_name="ChangeFolder", input_signature="s")
    def change_folder(self, folder: str):
        """
        Changes the current folder of the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="CreateFolder", input_signature="s")
    def create_folder(self, folder: str):
        """
        Creates a new folder in the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ListFolder", input_signature="")
    def list_folder(self) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Returns a dictionary containing information about the current folder content.

        Possible return values:

        :string Name:

        	Object name in UTF-8 format.

        :string Type:

        	Either "folder" or "file".

        :uint64 Size:

        	Object size or number of items in folder.

        :string Permission:

        	Group, owner and other permission.

        :uint64 Modified:

        	Last change.

        :uint64 Accessed:

        	Last access.

        :uint64 Created:

        	Creation date.

        Possible errors:

        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="GetFile", input_signature="ss")
    def get_file(self, targetfile: str, sourcefile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Copies the contents of the source file (from remote device) to the target file
        (on local filesystem).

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

    @dbus_method(method_name="PutFile", input_signature="ss")
    def put_file(self, sourcefile: str, targetfile: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Copies the contents of the source file (from local filesystem) to the target
        file (on remote device).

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

    @dbus_method(method_name="CopyFile", input_signature="ss")
    def copy_file(self, sourcefile: str, targetfile: str):
        """
        Copies the contents from source file to target file on the remote device.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="MoveFile", input_signature="ss")
    def move_file(self, sourcefile: str, targetfile: str):
        """
        Moves a file within the remote device from source file to the target file.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Delete", input_signature="s")
    def delete(self, file: str):
        """
        Deletes the specified file/folder.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


