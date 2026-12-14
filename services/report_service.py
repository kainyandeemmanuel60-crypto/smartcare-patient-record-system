
from services.database import Database


class ReportService:

    def get_overview_statistics(self):
        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            statistics = {}

            tables = {
                "total_patients": "patients",
                "total_staff": "staff",
                "total_medical_records": "medical_records",
                "total_appointments": "appointments"
            }

            for key, table in tables.items():
                query = f"SELECT COUNT(*) AS total FROM {table}"
                result = db.fetch_one(query)
                statistics[key] = result["total"]

            return statistics

        finally:
            db.close()

    def get_appointment_status_summary(self):
        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            query = """
                SELECT
                    status,
                    COUNT(*) AS total
                FROM appointments
                GROUP BY status
                ORDER BY status;
            """

            return db.fetch_all(query)

        finally:
            db.close()

    def get_recent_patients(self, limit=10):
        db = Database()

        try:
            if not db.connect():
                raise Exception("Could not connect to SmartCare database.")

            query = """
                SELECT
                    patient_id,
                    patient_number,
                    first_name,
                    last_name,
                    created_at
                FROM patients
                ORDER BY created_at DESC
                LIMIT %s;
            """

            return db.fetch_all(query, (limit,))

        finally:
            db.close()
