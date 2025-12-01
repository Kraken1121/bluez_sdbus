import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class PhonebookAccess1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.obex.PhonebookAccess1"):
    @dbus_method_async(method_name="Select", input_signature="ss", result_signature="", input_args_names=("location","phonebook",))
    async def select(self, location: str, phonebook: str):
        """
        Selects the phonebook object for other operations.

        Should be call before all the other operations.

        Possible location values:

        :"int", "internal" (default):

        	Store in the Internal memory.

        :"sim{#}":

        	Store in the sim number.

        Possible phonebook values:

        :"pb":

        	Store as contact.

        :"ich":

        	Store as incoming call.

        :"och":

        	Store as outgoing call.

        :"mch":

        	Store as missing call.

        :"cch":

        	Store as a combination of incoming, outgoing and missing call.

        "spd":

        	Store as speed dials entry ( only for "internal" )

        "fav":

        	Store as favorites entry ( only for "internal" )

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PullAll", input_signature="sa{sv}", result_signature="oa{sv}", input_args_names=("targetfile","filters",))
    async def pull_all(self, targetfile: str, filters: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Returns the entire phonebook object from the PSE server in plain string with
        vcard format, and store it in a local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible filters:

        :string Format:

        	Items vcard format.

        	Possible values:

        	:"vcard21" (default):
        	:"vcard30":

        :string Order:

        	Items order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset (default 0):

        	Offset of the first item.

        :uint16 MaxCount (default 65535):

        	Maximum number of items.

        :array{string} Fields (default all fields):

        	Item vcard fields.

        	See **ListFilterFields()** for possible values.

        :array{string} FilterAll:

        	Filter items by fields using AND logic, cannot be used together with
        	**FilterAny**.

        	See **ListFilterFields()** for possible values.

        :array{string} FilterAny:

        	Filter items by fields using OR logic, cannot be used together with
        	**FilterAll**.

        	See **ListFilterFields()** for possible values.

        :bool ResetNewMissedCalls:

        	Reset new the missed calls items, shall only be used for folders mch and
        	cch.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Forbidden:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="List", input_signature="a{sv}", result_signature="a(ss)", input_args_names=("filters",))
    async def list(self, filters: Dict[str, Tuple[str, Any]]) -> List[Tuple[str, str]]:
        """
        Returns array of vcard-listing data where every entry consists of a pair of
        strings containing the vcard handle and the contact name.

        For example:

        :"1.vcf": "John"

        Possible filters:

        :string Order:

        	Contact order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset:

        	Start offset.

        :uint16 MaxCount:

        	Maximum number of contacts.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Forbidden:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Pull", input_signature="ssa{sv}", result_signature="oa{sv}", input_args_names=("vcard","targetfile","filters",))
    async def pull(self, vcard: str, targetfile: str, filters: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the vcard in the current phonebook object and store it in a local
        file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible filters:

        :string Format:

        	Contact data format.

        	Possible values:

        	:"":
        	:"vcard21":
        	:"vcard30":

        :array{string} Fields:

        	See **ListFilterFields()** for possible values.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Search", input_signature="ssa{sv}", result_signature="a(ss)", input_args_names=("field","value","filters",))
    async def search(self, field: str, value: str, filters: Dict[str, Tuple[str, Any]]) -> List[Tuple[str, str]]:
        """
        Searches for entries matching the given condition and return an array of
        vcard-listing data where every entry consists of a pair of strings containing
        the vcard handle and the contact name.

        Possible field values:

        	:"name" (default):

        		Search by name.

        	:"number":

        		Search by number.

        	:"sound":

        		Search by sound.

        value: the string value to search for

        Possible filters:

        :string Order:

        	Contact order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset:

        	Start offset.

        :uint16 MaxCount:

        	Maximum number of contacts.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="GetSize", input_signature="", result_signature="q", input_args_names=())
    async def get_size(self) -> int:
        """
        Returns the number of entries in the selected phonebook object that are actually
        used (i.e. indexes that correspond to non-NULL entries).

        Possible errors:

        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UpdateVersion", input_signature="", result_signature="", input_args_names=())
    async def update_version(self):
        """
        Attempts to update PrimaryCounter and SecondaryCounter.

        Possible errors:

        :org.bluez.obex.Error.NotSupported:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="ListFilterFields", input_signature="", result_signature="as", input_args_names=())
    async def list_filter_fields(self) -> List[str]:
        """
        Returns all Available fields that can be used in Fields filter.

        Possible return:

        :"VERSION":
        :"FN":
        :"N":
        :"PHOTO":
        :"BDAY":
        :"ADR":
        :"LABEL":
        :"TEL":
        :"EMAIL":
        :"MAILER":
        :"TZ":
        :"GEO":
        :"TITLE":
        :"ROLE":
        :"LOGO":
        :"AGENT":
        :"ORG":
        :"NOTE":
        :"REV":
        :"SOUND":
        :"URL":
        :"UID":
        :"KEY":
        :"NICKNAME":
        :"CATEGORIES":
        :"PROID":
        :"CLASS":
        :"SORT-STRING":
        :"X-IRMC-CALL-DATETIME":
        :"X-BT-SPEEDDIALKEY":
        :"X-BT-UCI":
        :"X-BT-UID":
        :"BIT-{#}":

        Possible errors: None
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Folder", property_signature="s")
    def folder(self) -> str:
        """
        Current folder.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="DatabaseIdentifier", property_signature="s")
    def database_identifier(self) -> str:
        """
        128 bits persistent database identifier.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property_async(property_name="PrimaryCounter", property_signature="s")
    def primary_counter(self) -> str:
        """
        128 bits primary version counter.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property_async(property_name="SecondaryCounter", property_signature="s")
    def secondary_counter(self) -> str:
        """
        128 bits secondary version counter.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property_async(property_name="FixedImageSize", property_signature="b")
    def fixed_image_size(self) -> bool:
        """
        Indicate support for fixed image size.

        Possible values:

        	True if image is JPEG 300x300 pixels otherwise False.
        """
        raise NotImplementedError


class PhonebookAccess1Interface(DbusInterfaceCommon, interface_name="org.bluez.obex.PhonebookAccess1"):
    @dbus_method(method_name="Select", input_signature="ss")
    def select(self, location: str, phonebook: str):
        """
        Selects the phonebook object for other operations.

        Should be call before all the other operations.

        Possible location values:

        :"int", "internal" (default):

        	Store in the Internal memory.

        :"sim{#}":

        	Store in the sim number.

        Possible phonebook values:

        :"pb":

        	Store as contact.

        :"ich":

        	Store as incoming call.

        :"och":

        	Store as outgoing call.

        :"mch":

        	Store as missing call.

        :"cch":

        	Store as a combination of incoming, outgoing and missing call.

        "spd":

        	Store as speed dials entry ( only for "internal" )

        "fav":

        	Store as favorites entry ( only for "internal" )

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="PullAll", input_signature="sa{sv}")
    def pull_all(self, targetfile: str, filters: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Returns the entire phonebook object from the PSE server in plain string with
        vcard format, and store it in a local file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible filters:

        :string Format:

        	Items vcard format.

        	Possible values:

        	:"vcard21" (default):
        	:"vcard30":

        :string Order:

        	Items order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset (default 0):

        	Offset of the first item.

        :uint16 MaxCount (default 65535):

        	Maximum number of items.

        :array{string} Fields (default all fields):

        	Item vcard fields.

        	See **ListFilterFields()** for possible values.

        :array{string} FilterAll:

        	Filter items by fields using AND logic, cannot be used together with
        	**FilterAny**.

        	See **ListFilterFields()** for possible values.

        :array{string} FilterAny:

        	Filter items by fields using OR logic, cannot be used together with
        	**FilterAll**.

        	See **ListFilterFields()** for possible values.

        :bool ResetNewMissedCalls:

        	Reset new the missed calls items, shall only be used for folders mch and
        	cch.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Forbidden:
        """
        raise NotImplementedError

    @dbus_method(method_name="List", input_signature="a{sv}")
    def list(self, filters: Dict[str, Tuple[str, Any]]) -> List[Tuple[str, str]]:
        """
        Returns array of vcard-listing data where every entry consists of a pair of
        strings containing the vcard handle and the contact name.

        For example:

        :"1.vcf": "John"

        Possible filters:

        :string Order:

        	Contact order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset:

        	Start offset.

        :uint16 MaxCount:

        	Maximum number of contacts.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Forbidden:
        """
        raise NotImplementedError

    @dbus_method(method_name="Pull", input_signature="ssa{sv}")
    def pull(self, vcard: str, targetfile: str, filters: Dict[str, Tuple[str, Any]]) -> Tuple[str, Dict[str, Tuple[str, Any]]]:
        """
        Retrieves the vcard in the current phonebook object and store it in a local
        file.

        If an empty target file is given, a name will be automatically generated for the
        temporary file.

        The returned path represents the newly created transfer, which should be used to
        find out if the content has been successfully transferred or if the operation
        fails.

        The properties of this transfer are also returned along with the object path, to
        avoid a call to GetProperties, see **org.bluez.obex.Transfer(5)** for the
        possible list of properties.

        Possible filters:

        :string Format:

        	Contact data format.

        	Possible values:

        	:"":
        	:"vcard21":
        	:"vcard30":

        :array{string} Fields:

        	See **ListFilterFields()** for possible values.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="Search", input_signature="ssa{sv}")
    def search(self, field: str, value: str, filters: Dict[str, Tuple[str, Any]]) -> List[Tuple[str, str]]:
        """
        Searches for entries matching the given condition and return an array of
        vcard-listing data where every entry consists of a pair of strings containing
        the vcard handle and the contact name.

        Possible field values:

        	:"name" (default):

        		Search by name.

        	:"number":

        		Search by number.

        	:"sound":

        		Search by sound.

        value: the string value to search for

        Possible filters:

        :string Order:

        	Contact order.

        	Possible values:

        	:"":
        	:"indexed":
        	:"alphanumeric":
        	:"phonetic":

        :uint16 Offset:

        	Start offset.

        :uint16 MaxCount:

        	Maximum number of contacts.

        Possible errors:

        :org.bluez.obex.Error.InvalidArguments:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="GetSize", input_signature="")
    def get_size(self) -> int:
        """
        Returns the number of entries in the selected phonebook object that are actually
        used (i.e. indexes that correspond to non-NULL entries).

        Possible errors:

        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="UpdateVersion", input_signature="")
    def update_version(self):
        """
        Attempts to update PrimaryCounter and SecondaryCounter.

        Possible errors:

        :org.bluez.obex.Error.NotSupported:
        :org.bluez.obex.Error.Forbidden:
        :org.bluez.obex.Error.Failed:
        """
        raise NotImplementedError

    @dbus_method(method_name="ListFilterFields", input_signature="")
    def list_filter_fields(self) -> List[str]:
        """
        Returns all Available fields that can be used in Fields filter.

        Possible return:

        :"VERSION":
        :"FN":
        :"N":
        :"PHOTO":
        :"BDAY":
        :"ADR":
        :"LABEL":
        :"TEL":
        :"EMAIL":
        :"MAILER":
        :"TZ":
        :"GEO":
        :"TITLE":
        :"ROLE":
        :"LOGO":
        :"AGENT":
        :"ORG":
        :"NOTE":
        :"REV":
        :"SOUND":
        :"URL":
        :"UID":
        :"KEY":
        :"NICKNAME":
        :"CATEGORIES":
        :"PROID":
        :"CLASS":
        :"SORT-STRING":
        :"X-IRMC-CALL-DATETIME":
        :"X-BT-SPEEDDIALKEY":
        :"X-BT-UCI":
        :"X-BT-UID":
        :"BIT-{#}":

        Possible errors: None
        """
        raise NotImplementedError


    @dbus_property(property_name="Folder", property_signature="s")
    def folder(self) -> str:
        """
        Current folder.
        """
        raise NotImplementedError

    @dbus_property(property_name="DatabaseIdentifier", property_signature="s")
    def database_identifier(self) -> str:
        """
        128 bits persistent database identifier.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property(property_name="PrimaryCounter", property_signature="s")
    def primary_counter(self) -> str:
        """
        128 bits primary version counter.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property(property_name="SecondaryCounter", property_signature="s")
    def secondary_counter(self) -> str:
        """
        128 bits secondary version counter.

        Possible values:

        	32-character hexadecimal such as A1A2A3A4B1B2C1C2D1D2E1E2E3E4E5E6
        """
        raise NotImplementedError

    @dbus_property(property_name="FixedImageSize", property_signature="b")
    def fixed_image_size(self) -> bool:
        """
        Indicate support for fixed image size.

        Possible values:

        	True if image is JPEG 300x300 pixels otherwise False.
        """
        raise NotImplementedError


