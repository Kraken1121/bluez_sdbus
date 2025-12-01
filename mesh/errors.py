from sdbus import DbusFailedError


class AlreadyExistsError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.AlreadyExists"

class BusyError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.Busy"

class DoesNotExistError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.DoesNotExist"

class FailedError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.Failed"

class InProgressError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.InProgress"

class InvalidArgumentsError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.InvalidArguments"

class NotAuthorizedError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.NotAuthorized"

class NotFoundError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.NotFound"

class NotSupportedError(DbusFailedError):
    dbus_error_name = "org.bluez.mesh.Error.NotSupported"

