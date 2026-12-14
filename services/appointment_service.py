
from services.database import Database
from services.security import SecuredService
from services.security import SecuredService, requires


class AppointmentService(SecuredService):

    def __init__(self, current_user=None):
        super().__init__(current_user)

    def create_appointment(
        self,
        patient_id,
        appointment_date,
        reason,
        staff_id=None,
        status="Scheduled"
    ):
        """Create a new patient appointment."""

        db = Database()

        try:
            db.connect()

            query = """
                INSERT INTO appointments (
                    patient_id,
                    staff_id,
                    appointment_date,
                    reason,
                    status
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING appointment_id;
            """

            result = db.fetch_one(
                query,
                (
                    patient_id,
                    staff_id,
                    appointment_date,
                    reason,
                    status
                )
            )

            return result

        finally:
            db.close()

    def get_all_appointments(self):
        """Retrieve all appointments with patient and staff names."""

        db = Database()

        try:
            db.connect()

            query = """
                SELECT
                    a.appointment_id,
                    a.patient_id,
                    a.staff_id,
                    a.appointment_date,
                    a.reason,
                    a.status,
                    a.created_at,
                    p.first_name AS patient_first_name,
                    p.last_name AS patient_last_name,
                    s.first_name AS staff_first_name,
                    s.last_name AS staff_last_name
                FROM appointments a
                LEFT JOIN patients p
                    ON a.patient_id = p.patient_id
                LEFT JOIN staff s
                    ON a.staff_id = s.staff_id
                ORDER BY a.appointment_date DESC;
            """

            return db.fetch_all(query)

        finally:
            db.close()

    def get_appointment_by_id(self, appointment_id):
        """Retrieve one appointment using its ID."""

        db = Database()

        try:
            db.connect()

            query = """
                SELECT *
                FROM appointments
                WHERE appointment_id = %s;
            """

            return db.fetch_one(query, (appointment_id,))

        finally:
            db.close()

    def get_patient_appointments(self, patient_id):
        """Retrieve appointments belonging to one patient."""

        db = Database()

        try:
            db.connect()

            query = """
                SELECT *
                FROM appointments
                WHERE patient_id = %s
                ORDER BY appointment_date DESC;
            """

            return db.fetch_all(query, (patient_id,))

        finally:
            db.close()

    
    def update_appointment_status(self, appointment_id, status):
        allowed_statuses = [
            "Scheduled",
            "Completed",
            "Cancelled",
            "Missed"
        ]

        if status not in allowed_statuses:
            raise ValueError("Invalid appointment status.")

        db = Database()

        try:
            db.connect()

            query = """
                UPDATE appointments
                SET status = %s
                WHERE appointment_id = %s;
            """

            db.execute_query(
                query,
                (status, appointment_id)
            )

            return True

        finally:
            db.close()


        if status not in allowed_statuses:
            raise ValueError("Invalid appointment status.")

        db = Database()

        try:
            db.connect()

            query = """
                UPDATE appointments
                SET status = %s
                WHERE appointment_id = %s;
            """

            db.execute_query(
                query,
                (status, appointment_id)
            )

            return True

        finally:
            db.close()

    def search_appointments(self, keyword):
        """Search appointments by patient or staff name."""

        db = Database()

        try:
            db.connect()

            search_value = f"%{keyword}%"

            query = """
                SELECT
                    a.appointment_id,
                    a.patient_id,
                    a.staff_id,
                    a.appointment_date,
                    a.reason,
                    a.status,
                    a.created_at,
                    p.first_name AS patient_first_name,
                    p.last_name AS patient_last_name,
                    s.first_name AS staff_first_name,
                    s.last_name AS staff_last_name
                FROM appointments a
                LEFT JOIN patients p
                    ON a.patient_id = p.patient_id
                LEFT JOIN staff s
                    ON a.staff_id = s.staff_id
                WHERE
                    p.first_name ILIKE %s
                    OR p.last_name ILIKE %s
                    OR s.first_name ILIKE %s
                    OR s.last_name ILIKE %s
                    OR a.reason ILIKE %s
                    OR a.status ILIKE %s
                ORDER BY a.appointment_date DESC;
            """

            return db.fetch_all(
                query,
                (
                    search_value,
                    search_value,
                    search_value,
                    search_value,
                    search_value,
                    search_value
                )
            )

        finally:
            db.close()
