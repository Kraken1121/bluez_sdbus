import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class Application1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.Application1"):
    """
    An application is a collection of elements that host SIG defined and vendor
    specific models. It is expected that an application implements
    org.freedesktop.DBus.ObjectManager interface at app_root path.

    An example mesh application hierarchy may look like this:

    -> /com/example
      |   - org.freedesktop.DBus.ObjectManager
      |
      -> /com/example/application
      |   - org.bluez.mesh.Application1
      |   - org.bluez.mesh.Attention1 (optional)
      |   - org.bluez.mesh.Provisioner1 (optional,Provisioner)
      |
      -> /com/example/agent
      |   - org.bluez.mesh.ProvisionAgent1
      |
      -> /com/example/ele00
      |   - org.bluez.mesh.Element1
      |
      -> /com/example/ele01
      |   - org.bluez.mesh.Element1
      |
      ...
      -> /com/example/elexx
          - org.bluez.mesh.Element1
    """

    @dbus_method_async(method_name="JoinComplete", input_signature="t", result_signature="", input_args_names=("token",))
    async def join_complete(self, token: int):
        """
        This method is called when the node provisioning initiated
        by a Join() method call successfully completed.

        The token parameter serves as a unique identifier of the
        particular node. The token must be preserved by the application
        in order to authenticate itself to the mesh daemon and attach to
        the network as a mesh node by calling Attach() method or
        permanently remove the identity of the mesh node by calling
        Leave() method.

        If this method returns an error, the daemon will assume that the
        application failed to preserve the token, and will remove the
        freshly created node.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="JoinFailed", input_signature="s", result_signature="", input_args_names=("reason",))
    async def join_failed(self, reason: str):
        """
        This method is called when the node provisioning initiated by
        Join() has failed.

        The reason parameter identifies the reason for provisioning
        failure. The defined values are: "timeout", "bad-pdu",
        "confirmation-failed", "out-of-resources", "decryption-error",
        "unexpected-error", "cannot-assign-addresses".
        """
        raise NotImplementedError


    @dbus_property_async(property_name="CompanyID", property_signature="q")
    def company_id(self) -> int:
        """
        A 16-bit Bluetooth-assigned Company Identifier of the vendor as
        defined by Bluetooth SIG
        """
        raise NotImplementedError

    @dbus_property_async(property_name="ProductID", property_signature="q")
    def product_id(self) -> int:
        """
        A 16-bit vendor-assigned product identifier
        """
        raise NotImplementedError

    @dbus_property_async(property_name="VersionID", property_signature="q")
    def version_id(self) -> int:
        """
        A 16-bit vendor-assigned product version identifier
        """
        raise NotImplementedError

    @dbus_property_async(property_name="CRPL", property_signature="q")
    def crpl(self) -> int:
        """
        A 16-bit minimum number of replay protection list entries
        """
        raise NotImplementedError


class Application1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.Application1"):
    """
    An application is a collection of elements that host SIG defined and vendor
    specific models. It is expected that an application implements
    org.freedesktop.DBus.ObjectManager interface at app_root path.

    An example mesh application hierarchy may look like this:

    -> /com/example
      |   - org.freedesktop.DBus.ObjectManager
      |
      -> /com/example/application
      |   - org.bluez.mesh.Application1
      |   - org.bluez.mesh.Attention1 (optional)
      |   - org.bluez.mesh.Provisioner1 (optional,Provisioner)
      |
      -> /com/example/agent
      |   - org.bluez.mesh.ProvisionAgent1
      |
      -> /com/example/ele00
      |   - org.bluez.mesh.Element1
      |
      -> /com/example/ele01
      |   - org.bluez.mesh.Element1
      |
      ...
      -> /com/example/elexx
          - org.bluez.mesh.Element1
    """

    @dbus_method(method_name="JoinComplete", input_signature="t")
    def join_complete(self, token: int):
        """
        This method is called when the node provisioning initiated
        by a Join() method call successfully completed.

        The token parameter serves as a unique identifier of the
        particular node. The token must be preserved by the application
        in order to authenticate itself to the mesh daemon and attach to
        the network as a mesh node by calling Attach() method or
        permanently remove the identity of the mesh node by calling
        Leave() method.

        If this method returns an error, the daemon will assume that the
        application failed to preserve the token, and will remove the
        freshly created node.
        """
        raise NotImplementedError

    @dbus_method(method_name="JoinFailed", input_signature="s")
    def join_failed(self, reason: str):
        """
        This method is called when the node provisioning initiated by
        Join() has failed.

        The reason parameter identifies the reason for provisioning
        failure. The defined values are: "timeout", "bad-pdu",
        "confirmation-failed", "out-of-resources", "decryption-error",
        "unexpected-error", "cannot-assign-addresses".
        """
        raise NotImplementedError


    @dbus_property(property_name="CompanyID", property_signature="q")
    def company_id(self) -> int:
        """
        A 16-bit Bluetooth-assigned Company Identifier of the vendor as
        defined by Bluetooth SIG
        """
        raise NotImplementedError

    @dbus_property(property_name="ProductID", property_signature="q")
    def product_id(self) -> int:
        """
        A 16-bit vendor-assigned product identifier
        """
        raise NotImplementedError

    @dbus_property(property_name="VersionID", property_signature="q")
    def version_id(self) -> int:
        """
        A 16-bit vendor-assigned product version identifier
        """
        raise NotImplementedError

    @dbus_property(property_name="CRPL", property_signature="q")
    def crpl(self) -> int:
        """
        A 16-bit minimum number of replay protection list entries
        """
        raise NotImplementedError


