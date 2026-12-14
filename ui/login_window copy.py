from services.audit_service import AuditService
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QCheckBox,
    QVBoxLayout,
    QMessageBox
)
from PyQt6.QtCore import Qt

from services.user_service import UserService
from ui.patient_dashboard import PatientDashboard

class LoginWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.user_service = UserService()
        self.dashboard = None

        self.setWindowTitle("SmartCare | Staff Login")
        self.setFixedSize(450, 520)

        self.build_interface()

    def build_interface(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(45, 35, 45, 35)
        main_layout.setSpacing(15)

        # Application heading
        heading = QLabel("SMARTCARE")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
            color: #1769aa;
        """)

        subtitle = QLabel("Staff Login Portal")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            font-size: 15px;
            color: #64748b;
        """)

        main_layout.addSpacing(25)
        main_layout.addWidget(heading)
        main_layout.addWidget(subtitle)
        main_layout.addSpacing(25)

        # Username
        username_label = QLabel("Username")
        username_label.setStyleSheet("font-weight: bold;")

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(42)

        # Password
        password_label = QLabel("Password")
        password_label.setStyleSheet("font-weight: bold;")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )
        self.password_input.setMinimumHeight(42)

        # Show password
        self.show_password = QCheckBox("Show password")
        self.show_password.toggled.connect(
            self.toggle_password_visibility
        )

        # Login button
        self.login_button = QPushButton("SIGN IN")
        self.login_button.setMinimumHeight(45)
        self.login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #1769aa;
                color: white;
                font-size: 15px;
                font-weight: bold;
                border-radius: 6px;
            }

            QPushButton:hover {
                background-color: #12558a;
            }
        """)

        self.login_button.clicked.connect(self.login)

        # Enter key can submit the login form
        self.password_input.returnPressed.connect(self.login)

        # Footer
        footer = QLabel(
            "SmartCare | Secure Patient Record Management"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #64748b;
            font-size: 11px;
        """)

        # Add widgets
        main_layout.addWidget(username_label)
        main_layout.addWidget(self.username_input)
        main_layout.addWidget(password_label)
        main_layout.addWidget(self.password_input)
        main_layout.addWidget(self.show_password)
        main_layout.addSpacing(10)
        main_layout.addWidget(self.login_button)
        main_layout.addStretch()
        main_layout.addWidget(footer)

        central_widget.setStyleSheet("""
            QWidget {
                background-color: #f3f6fb;
                font-size: 13px;
            }

            QLineEdit {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 8px;
            }

            QLineEdit:focus {
                border: 2px solid #1769aa;
            }
        """)

    def toggle_password_visibility(self, checked):

        if checked:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Normal
            )
        else:
            self.password_input.setEchoMode(
                QLineEdit.EchoMode.Password
            )

    def login(self):

        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter both username and password."
            )
            return

        self.login_button.setEnabled(False)
        self.login_button.setText("SIGNING IN...")

        try:
            user = self.user_service.authenticate_user(
                username,
                password
            )

            if user is None:
                QMessageBox.warning(
                    self,
                    "Login Failed",
                    "Invalid username or password, "
                    "or your account is inactive."
                )
                return

            AuditService().log_action(
                user["user_id"],
                "LOGIN",
                f"User {username} successfully logged into SmartCare."
            )

            self.dashboard = PatientDashboard(user)
            self.dashboard.show()
            self.close()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Login Error",
                f"Could not complete login:\n{error}"
            )

        finally:
            self.login_button.setEnabled(True)
            self.login_button.setText("SIGN IN")

if __name__ == "__main__":

    app = QApplication([])

    window = LoginWindow()
    window.show()

    app.exec()