
import sys

from PyQt6.QtCore import Qt, QDateTime
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QDateTimeEdit,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from services.medical_record_service import MedicalRecordService
from services.patient_service import PatientService
from services.audit_service import AuditService


class MedicalRecordsWindow(QMainWindow):

    def __init__(self, current_user=None):
        super().__init__()

        self.current_user = current_user or {}
        self.medical_record_service = MedicalRecordService(self.current_user)
        self.patient_service = PatientService()

        self.current_user = current_user
        self.audit_service = AuditService()

        self.setWindowTitle("SmartCare | Medical Records")
        self.setMinimumSize(1100, 750)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f4f7fb;
            }
            QLabel {
                color: #1e293b;
            }
            QComboBox, QDateTimeEdit, QTextEdit {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px;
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
            QTableWidget {
                background-color: white;
                border: 1px solid #e2e8f0;
                gridline-color: #e2e8f0;
            }
            QHeaderView::section {
                background-color: #eaf0f7;
                padding: 9px;
                font-weight: bold;
            }
        """)

        self.build_interface()
        self.load_patients()
        self.load_staff()

    def build_interface(self):

        central = QWidget()  
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(15)

        title = QLabel("SMARTCARE | MEDICAL RECORDS")
        title.setStyleSheet(
            "font-size: 25px; font-weight: bold; color: #1769aa;"
        )

        subtitle = QLabel(
            "Create and manage patient medical history."
        )

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        form = QFormLayout()
        form.setSpacing(12)

        self.patient_combo = QComboBox()
        self.patient_combo.currentIndexChanged.connect(
            self.load_patient_history
        )

        self.staff_combo = QComboBox()

        self.visit_date = QDateTimeEdit()
        self.visit_date.setDateTime(QDateTime.currentDateTime())
        self.visit_date.setCalendarPopup(True)
        self.visit_date.setDisplayFormat("yyyy-MM-dd HH:mm")

        self.symptoms_input = QTextEdit()
        self.symptoms_input.setPlaceholderText(
            "Enter symptoms..."
        )
        self.symptoms_input.setMaximumHeight(65)

        self.diagnosis_input = QTextEdit()
        self.diagnosis_input.setPlaceholderText(
            "Enter diagnosis..."
        )
        self.diagnosis_input.setMaximumHeight(65)

        self.treatment_input = QTextEdit()
        self.treatment_input.setPlaceholderText(
            "Enter treatment..."
        )
        self.treatment_input.setMaximumHeight(65)

        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText(
            "Additional clinical notes..."
        )
        self.notes_input.setMaximumHeight(65)

        form.addRow("Select Patient:", self.patient_combo)
        form.addRow("Responsible Staff:", self.staff_combo)
        form.addRow("Visit Date:", self.visit_date)
        form.addRow("Symptoms:", self.symptoms_input)
        form.addRow("Diagnosis:", self.diagnosis_input)
        form.addRow("Treatment:", self.treatment_input)
        form.addRow("Additional Notes:", self.notes_input)

        main_layout.addLayout(form)

        button_layout = QHBoxLayout()

        save_button = QPushButton("Save Medical Record")
        save_button.clicked.connect(self.save_medical_record)

        clear_button = QPushButton("Clear Form")
        clear_button.clicked.connect(self.clear_form)

        refresh_button = QPushButton("Refresh History")
        refresh_button.clicked.connect(self.load_patient_history)

        button_layout.addWidget(save_button)
        button_layout.addWidget(clear_button)
        button_layout.addWidget(refresh_button)

        main_layout.addLayout(button_layout)

        history_title = QLabel("PATIENT MEDICAL HISTORY")
        history_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )

        main_layout.addWidget(history_title)

        self.history_table = QTableWidget()
        self.history_table.setColumnCount(6)

        self.history_table.setHorizontalHeaderLabels([
            "Record ID",
            "Visit Date",
            "Diagnosis",
            "Symptoms",
            "Treatment",
            "Staff Member",
        ])

        self.history_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.history_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.history_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        main_layout.addWidget(self.history_table)

        self.statusBar().showMessage("SmartCare Medical Records")

    def load_patients(self):

        try:
            patients = self.patient_service.get_all_patients()

            self.patient_combo.clear()

            for patient in patients:
                name = (
                    f"{patient['patient_number']} - "
                    f"{patient['first_name']} "
                    f"{patient['last_name']}"
                )

                self.patient_combo.addItem(
                    name,
                    patient["patient_id"]
                )

            if not patients:
                self.statusBar().showMessage(
                    "No registered patients found."
                )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Patient Loading Error",
                str(error)
            )

    def load_staff(self):

        try:
            staff_members = self.record_service.get_all_staff()

            self.staff_combo.clear()
            self.staff_combo.addItem("Unassigned", None)

            for staff in staff_members:
                name = (
                    f"{staff['staff_number']} - "
                    f"{staff['first_name']} "
                    f"{staff['last_name']}"
                )

                self.staff_combo.addItem(
                    name,
                    staff["staff_id"]
                )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Staff Loading Error",
                str(error)
            )

    def load_patient_history(self):

        patient_id = self.patient_combo.currentData()

        self.history_table.setRowCount(0)

        if patient_id is None:
            return

        try:
            records = (
                self.record_service.get_patient_medical_history(
                    patient_id
                )
            )

            self.history_table.setRowCount(len(records))

            for row, record in enumerate(records):

                staff_name = (
                    f"{record.get('staff_first_name') or ''} "
                    f"{record.get('staff_last_name') or ''}"
                ).strip()

                if not staff_name:
                    staff_name = "Unassigned"

                values = [
                    record.get("record_id", ""),
                    record.get("visit_date", ""),
                    record.get("diagnosis", ""),
                    record.get("symptoms") or "",
                    record.get("treatment") or "",
                    staff_name,
                ]

                for column, value in enumerate(values):
                    self.history_table.setItem(
                        row,
                        column,
                        QTableWidgetItem(str(value))
                    )

            self.statusBar().showMessage(
                f"Loaded {len(records)} medical record(s)."
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "History Error",
                str(error)
            )

    def save_medical_record(self):

        patient_id = self.patient_combo.currentData()
        staff_id = self.staff_combo.currentData()

        diagnosis = self.diagnosis_input.toPlainText().strip()

        if patient_id is None:
            QMessageBox.warning(
                self,
                "Patient Required",
                "Please select a registered patient."
            )
            return

        if not diagnosis:
            QMessageBox.warning(
                self,
                "Diagnosis Required",
                "Please enter the diagnosis before saving."
            )
            return

        try:
            record_id = self.record_service.add_medical_record(
                patient_id=patient_id,
                staff_id=staff_id,
                visit_date=self.visit_date.dateTime().toString(
                    "yyyy-MM-dd HH:mm:ss"
                ),
                symptoms=self.symptoms_input.toPlainText().strip(),
                diagnosis=diagnosis,
                treatment=self.treatment_input.toPlainText().strip(),
                notes=self.notes_input.toPlainText().strip()
            )

            try:
                if self.current_user and self.current_user.get("user_id"):
                    self.audit_service.log_action(
                        self.current_user["user_id"],
                        "MEDICAL_RECORD_ADDED",
                        f"Medical record ID {record_id} added for patient ID {patient_id}."
                    )
            except Exception as audit_error:
                print(f"Audit logging failed: {audit_error}")

            QMessageBox.information(
                self,
                "Record Saved",
                f"Medical record saved successfully.\n"
                f"Record ID: {record_id}"
            )

            self.clear_form()
            self.load_patient_history()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Save Error",
                f"Could not save the medical record.\n\n{error}"
            )

    def clear_form(self):

        self.visit_date.setDateTime(
            QDateTime.currentDateTime()
        )

        self.symptoms_input.clear()
        self.diagnosis_input.clear()
        self.treatment_input.clear()
        self.notes_input.clear()


def main():

    app = QApplication(sys.argv)

    window = MedicalRecordsWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
