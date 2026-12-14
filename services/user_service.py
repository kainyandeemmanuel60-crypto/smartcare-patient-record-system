import bcrypt

from services.auth_service import AuthService
from services.database import Database
from services.security import SecuredService, requires

# Used to make a failed login for an unknown username take about as long
# as one for a real username, so attackers cannot discover valid usernames
# by timing the response.
_DUMMY_HASH = bcrypt.hashpw(b"not-a-real-password", bcrypt.gensalt(rounds=12))


class UserService(SecuredService):
    """Handles SmartCare user accounts and authentication.

    authenticate_user() is public because it is how a user signs in.
    Every other method needs a signed-in user passed as current_user.
    """

    ALLOWED_ROLES = {
        "Admin",
        "Doctor",
        "Nurse",
        "Receptionist"
    }

    @requires("manage_users")
    def create_user(self, username, password, role, staff_id=None):
        """Create a new user account with a securely hashed password."""

        username = username.strip()
        role = role.strip().title()

        if not username:
            raise ValueError("Username is required.")

        if not password or len(password) < 8:
            raise ValueError("Password must contain at least 8 characters.")

        if role not in self.ALLOWED_ROLES:
            raise ValueError("Invalid user role.")

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt(rounds=12)
        ).decode("utf-8")

        db = Database()

        try:
            if not db.connect():
                raise ConnectionError(
                    "Could not connect to SmartCare database."
                )

            query = """
                INSERT INTO users
                    (staff_id, username, password_hash, role, is_active)
                VALUES (%s, %s, %s, %s, TRUE)
            """

            db.execute_query(
                query,
                (staff_id, username, password_hash, role)
            )

            return db.fetch_one(
                """
                SELECT user_id, staff_id, username, role,
                       is_active, created_at
                FROM users
                WHERE username = %s
                """,
                (username,)
            )

        finally:
            db.close()

    def authenticate_user(self, username, password):
        """Verify login credentials and return safe account information."""

        db = Database()

        try:
            if not db.connect():
                raise ConnectionError(
                    "Could not connect to SmartCare database."
                )

            query = """
                SELECT user_id, staff_id, username,
                       password_hash, role, is_active
                FROM users
                WHERE username = %s
            """

            user = db.fetch_one(query, (username.strip(),))

            if not user or not user["is_active"]:
                # Spend the same time as a real check, then fail.
                bcrypt.checkpw(password.encode("utf-8"), _DUMMY_HASH)
                return None

            stored_hash = user["password_hash"].encode("utf-8")

            password_is_valid = bcrypt.checkpw(
                password.encode("utf-8"),
                stored_hash
            )

            if not password_is_valid:
                return None

            return {
                "user_id": user["user_id"],
                "staff_id": user["staff_id"],
                "username": user["username"],
                "role": user["role"]
            }

        finally:
            db.close()

    def get_user_by_id(self, user_id):
        """Retrieve a user without exposing the password hash.

        A user may look up their own account; looking up anyone else
        needs manage_users.
        """

        auth = AuthService()
        is_self = (
            self.current_user is not None
            and self.current_user.get("user_id") == user_id
        )

        if not is_self:
            auth.require_permission(self.current_user, "manage_users")

        db = Database()

        try:
            if not db.connect():
                raise ConnectionError(
                    "Could not connect to SmartCare database."
                )

            query = """
                SELECT user_id, staff_id, username,
                       role, is_active, created_at
                FROM users
                WHERE user_id = %s
            """

            return db.fetch_one(query, (user_id,))

        finally:
            db.close()

    @requires("manage_users")
    def get_all_users(self):
        """Retrieve all user accounts without password hashes."""

        db = Database()

        try:
            if not db.connect():
                raise ConnectionError(
                    "Could not connect to SmartCare database."
                )

            query = """
                SELECT user_id, staff_id, username,
                       role, is_active, created_at
                FROM users
                ORDER BY user_id
            """

            return db.fetch_all(query)

        finally:
            db.close()

    @requires("manage_users")
    def deactivate_user(self, user_id):
        """Deactivate an account without deleting its records."""

        if user_id == self.current_user.get("user_id"):
            raise ValueError("You cannot deactivate your own account.")

        db = Database()

        try:
            if not db.connect():
                raise ConnectionError(
                    "Could not connect to SmartCare database."
                )

            query = """
                UPDATE users
                SET is_active = FALSE
                WHERE user_id = %s
            """

            db.execute_query(query, (user_id,))

        finally:
            db.close()