import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class ProvisionAgent1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.mesh.ProvisionAgent1"):
    @dbus_method_async(method_name="PrivateKey", input_signature="", result_signature="ay", input_args_names=())
    async def private_key(self) -> List[int]:
        """
        This method is called during provisioning if the Provisioner
        has requested Out-Of-Band ECC key exchange. The Private key is
        returned to the Daemon, and the Public Key is delivered to the
        remote Provisioner using a method that does not involve the
        Bluetooth Mesh system. The Private Key returned must be 32
        octets in size, or the Provisioning procedure will fail and be
        canceled.

        This function will only be called if the Provisioner has
        requested pre-determined keys to be exchanged Out-of-Band, and
        the local role is Unprovisioned device.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PublicKey", input_signature="", result_signature="ay", input_args_names=())
    async def public_key(self) -> List[int]:
        """
        This method is called during provisioning if the local device is
        the Provisioner, and is requestng Out-Of-Band ECC key exchange.
        The Public key is returned to the Daemon that is the matched
        pair of the Private key of the remote device. The Public Key
        returned must be 64 octets in size, or the Provisioning
        procedure will fail and be canceled.

        This function will only be called if the Provisioner has
        requested pre-determined keys to be exchanged Out-of-Band, and
        the local role is Provisioner.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DisplayString", input_signature="s", result_signature="", input_args_names=("value",))
    async def display_string(self, value: str):
        """
        This method is called when the Daemon has something important
        for the Agent to Display, but does not require any additional
        input locally. For instance: "Enter "ABCDE" on remote device".
        """
        raise NotImplementedError

    @dbus_method_async(method_name="DisplayNumeric", input_signature="su", result_signature="", input_args_names=("type","number",))
    async def display_numeric(self, type: str, number: int):
        """
        This method is called when the Daemon has something important
        for the Agent to Display, but does not require any additional
        input locally. For instance: "Enter 14939264 on remote device".

        The type parameter indicates the display method. Allowed values
        are:
            "blink" - Locally blink LED
            "beep" - Locally make a noise
            "vibrate" - Locally vibrate
            "out-numeric" - Display value to enter remotely
            "push" - Request pushes on remote button
            "twist" - Request twists on remote knob

        The number parameter is the specific value represented by the
        Prompt.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PromptNumeric", input_signature="s", result_signature="u", input_args_names=("type",))
    async def prompt_numeric(self, type: str) -> int:
        """
        This method is called when the Daemon requests the user to
        enter a decimal value between 1-99999999.

        The type parameter indicates the input method. Allowed values
        are:
            "blink" - Enter times remote LED blinked
            "beep" - Enter times remote device beeped
            "vibrate" - Enter times remote device vibrated
            "in-numeric" - Enter remotely displayed value
            "push" - Push local button remotely requested times
            "twist" - Twist local knob remotely requested times

        This agent should prompt the user for specific input. For
        instance: "Enter value being displayed by remote device".
        """
        raise NotImplementedError

    @dbus_method_async(method_name="PromptStatic", input_signature="s", result_signature="ay", input_args_names=("type",))
    async def prompt_static(self, type: str) -> List[int]:
        """
        This method is called when the Daemon requires a 16 octet byte
        array, as an Out-of-Band authentication.

        The type parameter indicates the input method. Allowed values
        are:
            "static-oob" - return 16 octet array
            "in-alpha" - return 16 octet alpha array

        The Static data returned must be 16 octets in size, or the
        Provisioning procedure will fail and be canceled. If input type
        is "in-alpha", the printable characters should be
        left-justified, with trailing 0x00 octets filling the remaining
        bytes.
        """
        raise NotImplementedError

    @dbus_method_async(method_name="Cancel", input_signature="", result_signature="", input_args_names=())
    async def cancel(self):
        """
        This method gets called by the daemon to cancel any existing
        Agent Requests. When called, any pending user input should be
        canceled, and any display requests removed.
        """
        raise NotImplementedError


    @dbus_property_async(property_name="Capabilities", property_signature="as")
    def capabilities(self) -> List[str]:
        """
        An array of strings with the following allowed values:
            "blink"
            "beep"
            "vibrate"
            "out-numeric"
            "out-alpha"
            "push"
            "twist"
            "in-numeric"
            "in-alpha"
            "static-oob"
            "public-oob"
        """
        raise NotImplementedError

    @dbus_property_async(property_name="OutOfBandInfo", property_signature="as")
    def out_of_band_info(self) -> List[str]:
        """
        Indicates availability of OOB data. An array of strings with the
        following allowed values:
            "other"
            "uri"
            "machine-code-2d"
            "bar-code"
            "nfc"
            "number"
            "string"
            "on-box"
            "in-box"
            "on-paper",
            "in-manual"
            "on-device"
        """
        raise NotImplementedError

    @dbus_property_async(property_name="URI", property_signature="s")
    def uri(self) -> str:
        """
        Uniform Resource Identifier points to out-of-band (OOB)
        information (e.g., a public key)
        """
        raise NotImplementedError


class ProvisionAgent1Interface(DbusInterfaceCommon, interface_name="org.bluez.mesh.ProvisionAgent1"):
    @dbus_method(method_name="PrivateKey", input_signature="")
    def private_key(self) -> List[int]:
        """
        This method is called during provisioning if the Provisioner
        has requested Out-Of-Band ECC key exchange. The Private key is
        returned to the Daemon, and the Public Key is delivered to the
        remote Provisioner using a method that does not involve the
        Bluetooth Mesh system. The Private Key returned must be 32
        octets in size, or the Provisioning procedure will fail and be
        canceled.

        This function will only be called if the Provisioner has
        requested pre-determined keys to be exchanged Out-of-Band, and
        the local role is Unprovisioned device.
        """
        raise NotImplementedError

    @dbus_method(method_name="PublicKey", input_signature="")
    def public_key(self) -> List[int]:
        """
        This method is called during provisioning if the local device is
        the Provisioner, and is requestng Out-Of-Band ECC key exchange.
        The Public key is returned to the Daemon that is the matched
        pair of the Private key of the remote device. The Public Key
        returned must be 64 octets in size, or the Provisioning
        procedure will fail and be canceled.

        This function will only be called if the Provisioner has
        requested pre-determined keys to be exchanged Out-of-Band, and
        the local role is Provisioner.
        """
        raise NotImplementedError

    @dbus_method(method_name="DisplayString", input_signature="s")
    def display_string(self, value: str):
        """
        This method is called when the Daemon has something important
        for the Agent to Display, but does not require any additional
        input locally. For instance: "Enter "ABCDE" on remote device".
        """
        raise NotImplementedError

    @dbus_method(method_name="DisplayNumeric", input_signature="su")
    def display_numeric(self, type: str, number: int):
        """
        This method is called when the Daemon has something important
        for the Agent to Display, but does not require any additional
        input locally. For instance: "Enter 14939264 on remote device".

        The type parameter indicates the display method. Allowed values
        are:
            "blink" - Locally blink LED
            "beep" - Locally make a noise
            "vibrate" - Locally vibrate
            "out-numeric" - Display value to enter remotely
            "push" - Request pushes on remote button
            "twist" - Request twists on remote knob

        The number parameter is the specific value represented by the
        Prompt.
        """
        raise NotImplementedError

    @dbus_method(method_name="PromptNumeric", input_signature="s")
    def prompt_numeric(self, type: str) -> int:
        """
        This method is called when the Daemon requests the user to
        enter a decimal value between 1-99999999.

        The type parameter indicates the input method. Allowed values
        are:
            "blink" - Enter times remote LED blinked
            "beep" - Enter times remote device beeped
            "vibrate" - Enter times remote device vibrated
            "in-numeric" - Enter remotely displayed value
            "push" - Push local button remotely requested times
            "twist" - Twist local knob remotely requested times

        This agent should prompt the user for specific input. For
        instance: "Enter value being displayed by remote device".
        """
        raise NotImplementedError

    @dbus_method(method_name="PromptStatic", input_signature="s")
    def prompt_static(self, type: str) -> List[int]:
        """
        This method is called when the Daemon requires a 16 octet byte
        array, as an Out-of-Band authentication.

        The type parameter indicates the input method. Allowed values
        are:
            "static-oob" - return 16 octet array
            "in-alpha" - return 16 octet alpha array

        The Static data returned must be 16 octets in size, or the
        Provisioning procedure will fail and be canceled. If input type
        is "in-alpha", the printable characters should be
        left-justified, with trailing 0x00 octets filling the remaining
        bytes.
        """
        raise NotImplementedError

    @dbus_method(method_name="Cancel", input_signature="")
    def cancel(self):
        """
        This method gets called by the daemon to cancel any existing
        Agent Requests. When called, any pending user input should be
        canceled, and any display requests removed.
        """
        raise NotImplementedError


    @dbus_property(property_name="Capabilities", property_signature="as")
    def capabilities(self) -> List[str]:
        """
        An array of strings with the following allowed values:
            "blink"
            "beep"
            "vibrate"
            "out-numeric"
            "out-alpha"
            "push"
            "twist"
            "in-numeric"
            "in-alpha"
            "static-oob"
            "public-oob"
        """
        raise NotImplementedError

    @dbus_property(property_name="OutOfBandInfo", property_signature="as")
    def out_of_band_info(self) -> List[str]:
        """
        Indicates availability of OOB data. An array of strings with the
        following allowed values:
            "other"
            "uri"
            "machine-code-2d"
            "bar-code"
            "nfc"
            "number"
            "string"
            "on-box"
            "in-box"
            "on-paper",
            "in-manual"
            "on-device"
        """
        raise NotImplementedError

    @dbus_property(property_name="URI", property_signature="s")
    def uri(self) -> str:
        """
        Uniform Resource Identifier points to out-of-band (OOB)
        information (e.g., a public key)
        """
        raise NotImplementedError


