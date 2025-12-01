import sdbus
from sdbus import dbus_method_async, dbus_method, dbus_property_async, dbus_signal_async, dbus_property, DbusInterfaceCommonAsync, DbusInterfaceCommon
from typing import Any, List, Dict, Tuple


class ThermometerWatcher1InterfaceAsync(DbusInterfaceCommonAsync, interface_name="org.bluez.ThermometerWatcher1"):
    @dbus_method_async(method_name="MeasurementReceived", input_signature="a{sv}", result_signature="", input_args_names=("measurement",))
    async def measurement_received(self, measurement: Dict[str, Tuple[str, Any]]):
        """
        This callback gets called when a measurement has been
        scanned in the thermometer.

        Measurement:

            int16 Exponent:
            int32 Mantissa:

                Exponent and Mantissa values as
                extracted from float value defined by
                IEEE-11073-20601.

                Measurement value is calculated as
                (Mantissa) * (10^Exponent)

                For special cases Exponent is
                set to 0 and Mantissa is set to
                one of following values:

                +(2^23 - 1)    NaN (invalid or
                        missing data)
                -(2^23)        NRes
                +(2^23 - 2)    +Infinity
                -(2^23 - 2)    -Infinity

            string Unit:

                Possible values: "celsius" or
                        "fahrenheit"

            uint64 Time (optional):

                Time of measurement, if
                supported by device.
                Expressed in seconds since epoch.

            string Type (optional):

                Only present if measurement type
                is known.

                Possible values: "armpit", "body",
                    "ear", "finger", "intestines",
                    "mouth", "rectum", "toe",
                    "tympanum"

            string Measurement:

                Possible values: "final" or
                        "intermediate"
        """
        raise NotImplementedError


class ThermometerWatcher1Interface(DbusInterfaceCommon, interface_name="org.bluez.ThermometerWatcher1"):
    @dbus_method(method_name="MeasurementReceived", input_signature="a{sv}")
    def measurement_received(self, measurement: Dict[str, Tuple[str, Any]]):
        """
        This callback gets called when a measurement has been
        scanned in the thermometer.

        Measurement:

            int16 Exponent:
            int32 Mantissa:

                Exponent and Mantissa values as
                extracted from float value defined by
                IEEE-11073-20601.

                Measurement value is calculated as
                (Mantissa) * (10^Exponent)

                For special cases Exponent is
                set to 0 and Mantissa is set to
                one of following values:

                +(2^23 - 1)    NaN (invalid or
                        missing data)
                -(2^23)        NRes
                +(2^23 - 2)    +Infinity
                -(2^23 - 2)    -Infinity

            string Unit:

                Possible values: "celsius" or
                        "fahrenheit"

            uint64 Time (optional):

                Time of measurement, if
                supported by device.
                Expressed in seconds since epoch.

            string Type (optional):

                Only present if measurement type
                is known.

                Possible values: "armpit", "body",
                    "ear", "finger", "intestines",
                    "mouth", "rectum", "toe",
                    "tympanum"

            string Measurement:

                Possible values: "final" or
                        "intermediate"
        """
        raise NotImplementedError


