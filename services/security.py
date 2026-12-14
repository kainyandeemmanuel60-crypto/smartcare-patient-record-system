from functools import wraps

from services.auth_service import AuthService

_auth = AuthService()


class SecuredService:
    """Base class for every service that touches protected data.

    The signed-in user is given to the service when it is created, so the
    permission check happens here in the service layer and cannot be
    skipped by a screen forgetting to call it.
    """

    def __init__(self, current_user=None):
        self.current_user = current_user


def requires(permission):
    """Decorator: block the method unless current_user has `permission`.

    Raises PermissionError before any database work is done.
    """

    def decorator(method):
        @wraps(method)
        def wrapper(self, *args, **kwargs):
            _auth.require_permission(self.current_user, permission)
            return method(self, *args, **kwargs)

        return wrapper

    return decorator