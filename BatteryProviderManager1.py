import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class BatteryProviderManager1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.BatteryProviderManager1"):
    """
    A battery provider starts by registering itself as a battery provider with the
    **RegisterBatteryProvider()** method passing an object path as the provider ID.
    Then, it can start exposing **org.bluez.BatteryProvider(5)** objects having the
    path starting with the given provider ID. It can also remove objects at any
    time.
    The objects and their properties exposed by battery providers will be reflected
    on **org.bluez.Battery(5)** interface.

    **bluetoothd(8)** will stop monitoring these exposed and removed objects after
    UnregisterBatteryProvider is called for that provider ID.
    """

    @dbus_method_async(method_name="RegisterBatteryProvider", input_signature="o", result_signature="", input_args_names=("provider",))
    async def register_battery_provider(self, provider: str):
        """
        Registers a battery provider. A registered battery provider can then expose
        objects with **org.bluez.BatteryProvider(5)** interface.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="UnregisterBatteryProvider", input_signature="o", result_signature="", input_args_names=("provider",))
    async def unregister_battery_provider(self, provider: str):
        """
        Unregisters a battery provider previously registered with
        **RegisterBatteryProvider()**. After unregistration, the
        **org.bluez.BatteryProvider(5)** objects provided by this client are ignored by
        **bluetoothd(8)**.
        """
        raise NotImplementedError


class BatteryProviderManager1Interface(DbusInterfaceCommon, interface_name="org.bluez.BatteryProviderManager1"):
    """
    A battery provider starts by registering itself as a battery provider with the
    **RegisterBatteryProvider()** method passing an object path as the provider ID.
    Then, it can start exposing **org.bluez.BatteryProvider(5)** objects having the
    path starting with the given provider ID. It can also remove objects at any
    time.
    The objects and their properties exposed by battery providers will be reflected
    on **org.bluez.Battery(5)** interface.

    **bluetoothd(8)** will stop monitoring these exposed and removed objects after
    UnregisterBatteryProvider is called for that provider ID.
    """

    @dbus_method(method_name="RegisterBatteryProvider", input_signature="o")
    def register_battery_provider(self, provider: str):
        """
        Registers a battery provider. A registered battery provider can then expose
        objects with **org.bluez.BatteryProvider(5)** interface.
        """
        raise NotImplementedError

    @dbus_method(method_name="UnregisterBatteryProvider", input_signature="o")
    def unregister_battery_provider(self, provider: str):
        """
        Unregisters a battery provider previously registered with
        **RegisterBatteryProvider()**. After unregistration, the
        **org.bluez.BatteryProvider(5)** objects provided by this client are ignored by
        **bluetoothd(8)**.
        """
        raise NotImplementedError


