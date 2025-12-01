from sdbus import DbusFailedError


class A2DPError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.A2DP"

class AlreadyConnectedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AlreadyConnected"

class AlreadyExistsError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AlreadyExists"

class AuthenticationCanceledError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AuthenticationCanceled"

class AuthenticationFailedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AuthenticationFailed"

class AuthenticationRejectedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AuthenticationRejected"

class AuthenticationTimeoutError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.AuthenticationTimeout"

class BREDRError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.BREDR"

class CanceledError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.Canceled"

class ConnectionAttemptFailedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.ConnectionAttemptFailed"

class DoesNotExistError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.DoesNotExist"

class FailedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.Failed"

class HealthErrorError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.HealthError"

class ImproperlyConfiguredError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.ImproperlyConfigured"

class InProgressError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.InProgress"

class InvalidArgumentsError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.InvalidArguments"

class InvalidLengthError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.InvalidLength"

class InvalidOffsetError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.InvalidOffset"

class InvalidValueLengthError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.InvalidValueLength"

class NotAcquiredError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotAcquired"

class NotAllowedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotAllowed"

class NotAuthorizedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotAuthorized"

class NotAvailableError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotAvailable"

class NotConnectedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotConnected"

class NotFoundError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotFound"

class NotPermittedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotPermitted"

class NotReadyError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotReady"

class NotSupportedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.NotSupported"

class OutOfRangeError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.OutOfRange"

class RejectedError(DbusFailedError):
    dbus_error_name = "org.bluez.Error.Rejected"

