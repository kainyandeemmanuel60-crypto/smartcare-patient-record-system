from services.database import Database
from services.security import SecuredService, requires


class PatientService(SecuredService):
    def __init__(self, current_user=None):
        super().__init__(current_user)
        self.db = Database()

    @requires("register_patients")
    def register_patient(
        self,
        patient_number,
        first_name,
        last_name,
        date_of_birth,
        gender,
        phone=None,
        email=None,
        address=None,
    ):
        query = """
            INSERT INTO patients (
                patient_number,
                first_name,
                last_name,
                date_of_birth,
                gender,
                phone,
                email,
                address
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING patient_id;
        """

        if not self.db.connect():
            raise ConnectionError(
                "SmartCare database connection failed."
            )

        try:
            result = self.db.fetch_one(
                query,
                (
                    patient_number,
                    first_name,
                    last_name,
                    date_of_birth,
                    gender,
                    phone,
                    email,
                    address,
                ),
            )
            self.db.connection.commit()
            return result

        except Exception:
            self.db.connection.rollback()
            raise

        finally:
            self.db.close()

    @requires("view_patients")
    def get_all_patients(self):
        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            return self.db.fetch_all("""
                SELECT *
                FROM patients
                ORDER BY patient_id DESC;
            """)
        finally:
            self.db.close()

    @requires("view_patients")
    def search_patient(self, search_term):
        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            search_pattern = f"%{search_term}%"

            return self.db.fetch_all("""
                SELECT *
                FROM patients
                WHERE patient_number ILIKE %s
                   OR first_name ILIKE %s
                   OR last_name ILIKE %s
                ORDER BY patient_id DESC;
            """, (
                search_pattern,
                search_pattern,
                search_pattern,
            ))
        finally:
            self.db.close()

    @requires("view_patients")
    def get_patient_by_id(self, patient_id):
        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            return self.db.fetch_one("""
                SELECT *
                FROM patients
                WHERE patient_id = %s;
            """, (patient_id,))
        finally:
            self.db.close()