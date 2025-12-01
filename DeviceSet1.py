import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class DeviceSet1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.DeviceSet1"):
    @dbus_method_async(method_name="Connect", input_signature="", result_signature="", input_args_names=())
    async def connect(self):
        """
        Connects all **devices** members of the set, each member is connected in
        sequence as they were added/loaded following the same procedure as described in
        **Device1.Connect**.

        Possible errors:

        :org.bluez.Error.NotReady:
        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.AlreadyConnected:
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Disconnect", input_signature="", result_signature="", input_args_names=())
    async def disconnect(self):
        """
        Disconnects all **devices** members of the set, each member is disconnected in
        sequence as they were connected following the same procedure as described in
        **Device1.Disconnect**.

        Possible errors:

        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Adapter", property_signature="o")
    def adapter(self) -> str:
        """
        The object path of the adapter the set belongs to.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="AutoConnect", property_signature="b")
    def auto_connect(self) -> bool:
        """
        Indicates if the **devices** members of the set shall be automatically connected
        once any of its members is connected.
        """
        raise NotImplementedError

    @auto_connect.setter
    def auto_connect_set(self, value: bool):
        '''
        The setter method for `auto_connect`. DO NOT USE IT DIRECTLY,
        use `await instance.auto_connect.set_async(value)` instead.
        '''
        raise NotImplementedError

    @dbus_property_async(property_name="Devices", property_signature="ao")
    def devices(self) -> List[str]:
        """
        List of devices objects that are members of the set.
        """
        raise NotImplementedError

    @dbus_property_async(property_name="Size", property_signature="y")
    def size(self) -> int:
        """
        Set members size.
        """
        raise NotImplementedError


class DeviceSet1Interface(DbusInterfaceCommon, interface_name="org.bluez.DeviceSet1"):
    @dbus_method(method_name="Connect", input_signature="")
    def connect(self):
        """
        Connects all **devices** members of the set, each member is connected in
        sequence as they were added/loaded following the same procedure as described in
        **Device1.Connect**.

        Possible errors:

        :org.bluez.Error.NotReady:
        :org.bluez.Error.Failed:
        :org.bluez.Error.InProgress:
        :org.bluez.Error.AlreadyConnected:
        """
        raise NotImplementedError

    @dbus_method(method_name="Disconnect", input_signature="")
    def disconnect(self):
        """
        Disconnects all **devices** members of the set, each member is disconnected in
        sequence as they were connected following the same procedure as described in
        **Device1.Disconnect**.

        Possible errors:

        :org.bluez.Error.NotConnected:
        """
        raise NotImplementedError


    @dbus_property(property_name="Adapter", property_signature="o")
    def adapter(self) -> str:
        """
        The object path of the adapter the set belongs to.
        """
        raise NotImplementedError

    @dbus_property(property_name="AutoConnect", property_signature="b")
    def auto_connect(self) -> bool:
        """
        Indicates if the **devices** members of the set shall be automatically connected
        once any of its members is connected.
        """
        raise NotImplementedError

    @dbus_property(property_name="Devices", property_signature="ao")
    def devices(self) -> List[str]:
        """
        List of devices objects that are members of the set.
        """
        raise NotImplementedError

    @dbus_property(property_name="Size", property_signature="y")
    def size(self) -> int:
        """
        Set members size.
        """
        raise NotImplementedError


