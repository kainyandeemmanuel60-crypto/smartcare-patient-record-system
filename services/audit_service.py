
from services.database import Database

class AuditService:
    """Records and retrieves important SmartCare system activities."""

    def log_action(self, user_id, action, description=None):
        """Save an activity to the audit_logs table."""

        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            query = """
                INSERT INTO audit_logs
                    (user_id, action, description, created_at)
                VALUES (%s, %s, %s, CURRENT_TIMESTAMP)
            """

            db.execute_query(
                query,
                (user_id, action, description)
            )

            return True

        finally:
            db.close()

    def get_all_logs(self, limit=100):
        """Retrieve the latest audit records."""

        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    description,
                    created_at
                FROM audit_logs
                ORDER BY created_at DESC
                LIMIT %s
            """

            return db.fetch_all(query, (limit,))

        finally:
            db.close()

    def get_logs_by_user(self, user_id, limit=100):
        """Retrieve audit records for a particular user."""

        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            query = """
                SELECT
                    log_id,
                    user_id,
                    action,
                    description,
                    created_at
                FROM audit_logs
                WHERE user_id = %s
                ORDER BY created_at DESC
                LIMIT %s
            """

            return db.fetch_all(query, (user_id, limit))

        finally:
            db.close()