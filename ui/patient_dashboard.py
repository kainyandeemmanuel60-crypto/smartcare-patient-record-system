from pathlib import Path
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from services.auth_service import AuthService
from services.database import Database
from services.patient_service import PatientService
from ui.appointment_management import AppointmentManagementWindow
from ui.audit_logs import AuditLogsWindow
from ui.medical_records import MedicalRecordsWindow
from ui.register_patient import RegisterPatientDialog
from ui.reports_dashboard import ReportsDashboard
from ui.staff_management import StaffManagementWindow
from ui.user_management import UserManagementWindow


class PatientDashboard(QMainWindow):
    """Main SmartCare dashboard. Keeps the existing service/database layer."""

    def __init__(self, current_user=None):
        super().__init__()

        self.auth_service = AuthService()
        self.current_user = current_user or {}
        self.current_role = self.current_user.get("role", "Receptionist")
        self.patient_service = PatientService(self.current_user)

        self.setWindowTitle("SmartCare | Patient Management")
        self.setMinimumSize(1080, 700)
        self.resize(1360, 820)

        logo_path = self._logo_path()
        if logo_path.exists():
            self.setWindowIcon(QIcon(str(logo_path)))

        self.setStyleSheet("""
            QMainWindow {
                background: #F3F7FC;
            }
            QWidget {
                font-family: "Segoe UI";
                color: #172B4D;
                font-size: 13px;
            }
            QFrame#Sidebar {
                background-color: #082B59;
                border: none;
            }
            QFrame#MainPanel {
                background-color: #F3F7FC;
                border: none;
            }
            QFrame#StatCard {
                background-color: #FFFFFF;
                border: 1px solid #E1EAF5;
                border-radius: 14px;
            }
            QFrame#SectionCard {
                background-color: #FFFFFF;
                border: 1px solid #E1EAF5;
                border-radius: 14px;
            }
            QLabel#BrandName {
                color: #FFFFFF;
                font-size: 22px;
                font-weight: 800;
            }
            QLabel#BrandTagline {
                color: #BBD5F2;
                font-size: 10px;
            }
            QLabel#PageTitle {
                color: #102A50;
                font-size: 25px;
                font-weight: 800;
            }
            QLabel#Muted {
                color: #71839B;
            }
            QLabel#StatTitle {
                color: #71839B;
                font-size: 11px;
                font-weight: 700;
            }
            QLabel#StatValue {
                color: #075DB5;
                font-size: 27px;
                font-weight: 800;
            }
            QPushButton#NavButton {
                background: transparent;
                color: #E5F0FF;
                border: none;
                border-radius: 8px;
                text-align: left;
                padding: 11px 13px;
                font-weight: 600;
            }
            QPushButton#NavButton:hover {
                background: #164778;
            }
            QPushButton#NavButton:checked {
                background: #0879D9;
                color: white;
            }
            QPushButton#PrimaryButton {
                background: #0875D1;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 16px;
                font-weight: 700;
            }
            QPushButton#PrimaryButton:hover {
                background: #075EAA;
            }
            QPushButton#SecondaryButton {
                background: #EAF3FC;
                color: #075DAA;
                border: 1px solid #D2E3F4;
                border-radius: 8px;
                padding: 10px 15px;
                font-weight: 700;
            }
            QPushButton#SecondaryButton:hover {
                background: #DCEBFA;
            }
            QLineEdit {
                background: #FFFFFF;
                border: 1px solid #D6E2EF;
                border-radius: 8px;
                padding: 11px 12px;
                selection-background-color: #0875D1;
            }
            QLineEdit:focus {
                border: 2px solid #1685E5;
            }
            QTableWidget {
                background: #FFFFFF;
                alternate-background-color: #F5F9FE;
                border: 1px solid #E1EAF5;
                border-radius: 8px;
                gridline-color: #E7EEF6;
                selection-background-color: #DCEEFF;
                selection-color: #102A50;
            }
            QHeaderView::section {
                background: #EAF2FB;
                color: #17385F;
                border: none;
                border-bottom: 1px solid #D9E5F1;
                padding: 12px 8px;
                font-weight: 700;
            }
            QStatusBar {
                background: #FFFFFF;
                color: #62758C;
                border-top: 1px solid #E2EAF3;
            }
        """)

        self.build_interface()
        self.apply_role_permissions()
        self.load_patients()
        self.load_dashboard_statistics()

    @staticmethod
    def _logo_path():
        return Path(__file__).resolve().parent.parent / "assets" / "smartcare_logo.png"

    def build_interface(self):
        central = QWidget()
        self.setCentralWidget(central)

        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # LEFT NAVIGATION SIDEBAR
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(225)
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(16, 18, 16, 18)
        side_layout.setSpacing(8)

        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_label.setStyleSheet("background:#FFFFFF;border-radius:14px;padding:6px;")
        logo_path = self._logo_path()
        if logo_path.exists():
            pixmap = QPixmap(str(logo_path))
            logo_label.setPixmap(
                pixmap.scaled(
                    175, 145,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            logo_label.setText("♥  SmartCare")
            logo_label.setStyleSheet(
                "color:#FFFFFF;font-size:24px;font-weight:800;padding:20px;"
            )
        side_layout.addWidget(logo_label)

        tagline = QLabel("BETTER HEALTH. BRIGHTER TOMORROW.")
        tagline.setObjectName("BrandTagline")
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        side_layout.addWidget(tagline)
        side_layout.addSpacing(18)

        self.dashboard_button = self._make_nav_button("⌂   Dashboard", self.load_patients)
        side_layout.addWidget(self.dashboard_button)

        self.register_button = self._make_nav_button(
            "+   Register Patient", self.open_registration_form
        )
        side_layout.addWidget(self.register_button)

        self.view_button = self._make_nav_button(
            "▤   Patient Profile", self.view_patient_profile
        )
        side_layout.addWidget(self.view_button)

        self.medical_records_button = self._make_nav_button(
            "✚   Medical Records", self.open_medical_records
        )
        side_layout.addWidget(self.medical_records_button)

        self.appointment_button = self._make_nav_button(
            "▦   Appointments", self.open_appointment_management
        )
        side_layout.addWidget(self.appointment_button)

        self.staff_management_button = self._make_nav_button(
            "♙   Staff Management", self.open_staff_management
        )
        side_layout.addWidget(self.staff_management_button)

        self.reports_button = self._make_nav_button(
            "▥   Reports & Analytics", self.open_reports_dashboard
        )
        side_layout.addWidget(self.reports_button)

        self.audit_logs_button = self._make_nav_button(
            "☷   Audit Logs", self.open_audit_logs
        )
        side_layout.addWidget(self.audit_logs_button)

        self.user_management_button = self._make_nav_button(
            "⚙   User Management", self.open_user_management
        )
        side_layout.addWidget(self.user_management_button)

        side_layout.addStretch()

        side_footer = QLabel("SmartCare Patient System\nSecure • Reliable • Patient-Focused")
        side_footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        side_footer.setStyleSheet(
            "color:#BBD5F2;font-size:10px;padding:12px;border-top:1px solid #28517D;"
        )
        side_layout.addWidget(side_footer)

        logout_button = self._make_nav_button("⇥   Sign Out", self.logout)
        side_layout.addWidget(logout_button)

        # MAIN CONTENT PANEL
        main_panel = QFrame()
        main_panel.setObjectName("MainPanel")
        content = QVBoxLayout(main_panel)
        content.setContentsMargins(26, 22, 26, 16)
        content.setSpacing(16)

        # PAGE HEADER
        header = QHBoxLayout()
        header_text = QVBoxLayout()
        page_title = QLabel("Welcome to SmartCare")
        page_title.setObjectName("PageTitle")
        page_subtitle = QLabel(
            "Patient Management Dashboard  •  Providing quality care, one patient at a time"
        )
        page_subtitle.setObjectName("Muted")
        header_text.addWidget(page_title)
        header_text.addWidget(page_subtitle)
        header.addLayout(header_text)
        header.addStretch()

        profile_card = QFrame()
        profile_card.setStyleSheet(
            "QFrame{background:#E7F2FD;border:1px solid #D3E6F8;border-radius:10px;}"
        )
        profile_layout = QVBoxLayout(profile_card)
        profile_layout.setContentsMargins(14, 9, 14, 9)
        profile_layout.setSpacing(3)
        profile_name = QLabel(self.current_user.get("username", "Staff User"))
        profile_name.setStyleSheet("font-weight:800;color:#075DAA;")
        profile_role = QLabel(f"Signed in • {self.current_role}")
        profile_role.setObjectName("Muted")
        profile_layout.addWidget(profile_name)
        profile_layout.addWidget(profile_role)
        header.addWidget(profile_card)
        content.addLayout(header)

        # FOUR EQUAL STATISTICS CARDS
        stats_grid = QGridLayout()
        stats_grid.setSpacing(13)
        self.patient_count = self._create_stat_card(
            stats_grid, 0, "REGISTERED PATIENTS", "0", "👥"
        )
        self.staff_count = self._create_stat_card(
            stats_grid, 1, "HEALTHCARE STAFF", "0", "✚"
        )
        self.medical_records_count = self._create_stat_card(
            stats_grid, 2, "MEDICAL RECORDS", "0", "▤"
        )
        self.appointments_count = self._create_stat_card(
            stats_grid, 3, "APPOINTMENTS", "0", "▦"
        )
        content.addLayout(stats_grid)

        # PATIENT DIRECTORY HEADING
        directory_header = QHBoxLayout()
        directory_title = QLabel("Patient Directory")
        directory_title.setStyleSheet("font-size:18px;font-weight:800;color:#17385F;")
        directory_hint = QLabel("Search and view registered patient information")
        directory_hint.setObjectName("Muted")
        directory_header.addWidget(directory_title)
        directory_header.addSpacing(10)
        directory_header.addWidget(directory_hint)
        directory_header.addStretch()
        content.addLayout(directory_header)

        # SEARCH TOOLBAR
        search_card = QFrame()
        search_card.setObjectName("SectionCard")
        search_layout = QHBoxLayout(search_card)
        search_layout.setContentsMargins(12, 10, 12, 10)
        search_layout.setSpacing(9)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by patient number, first name or last name..."
        )
        self.search_input.setMinimumHeight(42)
        self.search_input.returnPressed.connect(self.search_patients)

        search_button = QPushButton("Search")
        search_button.setObjectName("PrimaryButton")
        search_button.clicked.connect(self.search_patients)

        refresh_button = QPushButton("Refresh")
        refresh_button.setObjectName("SecondaryButton")
        refresh_button.clicked.connect(self.refresh_dashboard)

        search_layout.addWidget(self.search_input, 1)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        content.addWidget(search_card)

        # PATIENT TABLE
        table_card = QFrame()
        table_card.setObjectName("SectionCard")
        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(12, 12, 12, 12)
        table_layout.setSpacing(8)

        table_top = QHBoxLayout()
        table_label = QLabel("Registered Patients")
        table_label.setStyleSheet("font-size:15px;font-weight:800;color:#17385F;")
        table_top.addWidget(table_label)
        table_top.addStretch()
        self.table_count_label = QLabel("0 records")
        self.table_count_label.setObjectName("Muted")
        table_top.addWidget(self.table_count_label)
        table_layout.addLayout(table_top)

        self.patient_table = QTableWidget()
        self.patient_table.setColumnCount(6)
        self.patient_table.setHorizontalHeaderLabels([
            "Patient ID",
            "Patient Number",
            "First Name",
            "Last Name",
            "Gender",
            "Date of Birth",
        ])
        self.patient_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.patient_table.verticalHeader().setVisible(False)
        self.patient_table.verticalHeader().setDefaultSectionSize(38)
        self.patient_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.patient_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.patient_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.patient_table.setAlternatingRowColors(True)
        self.patient_table.setShowGrid(True)
        self.patient_table.doubleClicked.connect(self.view_patient_profile)
        table_layout.addWidget(self.patient_table, 1)
        content.addWidget(table_card, 1)

        footer = QLabel(
            "SmartCare  |  Secure • Reliable • Patient-Focused  |  Version 1.0"
        )
        footer.setObjectName("Muted")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content.addWidget(footer)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(main_panel, 1)
        self.statusBar().showMessage("SmartCare is ready.")

    def _make_nav_button(self, text, callback):
        button = QPushButton(text)
        button.setObjectName("NavButton")
        button.setCheckable(True)
        button.setMinimumHeight(42)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.clicked.connect(callback)
        return button

    def _create_stat_card(self, grid, column, title, initial_value, symbol):
        card = QFrame()
        card.setObjectName("StatCard")
        layout = QHBoxLayout(card)
        layout.setContentsMargins(15, 13, 15, 13)
        layout.setSpacing(12)

        icon_label = QLabel(symbol)
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setFixedSize(48, 48)
        icon_label.setStyleSheet(
            "background:#E6F2FE;color:#0875D1;border-radius:24px;"
            "font-size:23px;font-weight:800;"
        )

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        title_label = QLabel(title)
        title_label.setObjectName("StatTitle")
        value_label = QLabel(initial_value)
        value_label.setObjectName("StatValue")
        text_layout.addWidget(title_label)
        text_layout.addWidget(value_label)

        layout.addWidget(icon_label)
        layout.addLayout(text_layout, 1)
        grid.addWidget(card, 0, column)
        grid.setColumnStretch(column, 1)
        return value_label

    def _has_permission(self, permission, message=None):
        allowed = self.auth_service.has_permission(self.current_user, permission)
        if not allowed:
            QMessageBox.warning(
                self,
                "Access Restricted",
                message or "Your account does not have permission to perform this action.",
            )
        return allowed

    def apply_role_permissions(self):
        permission_map = {
            "register_button": "register_patients",
            "medical_records_button": "view_medical_records",
            "staff_management_button": "view_staff",
            "appointment_button": "view_appointments",
            "reports_button": "view_reports",
            "view_button": "view_patients",
            "user_management_button": "manage_users",
        }

        for button_name, permission in permission_map.items():
            button = getattr(self, button_name, None)
            if button is not None:
                button.setVisible(
                    self.auth_service.has_permission(self.current_user, permission)
                )

        # Audit log access is restricted to administrators.
        self.audit_logs_button.setVisible(self.current_role == "Admin")

    def refresh_dashboard(self):
        self.search_input.clear()
        self.load_patients()
        self.load_dashboard_statistics()

    def load_dashboard_statistics(self):
        db = Database()
        try:
            db.connect()
            staff = db.fetch_one("SELECT COUNT(*) AS total FROM staff")
            records = db.fetch_one("SELECT COUNT(*) AS total FROM medical_records")
            appointments = db.fetch_one("SELECT COUNT(*) AS total FROM appointments")

            self.staff_count.setText(str(staff["total"] if staff else 0))
            self.medical_records_count.setText(str(records["total"] if records else 0))
            self.appointments_count.setText(str(appointments["total"] if appointments else 0))
        except Exception as error:
            QMessageBox.critical(
                self, "Statistics Error",
                f"Could not load dashboard statistics:\n{error}"
            )
        finally:
            db.close()

    def load_patients(self):
        try:
            patients = self.patient_service.get_all_patients()
            self.display_patients(patients)
            self.statusBar().showMessage(
                f"Loaded {len(patients)} patient record(s)."
            )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error",
                f"Could not load patient records.\n\n{error}"
            )

    def search_patients(self):
        search_term = self.search_input.text().strip()
        if not search_term:
            self.load_patients()
            return

        try:
            patients = self.patient_service.search_patient(search_term)
            self.display_patients(patients)
            self.statusBar().showMessage(
                f"Found {len(patients)} matching patient record(s)."
            )
        except Exception as error:
            QMessageBox.critical(
                self, "Search Error",
                f"Could not search patient records.\n\n{error}"
            )

    def display_patients(self, patients):
        self.patient_count.setText(str(len(patients)))
        self.table_count_label.setText(
            f"{len(patients)} record" + ("" if len(patients) == 1 else "s")
        )
        self.patient_table.setRowCount(len(patients))

        for row, patient in enumerate(patients):
            values = [
                patient.get("patient_id", ""),
                patient.get("patient_number", ""),
                patient.get("first_name", ""),
                patient.get("last_name", ""),
                patient.get("gender", ""),
                patient.get("date_of_birth", ""),
            ]
            for column, value in enumerate(values):
                item = QTableWidgetItem(str(value if value is not None else ""))
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft
                )
                self.patient_table.setItem(row, column, item)

    def open_registration_form(self):
        if not self._has_permission("register_patients"):
            return
        dialog = RegisterPatientDialog(self, self.current_user)
        if dialog.exec():
            self.search_input.clear()
            self.load_patients()
            self.load_dashboard_statistics()

    def view_patient_profile(self):
        if not self._has_permission("view_patients"):
            return

        selected_row = self.patient_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(
                self, "No Patient Selected",
                "Please select a patient from the table first."
            )
            return

        patient_id_item = self.patient_table.item(selected_row, 0)
        if patient_id_item is None:
            QMessageBox.warning(
                self, "Missing Patient ID",
                "The selected row does not contain a patient ID."
            )
            return

        try:
            patient_id = int(patient_id_item.text())
            patient = self.patient_service.get_patient_by_id(patient_id)
            if not patient:
                QMessageBox.warning(
                    self, "Not Found",
                    "The selected patient record could not be found."
                )
                return

            details = "\n".join([
                f"Patient ID: {patient.get('patient_id', 'Not available')}",
                f"Patient Number: {patient.get('patient_number', 'Not available')}",
                f"First Name: {patient.get('first_name', 'Not available')}",
                f"Last Name: {patient.get('last_name', 'Not available')}",
                f"Date of Birth: {patient.get('date_of_birth', 'Not provided')}",
                f"Gender: {patient.get('gender', 'Not provided')}",
                f"Phone: {patient.get('phone') or 'Not provided'}",
                f"Email: {patient.get('email') or 'Not provided'}",
                f"Address: {patient.get('address') or 'Not provided'}",
                f"Emergency Contact: {patient.get('emergency_contact') or 'Not provided'}",
                f"Emergency Phone: {patient.get('emergency_phone') or 'Not provided'}",
            ])
            QMessageBox.information(self, "Patient Profile", details)
        except (TypeError, ValueError) as error:
            QMessageBox.critical(
                self, "Invalid Patient ID",
                f"The selected patient ID is invalid.\n\n{error}"
            )
        except Exception as error:
            QMessageBox.critical(
                self, "Profile Error",
                f"Could not retrieve the patient profile.\n\n{error}"
            )

    def open_medical_records(self):
        if not self._has_permission("view_medical_records"):
            return
        self.medical_records_window = MedicalRecordsWindow(self.current_user)
        self.medical_records_window.show()

    def open_staff_management(self):
        if not self._has_permission("view_staff"):
            return
        self.staff_management_window = StaffManagementWindow(self.current_user)
        self.staff_management_window.show()

    def open_appointment_management(self):
        if not self._has_permission("view_appointments"):
            return
        self.appointment_window = AppointmentManagementWindow(self.current_user)
        self.appointment_window.show()

    def open_reports_dashboard(self):
        if not self._has_permission("view_reports"):
            return
        self.reports_window = ReportsDashboard()
        self.reports_window.show()

    def open_audit_logs(self):
        if self.current_role != "Admin":
            QMessageBox.warning(
                self, "Access Restricted",
                "Only administrators can access Audit Logs."
            )
            return
        self.audit_logs_window = AuditLogsWindow()
        self.audit_logs_window.show()

    def open_user_management(self):
        if not self._has_permission("manage_users"):
            return
        self.user_management_window = UserManagementWindow(self.current_user)
        self.user_management_window.show()

    def logout(self):
        answer = QMessageBox.question(
            self,
            "Sign Out",
            "Are you sure you want to sign out of SmartCare?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        # Local import avoids a circular import with login_window.py.
        from ui.login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()
        self.close()


def main():
    app = QApplication(sys.argv)
    from ui.login_window import LoginWindow
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
