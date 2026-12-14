from pathlib import Path
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from services.audit_service import AuditService
from services.user_service import UserService
from ui.patient_dashboard import PatientDashboard


class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.user_service = UserService()
        self.dashboard = None

        self.setWindowTitle("SmartCare | Staff Login")
        self.setMinimumSize(850, 570)
        self.resize(940, 620)

        logo_path = self._logo_path()
        if logo_path.exists():
            self.setWindowIcon(QIcon(str(logo_path)))

        self.setStyleSheet("""
            QMainWindow {
                background: #EEF4FB;
            }
            QWidget {
                font-family: "Segoe UI";
                color: #17385F;
                font-size: 13px;
            }
            QFrame#BrandPanel {
                background: #082B59;
                border-radius: 18px;
            }
            QFrame#LoginCard {
                background: #FFFFFF;
                border: 1px solid #E1EAF5;
                border-radius: 18px;
            }
            QLabel#LoginTitle {
                color: #102A50;
                font-size: 27px;
                font-weight: 800;
            }
            QLabel#Muted {
                color: #71839B;
            }
            QLineEdit {
                background: #F8FBFF;
                border: 1px solid #D6E2EF;
                border-radius: 8px;
                padding: 12px;
                min-height: 22px;
            }
            QLineEdit:focus {
                border: 2px solid #1685E5;
            }
            QPushButton#SignInButton {
                background: #0875D1;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 13px;
                font-size: 14px;
                font-weight: 800;
            }
            QPushButton#SignInButton:hover {
                background: #075EAA;
            }
            QCheckBox {
                color: #52677F;
                spacing: 7px;
            }
        """)

        self.build_interface()

    @staticmethod
    def _logo_path():
        return Path(__file__).resolve().parent.parent / "assets" / "smartcare_logo.png"

    def build_interface(self):
        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(22, 22, 22, 22)
        root.setSpacing(18)

        # BRAND PANEL
        brand_panel = QFrame()
        brand_panel.setObjectName("BrandPanel")
        brand_layout = QVBoxLayout(brand_panel)
        brand_layout.setContentsMargins(24, 28, 24, 28)
        brand_layout.setSpacing(12)

        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setStyleSheet("background:#FFFFFF;border-radius:14px;padding:8px;")
        logo_path = self._logo_path()
        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            logo_label.setPixmap(
                pixmap.scaled(
                    270, 260,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            logo_label.setText("♥\nSmartCare")
            logo_label.setStyleSheet(
                "color:#FFFFFF;font-size:32px;font-weight:800;"
            )
        brand_layout.addStretch()
        brand_layout.addWidget(logo_label)

        brand_slogan = QLabel("BETTER HEALTH.\nBRIGHTER TOMORROW.")
        brand_slogan.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_slogan.setStyleSheet(
            "color:#C6E4FF;font-size:13px;font-weight:700;letter-spacing:1px;"
        )
        brand_layout.addWidget(brand_slogan)
        brand_layout.addStretch()

        brand_note = QLabel("Secure Patient Record Management")
        brand_note.setAlignment(Qt.AlignmentFlag.AlignCenter)
        brand_note.setStyleSheet("color:#BBD5F2;font-size:11px;")
        brand_layout.addWidget(brand_note)

        # LOGIN CARD
        login_card = QFrame()
        login_card.setObjectName("LoginCard")
        login_layout = QVBoxLayout(login_card)
        login_layout.setContentsMargins(42, 42, 42, 34)
        login_layout.setSpacing(13)

        welcome = QLabel("Welcome Back")
        welcome.setObjectName("LoginTitle")
        subtitle = QLabel("Sign in with your authorised SmartCare staff account.")
        subtitle.setObjectName("Muted")
        subtitle.setWordWrap(True)

        login_layout.addStretch(1)
        login_layout.addWidget(welcome)
        login_layout.addWidget(subtitle)
        login_layout.addSpacing(22)

        username_label = QLabel("Username")
        username_label.setStyleSheet("font-weight:700;")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(44)

        password_label = QLabel("Password")
        password_label.setStyleSheet("font-weight:700;")
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(44)

        self.show_password = QCheckBox("Show password")
        self.show_password.toggled.connect(self.toggle_password_visibility)

        self.login_button = QPushButton("SIGN IN TO SMARTCARE")
        self.login_button.setObjectName("SignInButton")
        self.login_button.setMinimumHeight(48)
        self.login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_button.clicked.connect(self.login)
        self.password_input.returnPressed.connect(self.login)

        login_layout.addWidget(username_label)
        login_layout.addWidget(self.username_input)
        login_layout.addWidget(password_label)
        login_layout.addWidget(self.password_input)
        login_layout.addWidget(self.show_password)
        login_layout.addSpacing(12)
        login_layout.addWidget(self.login_button)
        login_layout.addStretch(1)

        footer = QLabel("SmartCare  •  Secure  •  Reliable  •  Patient-Focused")
        footer.setObjectName("Muted")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_layout.addWidget(footer)

        root.addWidget(brand_panel, 1)
        root.addWidget(login_card, 1)

    def toggle_password_visibility(self, checked):
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password
        )

    def login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter both username and password.",
            )
            return

        self.login_button.setEnabled(False)
        self.login_button.setText("SIGNING IN...")

        try:
            user = self.user_service.authenticate_user(username, password)

            if user is None:
                QMessageBox.warning(
                    self,
                    "Login Failed",
                    "Invalid username or password, or your account is inactive.",
                )
                return

            # Keep an audit trail of successful sign-ins.
            AuditService().log_action(
                user["user_id"],
                "LOGIN",
                f"User {username} successfully logged into SmartCare.",
            )

            self.dashboard = PatientDashboard(user)
            self.dashboard.showMaximized()
            self.close()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Login Error",
                f"Could not complete login:\n{error}",
            )
        finally:
            self.login_button.setEnabled(True)
            self.login_button.setText("SIGN IN TO SMARTCARE")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())
