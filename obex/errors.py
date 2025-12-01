from sdbus import DbusFailedError


class AlreadyExistsError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.AlreadyExists"

class CanceledError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.Canceled"

class DoesNotExistError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.DoesNotExist"

class FailedError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.Failed"

class ForbiddenError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.Forbidden"

class InProgressError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.InProgress"

class InvalidArgumentsError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.InvalidArguments"

class NotAuthorizedError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.NotAuthorized"

class NotInProgressError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.NotInProgress"

class NotSupportedError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.NotSupported"

class RejectedError(DbusFailedError):
    dbus_error_name = "org.bluez.obex.Error.Rejected"

