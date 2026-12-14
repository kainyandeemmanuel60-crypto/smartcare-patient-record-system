
from services.audit_service import AuditService
from services.database import Database

def test_audit_service():
    audit = AuditService()
    db = Database()

    print("\n===== SMARTCARE AUDIT SERVICE TEST =====")

    try:
        if not db.connect():
            raise Exception("Database connection failed.")

        user = db.fetch_one(
            "SELECT user_id FROM users ORDER BY user_id LIMIT 1"
        )

        db.close()

        if not user:
            raise Exception("No user account found. Create a user first.")

        user_id = user["user_id"]

        # Test recording an activity
        result = audit.log_action(
            user_id,
            "AUDIT_TEST",
            "Testing the SmartCare audit service."
        )

        print("\n1. RECORD AUDIT ACTIVITY:")
        print("SUCCESS" if result else "FAILED")

        # Test retrieving all activities
        logs = audit.get_all_logs()

        print("\n2. RETRIEVE AUDIT ACTIVITIES:")
        for log in logs:
            print(log)

        # Test retrieving activities for one user
        user_logs = audit.get_logs_by_user(user_id)

        print("\n3. RETRIEVE ACTIVITIES BY USER:")
        print(user_logs)

        print("\n===== AUDIT SERVICE TEST COMPLETED =====")

    except Exception as error:
        print("TEST ERROR:", error)

    finally:
        db.close()

if __name__ == "__main__":
    test_audit_service()