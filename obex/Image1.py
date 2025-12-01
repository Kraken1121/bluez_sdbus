import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Image1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.Image1"):
    @dbus_method_async(method_name="Get", input_signature="ssa{sv}", result_signature="oa{sv}", input_args_names=("targetfile","handle","description",))
    async def get(self, targetfile: str, handle: str, description: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image corresponding to the handle and the description, as one of
        the descriptions retrieved by GetImageProperties, and store it in a local file.

        If the "transform" property description exists it should be set to one of the
        value listed by GetImageProperties for this description.

        If description is an empty dict, the native image will be retrieved.

        	Possible errors:

        	:org.bluez.obex.Error.InvalidArguments:
        	:org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Properties", input_signature="s", result_signature="aa{sv}", input_args_names=("handle",))
    async def properties(self, handle: str) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image properties corresponding to the handle.

        The first dict entry is mandatory and correspond to 'handle' and 'name' of the
        image.

        The second dict entry is mandatory and correspond to the native description
        ('type':'native') of the image.

        The following dict entries are optional and correspond to variant descriptions
        of the image. If the 'transform' entry exists in the description, it lists the
        available possible image transformations and should be set to one of them before
        using the description as parameter to **GetImage**.

        Possible property values:

        :string type:

        	Type of dict properties. Mandatory for each dict.

        	Possible values:

        	:"native":
        	:"variant":

        :string encoding:

        	File encoding format.

        	Possible values:

        	:"BMP":
        	:"GIF":
        	:"JPEG":
        	:"JPEG2000":
        	:"PNG":
        	:"WBMP":

        :string pixel:

        	File encoding format size of form "<width>*<height>".

        :uint64 size:

        	File size.

        :uint64 maxsize:

        	File maximum size.

        :string transformation:

        	List of available transformations separated by space.

        	Possible values:

        	:"crop":
        	:"fill":
        	:"stretch":

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetThumbnail", input_signature="ss", result_signature="oa{sv}", input_args_names=("targetfile","handle",))
    async def get_thumbnail(self, targetfile: str, handle: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image thumbnail corresponding to the handle and store it in a
        local file.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


class Image1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.Image1"):
    @dbus_method(method_name="Get", input_signature="ssa{sv}")
    def get(self, targetfile: str, handle: str, description: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image corresponding to the handle and the description, as one of
        the descriptions retrieved by GetImageProperties, and store it in a local file.

        If the "transform" property description exists it should be set to one of the
        value listed by GetImageProperties for this description.

        If description is an empty dict, the native image will be retrieved.

        	Possible errors:

        	:org.bluez.obex.Error.InvalidArguments:
        	:org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Properties", input_signature="s")
    def properties(self, handle: str) -> List[Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image properties corresponding to the handle.

        The first dict entry is mandatory and correspond to 'handle' and 'name' of the
        image.

        The second dict entry is mandatory and correspond to the native description
        ('type':'native') of the image.

        The following dict entries are optional and correspond to variant descriptions
        of the image. If the 'transform' entry exists in the description, it lists the
        available possible image transformations and should be set to one of them before
        using the description as parameter to **GetImage**.

        Possible property values:

        :string type:

        	Type of dict properties. Mandatory for each dict.

        	Possible values:

        	:"native":
        	:"variant":

        :string encoding:

        	File encoding format.

        	Possible values:

        	:"BMP":
        	:"GIF":
        	:"JPEG":
        	:"JPEG2000":
        	:"PNG":
        	:"WBMP":

        :string pixel:

        	File encoding format size of form "<width>*<height>".

        :uint64 size:

        	File size.

        :uint64 maxsize:

        	File maximum size.

        :string transformation:

        	List of available transformations separated by space.

        	Possible values:

        	:"crop":
        	:"fill":
        	:"stretch":

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="GetThumbnail", input_signature="ss")
    def get_thumbnail(self, targetfile: str, handle: str) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the image thumbnail corresponding to the handle and store it in a
        local file.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError


