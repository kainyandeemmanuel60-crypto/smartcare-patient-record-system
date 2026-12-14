
from services.database import Database


class StaffService:

    def register_staff(
        self,
        staff_number,
        first_name,
        last_name,
        email,
        phone=None,
        department=None,
        position=None
    ):
        db = Database()

        try:
            if not db.connect():
                raise ConnectionError("Could not connect to SmartCare database.")

            query = """
                INSERT INTO staff (
                    staff_number,
                    first_name,
                    last_name,
                    email,
                    phone,
                    department,
                    position
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            db.execute_query(
                query,
                (
                    staff_number,
                    first_name,
                    last_name,
                    email,
                    phone,
                    department,
                    position
                )
            )

            return db.fetch_one(
                "SELECT * FROM staff WHERE staff_number = %s",
                (staff_number,)
            )

        finally:
            db.close()

    def get_all_staff(self):
        db = Database()

        try:
            if not db.connect():
                raise ConnectionError("Database connection failed.")

            return db.fetch_all(
                "SELECT * FROM staff ORDER BY staff_id DESC"
            )

        finally:
            db.close()

    def get_staff_by_id(self, staff_id):
        db = Database()

        try:
            if not db.connect():
                raise ConnectionError("Database connection failed.")

            return db.fetch_one(
                "SELECT * FROM staff WHERE staff_id = %s",
                (staff_id,)
            )

        finally:
            db.close()

    def search_staff(self, keyword):
        db = Database()

        try:
            if not db.connect():
                raise ConnectionError("Database connection failed.")

            search_value = f"%{keyword}%"

            query = """
                SELECT * FROM staff
                WHERE staff_number ILIKE %s
                   OR first_name ILIKE %s
                   OR last_name ILIKE %s
                   OR email ILIKE %s
                   OR department ILIKE %s
                ORDER BY staff_id DESC
            """

            return db.fetch_all(
                query,
                (
                    search_value,
                    search_value,
                    search_value,
                    search_value,
                    search_value
                )
            )

        finally:
            db.close()

    def update_staff(
        self,
        staff_id,
        first_name,
        last_name,
        email,
        phone=None,
        department=None,
        position=None
    ):
        db = Database()

        try:
            if not db.connect():
                raise ConnectionError("Database connection failed.")

            query = """
                UPDATE staff
                SET first_name = %s,
                    last_name = %s,
                    email = %s,
                    phone = %s,
                    department = %s,
                    position = %s
                WHERE staff_id = %s
            """

            return db.execute_query(
                query,
                (
                    first_name,
                    last_name,
                    email,
                    phone,
                    department,
                    position,
                    staff_id
                )
            ) > 0

        finally:
            db.close()
