import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Provisioner1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Provisioner1"):
class Provisioner1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Provisioner1"):
