
import sys

from PyQt6.QtWidgets import QApplication, QMessageBox

from services.database import Database
from ui.login_window import LoginWindow


def main():
    app = QApplication(sys.argv)

    # Check database connection before launching SmartCare
    db = Database()

    try:
        if not db.connect():
            QMessageBox.critical(
                None,
                "Database Error",
                "Could not connect to the SmartCare database."
            )
            return 1

        print("SmartCare database connected successfully!")

    except Exception as error:
        QMessageBox.critical(
            None,
            "Database Error",
            str(error)
        )
        return 1

    finally:
        db.close()

    # Launch the login window
    login_window = LoginWindow()
    login_window.show()

    # Start the application
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
