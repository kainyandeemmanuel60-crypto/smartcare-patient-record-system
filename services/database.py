
import os
import psycopg2

from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor

load_dotenv()


class Database:

    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD")
            )

            print("SmartCare database connected successfully!")
            return True

        except psycopg2.Error as error:
            self.connection = None
            print(f"Database connection failed: {error}")
            return False


    
    def fetch_one(self, query, parameters=None):
        try:
            with self.connection.cursor(
                cursor_factory=RealDictCursor
            ) as cursor:
                cursor.execute(query, parameters or ())
                result = cursor.fetchone()

                self.connection.commit()

                return dict(result) if result else None

        except Exception:
            self.connection.rollback()
            raise


    def fetch_all(self, query, parameters=None):
        with self.connection.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:
            cursor.execute(query, parameters or ())
            return [dict(row) for row in cursor.fetchall()]

    def execute_query(self, query, parameters=None):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, parameters or ())
                self.connection.commit()
                return cursor.rowcount

        except psycopg2.Error:
            self.connection.rollback()
            raise

    def close(self):
        if self.connection is not None:
            self.connection.close()
            self.connection = None
            print("Database connection closed.")
