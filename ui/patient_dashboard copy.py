import sys
from ui.medical_records import MedicalRecordsWindow
from ui.staff_management import StaffManagementWindow
from ui.appointment_management import AppointmentManagementWindow
from services.database import Database
from ui.reports_dashboard import ReportsDashboard
from services.auth_service import AuthService
from ui.audit_logs import AuditLogsWindow
from ui.user_management import UserManagementWindow

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QFrame,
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

from services.patient_service import PatientService
from ui.register_patient import RegisterPatientDialog


class PatientDashboard(QMainWindow):
    def __init__(self, current_user=None):
        super().__init__()

        self.auth_service = AuthService()
        self.current_user = current_user or {}
        self.current_role = self.current_user.get("role", "Receptionist")
    
        self.patient_service = PatientService()

        self.setWindowTitle("SmartCare | Patient Management")
        self.setMinimumSize(1000, 650)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f7fb;
            }
            QLabel {
                color: #1e293b;
            }
            QPushButton {
                background-color: #1769aa;
                color: white;
                border: none;
                padding: 10px 16px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #10558c;
            }
            QLineEdit {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 10px;
            }
            QTableWidget {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                gridline-color: #e2e8f0;
            }
            QHeaderView::section {
                background-color: #eaf0f7;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)

        self.build_interface()
        self.apply_role_permissions()
        self.load_patients()
        self.load_dashboard_statistics()

    def build_interface(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 25, 30, 25)
        main_layout.setSpacing(20)

        # Header
        header = QHBoxLayout()

        title = QLabel("SMARTCARE")
        title.setStyleSheet(
            "font-size: 26px; font-weight: bold; color: #1769aa;"
        )

        subtitle = QLabel("Patient Management System")
        subtitle.setStyleSheet("font-size: 14px; color: #64748b;")

        header.addWidget(title)
        header.addStretch()
        header.addWidget(subtitle)
        main_layout.addLayout(header)

        # Dashboard heading
        heading = QLabel("Patient Dashboard")
        heading.setStyleSheet("font-size: 23px; font-weight: bold;")

        description = QLabel(
            "Manage, search and view registered patient information."
        )
        description.setStyleSheet("color: #64748b;")

        main_layout.addWidget(heading)
        main_layout.addWidget(description)

        # Logged-in user information
        user_info = QLabel(
            f"Signed in as: {self.current_user.get('username', 'User')} "
            f"| Role: {self.current_role}"
        )

        user_info.setStyleSheet("""
            font-size: 13px;
            color: #1769aa;
            font-weight: bold;
            padding: 8px;
        """)

        main_layout.addWidget(user_info)

        # Patient count card
        stats_card = QFrame()
        stats_card.setMinimumHeight(130)
        stats_card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
            }
        """)

        stats_layout = QVBoxLayout(stats_card)
        stats_layout.setContentsMargins(20, 15, 25, 15)
        stats_layout.setSpacing(10)

        stats_label = QLabel("TOTAL REGISTERED PATIENTS")
        stats_label.setStyleSheet("""
            QLabel {
                color: #64748b;
                font-size: 14px;
                font-weight: bold;
                background: transparent;
            }
        """)

        self.patient_count = QLabel("0")
        self.patient_count.setStyleSheet("""
            QLabel {
                color: #1769aa;
                font-size: 20px;
                font-weight: bold;
                background: transparent;
            }
        """)

        stats_layout.addWidget(stats_label)
        stats_layout.addWidget(self.patient_count)

        main_layout.addWidget(stats_card)
        
        additional_stats = QHBoxLayout()
        additional_stats.setSpacing(15)

        def create_stat_card(title):
            card = QFrame()
            card.setMinimumHeight(130)
            card.setStyleSheet("""
                QFrame {
                    background-color: white;
                    border-radius: 10px;
                    padding: 10px;
                }
            """)

            layout = QVBoxLayout(card)

            layout.setContentsMargins(15, 15, 15, 15)
            layout.setSpacing(10)

            title_label = QLabel(title)
            title_label.setStyleSheet("""
                QLabel {
                    font-size: 12px;
                    color: #64748b;
                    font-weight: bold;
                }
            """)

            count_label = QLabel("0")
            count_label.setStyleSheet(
                "font-size: 20px; font-weight: bold; color: #1769aa;"
            )

            layout.addWidget(title_label)
            layout.addWidget(count_label)

            additional_stats.addWidget(card)

            return count_label


        self.staff_count = create_stat_card("TOTAL HEALTHCARE STAFF")
        self.medical_records_count = create_stat_card("TOTAL MEDICAL RECORDS")
        self.appointments_count = create_stat_card("TOTAL APPOINTMENTS")

        main_layout.addLayout(additional_stats)


        # Search and action buttons
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by patient number or name..."
        )
        self.search_input.returnPressed.connect(self.search_patients)

        search_button = QPushButton("Search")
        search_button.clicked.connect(self.search_patients)

        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.load_patients)

        self.register_button = QPushButton("+ Register Patient")
        self.register_button.clicked.connect(self.open_registration_form)

        self.view_button = QPushButton("View Patient Profile")
        self.medical_records_button = QPushButton("Medical Records")

        self.medical_records_button.clicked.connect(
            self.open_medical_records
        )
        self.view_button.clicked.connect(self.view_patient_profile)
        medical_records_button = QPushButton("Medical Records")
        medical_records_button.clicked.connect(
            self.open_medical_records
        )


        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)
        search_layout.addWidget(self.register_button)
        search_layout.addWidget(self.view_button)
        search_layout.addWidget(self.medical_records_button)

        self.audit_logs_button = QPushButton("Audit Logs")
        self.audit_logs_button.clicked.connect(self.open_audit_logs)
        search_layout.addWidget(self.audit_logs_button)

        self.staff_management_button = QPushButton("Staff Management")
        self.staff_management_button.clicked.connect(
            self.open_staff_management
        )
        search_layout.addWidget(self.staff_management_button) 

        self.appointment_button = QPushButton("Appointments")
        self.appointment_button.clicked.connect(
            self.open_appointment_management
        )
        search_layout.addWidget(self.appointment_button)

        self.reports_button = QPushButton("Reports & Analytics")
        self.reports_button.clicked.connect(
            self.open_reports_dashboard
        )
        search_layout.addWidget(self.reports_button)
        self.user_management_button = QPushButton("User Management")
        self.user_management_button.clicked.connect(
            self.open_user_management
        )

        search_layout.addWidget(self.user_management_button)

        main_layout.addLayout(search_layout)

        # Patient table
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
        self.patient_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.patient_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.patient_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.patient_table.setAlternatingRowColors(True)

        main_layout.addWidget(self.patient_table)

        # Footer
        footer = QLabel(
            "SmartCare | Secure Patient Record Management"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("color: #64748b; padding: 10px;")
        main_layout.addWidget(footer)


    def load_dashboard_statistics(self):
        db = Database()

        try:
            db.connect()

            staff = db.fetch_one(
                "SELECT COUNT(*) AS total FROM staff"
            )

            records = db.fetch_one(
                "SELECT COUNT(*) AS total FROM medical_records"
            )

            appointments = db.fetch_one(
                "SELECT COUNT(*) AS total FROM appointments"
            )

            self.staff_count.setText(str(staff["total"]))
            self.medical_records_count.setText(str(records["total"]))
            self.appointments_count.setText(str(appointments["total"]))

        except Exception as error:
            QMessageBox.critical(
                self,
                "Statistics Error",
                f"Could not load dashboard statistics:\n{error}"
            )

        finally:
            db.close()

 
    def load_patients(self):
        try:
            patients = self.patient_service.get_all_patients()
            self.display_patients(patients)
            self.patient_count.setText(str(len(patients)))
            self.statusBar().showMessage(
                f"Loaded {len(patients)} patient record(s)."
            )
        except Exception as error:
            QMessageBox.critical(
                self,
                "Database Error",
                f"Could not load patient records.\n\n{error}",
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
                self,
                "Search Error",
                f"Could not search patient records.\n\n{error}",
            )
    def open_registration_form(self):
        dialog = RegisterPatientDialog(self, self.current_user)

        if dialog.exec():
            self.search_input.clear()
            self.load_patients()

    def view_patient_profile(self):
        selected_row = self.patient_table.currentRow()

        if selected_row < 0:
            QMessageBox.warning(
                self,
                "No Patient Selected",
                "Please select a patient from the table first.",
            )
            return

        patient_id_item = self.patient_table.item(selected_row, 0)

        if patient_id_item is None:
            QMessageBox.warning(
                self,
                "Missing Patient ID",
                "The selected row does not contain a patient ID.",
            )
            return

        try:
            patient_id = int(patient_id_item.text())
            patient = self.patient_service.get_patient_by_id(patient_id)

            if not patient:
                QMessageBox.warning(
                    self,
                    "Not Found",
                    "The selected patient record could not be found.",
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

            QMessageBox.information(
                self,
                "Patient Profile",
                details,
            )

        except (TypeError, ValueError) as error:
            QMessageBox.critical(
                self,
                "Invalid Patient ID",
                f"The selected patient ID is invalid.\n\n{error}",
            )
        except Exception as error:
            QMessageBox.critical(
                self,
                "Profile Error",
                f"Could not retrieve the patient profile.\n\n{error}",
            )

    def display_patients(self, patients):
        self.patient_count.setText(str(len(patients)))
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
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter
                    | Qt.AlignmentFlag.AlignLeft
                )
                self.patient_table.setItem(row, column, item)
  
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
                allowed = self.auth_service.has_permission(
                    self.current_user,
                    permission
                )
                button.setVisible(allowed)
    
    def open_audit_logs(self):
        self.audit_logs_window = AuditLogsWindow()
        self.audit_logs_window.show()

        
    def open_user_management(self):
        self.user_management_window = UserManagementWindow(
            self.current_user
        )
        self.user_management_window.show()    

    def open_reports_dashboard(self):
        self.reports_window = ReportsDashboard()
        self.reports_window.show()
     
    def open_appointment_management(self):
        self.appointment_window = AppointmentManagementWindow(self.current_user)
        self.appointment_window.show()

    def open_staff_management(self):
        self.staff_management_window = StaffManagementWindow(self.current_user)
        self.staff_management_window.show()

    def open_medical_records(self):
        self.medical_records_window = MedicalRecordsWindow(self.current_user)
        self.medical_records_window.show()

def main():
    app = QApplication(sys.argv)
    window = PatientDashboard()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
