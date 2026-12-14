
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QFormLayout, QLabel, QComboBox,
    QDateTimeEdit, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView
)
from PyQt6.QtCore import Qt, QDateTime

from services.appointment_service import AppointmentService
from services.patient_service import PatientService
from services.staff_service import StaffService
from services.audit_service import AuditService


class AppointmentManagementWindow(QMainWindow):

    def __init__(self, current_user=None):
        super().__init__()

        self.current_user = current_user or {}
        print("APPOINTMENT USER:", self.current_user)
        self.audit_service = AuditService()

        self.appointment_service = AppointmentService(self.current_user)
        self.patient_service = PatientService()
        self.staff_service = StaffService()

        self.setWindowTitle("SmartCare - Appointment Management")
        self.setMinimumSize(1100, 700)

        self.build_interface()
        self.load_patients()
        self.load_staff()
        self.load_appointments()

    def build_interface(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        title = QLabel("APPOINTMENT MANAGEMENT")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold;"
            "color: #176B55; padding: 15px;"
        )
        main_layout.addWidget(title)

        subtitle = QLabel(
            "Schedule, manage and monitor patient appointments"
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(subtitle)

        # Appointment form
        form_layout = QFormLayout()

        self.patient_combo = QComboBox()
        self.staff_combo = QComboBox()

        self.appointment_date = QDateTimeEdit()
        self.appointment_date.setCalendarPopup(True)
        self.appointment_date.setDisplayFormat(
            "dd-MM-yyyy hh:mm AP"
        )
        self.appointment_date.setDateTime(
            QDateTime.currentDateTime()
        )

        self.reason_input = QLineEdit()
        self.reason_input.setPlaceholderText(
            "Enter the reason for the appointment"
        )

        form_layout.addRow("Select Patient:", self.patient_combo)
        form_layout.addRow("Assign Healthcare Staff:", self.staff_combo)
        form_layout.addRow("Appointment Date & Time:", self.appointment_date)
        form_layout.addRow("Reason:", self.reason_input)

        main_layout.addLayout(form_layout)

        # Action buttons
        button_layout = QHBoxLayout()

        self.schedule_button = QPushButton("Schedule Appointment")
        self.schedule_button.clicked.connect(self.schedule_appointment)

        self.refresh_button = QPushButton("Refresh Appointments")
        self.refresh_button.clicked.connect(self.load_appointments)

        self.clear_button = QPushButton("Clear Form")
        self.clear_button.clicked.connect(self.clear_form)

        button_layout.addWidget(self.schedule_button)
        button_layout.addWidget(self.refresh_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        # Search
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by patient, staff, reason or status..."
        )

        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.search_appointments)

        self.show_all_button = QPushButton("Show All")
        self.show_all_button.clicked.connect(self.load_appointments)

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_button)
        search_layout.addWidget(self.show_all_button)

        main_layout.addLayout(search_layout)

        # Appointment table
        self.appointment_table = QTableWidget()
        self.appointment_table.setColumnCount(8)

        self.appointment_table.setHorizontalHeaderLabels([
            "Appointment ID",
            "Patient",
            "Assigned Staff",
            "Date & Time",
            "Reason",
            "Status",
            "Patient ID",
            "Staff ID"
        ])

        self.appointment_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        self.appointment_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.appointment_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        main_layout.addWidget(self.appointment_table)

        # Status update
        status_layout = QHBoxLayout()

        self.status_combo = QComboBox()
        self.status_combo.addItems([
            "Scheduled",
            "Confirmed",
            "Completed",
            "Cancelled"
        ])

        self.update_status_button = QPushButton("Update Selected Status")
        self.update_status_button.clicked.connect(
            self.update_appointment_status
        )

        status_layout.addWidget(QLabel("Appointment Status:"))
        status_layout.addWidget(self.status_combo)
        status_layout.addWidget(self.update_status_button)

        main_layout.addLayout(status_layout)

        self.status_label = QLabel("Ready")
        main_layout.addWidget(self.status_label)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #F4F8F7;
            }

            QLineEdit, QComboBox, QDateTimeEdit {
                padding: 8px;
                border: 1px solid #B8C9C3;
                border-radius: 5px;
                background-color: white;
            }

            QPushButton {
                background-color: #176B55;
                color: white;
                padding: 9px;
                border-radius: 5px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104C3D;
            }

            QTableWidget {
                background-color: white;
                gridline-color: #D5E1DC;
            }
        """)

    def load_patients(self):
        try:
            patients = self.patient_service.get_all_patients()

            self.patient_combo.clear()
            self.patient_combo.addItem("Select Patient", None)

            for patient in patients:
                name = (
                    f"{patient['patient_number']} - "
                    f"{patient['first_name']} {patient['last_name']}"
                )

                self.patient_combo.addItem(
                    name, patient["patient_id"]
                )

        except Exception as error:
            QMessageBox.critical(
                self, "Patient Loading Error", str(error)
            )

    def load_staff(self):
        try:
            staff_members = self.staff_service.get_all_staff()

            self.staff_combo.clear()
            self.staff_combo.addItem("Unassigned", None)

            for staff in staff_members:
                name = (
                    f"{staff['staff_number']} - "
                    f"{staff['first_name']} {staff['last_name']}"
                )

                self.staff_combo.addItem(
                    name, staff["staff_id"]
                )

        except Exception as error:
            QMessageBox.critical(
                self, "Staff Loading Error", str(error)
            )

    def load_appointments(self):
        try:
            appointments = (
                self.appointment_service.get_all_appointments()
            )

            self.display_appointments(appointments)

            self.status_label.setText(
                f"Total appointments: {len(appointments)}"
            )

        except Exception as error:
            QMessageBox.critical(
                self, "Appointment Loading Error", str(error)
            )

    def display_appointments(self, appointments):
        self.appointment_table.setRowCount(0)

        for row_number, appointment in enumerate(appointments):
            self.appointment_table.insertRow(row_number)

            patient_name = (
                f"{appointment.get('patient_first_name') or ''} "
                f"{appointment.get('patient_last_name') or ''}"
            ).strip()

            staff_name = (
                f"{appointment.get('staff_first_name') or ''} "
                f"{appointment.get('staff_last_name') or ''}"
            ).strip()

            if not staff_name:
                staff_name = "Unassigned"

            values = [
                appointment.get("appointment_id"),
                patient_name,
                staff_name,
                appointment.get("appointment_date"),
                appointment.get("reason"),
                appointment.get("status"),
                appointment.get("patient_id"),
                appointment.get("staff_id")
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                self.appointment_table.setItem(
                    row_number, column, item
                )

    def schedule_appointment(self):
        patient_id = self.patient_combo.currentData()
        staff_id = self.staff_combo.currentData()
        reason = self.reason_input.text().strip()

        if patient_id is None:
            QMessageBox.warning(
                self, "Missing Patient",
                "Please select a patient."
            )
            return

        if not reason:
            QMessageBox.warning(
                self, "Missing Reason",
                "Please enter the appointment reason."
            )
            return

        appointment_date = (
            self.appointment_date.dateTime().toPyDateTime()
        )

        try:
            self.appointment_service.create_appointment(
                patient_id=patient_id,
                staff_id=staff_id,
                appointment_date=appointment_date,
                reason=reason,
                status="Scheduled"
            )

            try:
                if self.current_user.get("user_id"):
                    self.audit_service.log_action(
                        self.current_user["user_id"],
                        "APPOINTMENT_CREATED",
                        f"Appointment created for patient ID {patient_id}, "
                        f"staff ID {staff_id}. Reason: {reason}"
                    )
            except Exception as audit_error:
                print(f"Appointment audit logging failed: {audit_error}")

            
            QMessageBox.information(
                self, "Success",
                "Appointment scheduled successfully."
            )

            self.clear_form()
            self.load_appointments()

        except Exception as error:
            QMessageBox.critical(
                self, "Scheduling Error", str(error)
            )

    def search_appointments(self):
        keyword = self.search_input.text().strip()

        if not keyword:
            self.load_appointments()
            return

        try:
            results = (
                self.appointment_service.search_appointments(keyword)
            )

            self.display_appointments(results)

            self.status_label.setText(
                f"Search results: {len(results)}"
            )

        except Exception as error:
            QMessageBox.critical(
                self, "Search Error", str(error)
            )

    def update_appointment_status(self):
        selected_row = self.appointment_table.currentRow()

        if selected_row < 0:
            QMessageBox.warning(
                self, "No Selection",
                "Please select an appointment from the table."
            )
            return

        appointment_id_item = self.appointment_table.item(
            selected_row, 0
        )

        if appointment_id_item is None:
            return

        appointment_id = int(appointment_id_item.text())
        new_status = self.status_combo.currentText()

        try:
            self.appointment_service.update_appointment_status(
                appointment_id, new_status
            )

            try:
                if self.current_user.get("user_id"):
                    self.audit_service.log_action(
                        self.current_user["user_id"],
                        "APPOINTMENT_STATUS_UPDATED",
                        f"Appointment ID {appointment_id} "
                        f"status changed to {new_status}."
                    )
            except Exception as audit_error:
                print(f"Appointment audit logging failed: {audit_error}")

            QMessageBox.information(
                self, "Success",
                "Appointment status updated successfully."
            )

            self.load_appointments()

        except Exception as error:
            QMessageBox.critical(
                self, "Update Error", str(error)
            )

    def clear_form(self):
        self.patient_combo.setCurrentIndex(0)
        self.staff_combo.setCurrentIndex(0)
        self.appointment_date.setDateTime(
            QDateTime.currentDateTime()
        )
        self.reason_input.clear()


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)

    window = AppointmentManagementWindow()
    window.show()

    sys.exit(app.exec())
