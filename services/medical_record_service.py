from services.database import Database
from services.security import SecuredService, requires


class MedicalRecordService(SecuredService):

    def __init__(self, current_user=None):
        super().__init__(current_user)
        self.db = Database()

    @requires("manage_medical_records")
    def add_medical_record(
        self,
        patient_id,
        diagnosis,
        visit_date=None,
        symptoms=None,
        treatment=None,
        notes=None
    ):
        # The author of a record is always the signed-in staff member.
        # It is no longer a parameter, so one user cannot create records
        # in someone else's name. (Admin accounts without a staff_id
        # produce records with staff_id = NULL.)
        staff_id = self.current_user.get("staff_id")

        query = """
            INSERT INTO medical_records (
                patient_id,
                staff_id,
                visit_date,
                symptoms,
                diagnosis,
                treatment,
                notes
            )
            VALUES (%s, %s, COALESCE(%s, CURRENT_TIMESTAMP),
                    %s, %s, %s, %s)
            RETURNING record_id;
        """

        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            with self.db.connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (
                        patient_id,
                        staff_id,
                        visit_date,
                        symptoms,
                        diagnosis,
                        treatment,
                        notes
                    )
                )

                record_id = cursor.fetchone()[0]
                self.db.connection.commit()
                return record_id

        except Exception:
            self.db.connection.rollback()
            raise

        finally:
            self.db.close()

    @requires("view_medical_records")
    def get_patient_medical_history(self, patient_id):

        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            return self.db.fetch_all(
                """
                SELECT
                    mr.record_id,
                    mr.patient_id,
                    mr.staff_id,
                    mr.visit_date,
                    mr.symptoms,
                    mr.diagnosis,
                    mr.treatment,
                    mr.notes,
                    s.first_name AS staff_first_name,
                    s.last_name AS staff_last_name
                FROM medical_records mr
                LEFT JOIN staff s
                    ON mr.staff_id = s.staff_id
                WHERE mr.patient_id = %s
                ORDER BY mr.visit_date DESC;
                """,
                (patient_id,)
            )

        finally:
            self.db.close()

    @requires("view_medical_records")
    def get_record_by_id(self, record_id):

        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            return self.db.fetch_one(
                """
                SELECT *
                FROM medical_records
                WHERE record_id = %s;
                """,
                (record_id,)
            )

        finally:
            self.db.close()

    @requires("view_staff")
    def get_all_staff(self):

        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            return self.db.fetch_all(
                """
                SELECT staff_id, staff_number,
                       first_name, last_name, department, position
                FROM staff
                ORDER BY first_name;
                """
            )

        finally:
            self.db.close()

    @requires("manage_medical_records")
    def update_medical_record(
        self,
        record_id,
        diagnosis,
        symptoms=None,
        treatment=None,
        notes=None
    ):

        query = """
            UPDATE medical_records
            SET diagnosis = %s,
                symptoms = %s,
                treatment = %s,
                notes = %s
            WHERE record_id = %s;
        """

        if not self.db.connect():
            raise ConnectionError("Database connection failed.")

        try:
            with self.db.connection.cursor() as cursor:
                cursor.execute(
                    query,
                    (
                        diagnosis,
                        symptoms,
                        treatment,
                        notes,
                        record_id
                    )
                )

                updated_rows = cursor.rowcount
                self.db.connection.commit()
                return updated_rows

        except Exception:
            self.db.connection.rollback()
            raise

        finally:
            self.db.close()