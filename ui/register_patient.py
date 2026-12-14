
from PyQt6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QLineEdit,
    QComboBox,
    QDateEdit,
    QPushButton,
    QMessageBox,
    QHBoxLayout,
    QLabel
)

from PyQt6.QtCore import QDate
from services.patient_service import PatientService
from services.audit_service import AuditService

class RegisterPatientDialog(QDialog):

    def __init__(self, parent=None, current_user=None):
        super().__init__(parent) 
        
        self.current_user = current_user or {}
        self.patient_service = PatientService(self.current_user)
        self.current_user = current_user
        self.audit_service = AuditService()

        self.setWindowTitle("SmartCare - Register Patient") 
        self.setMinimumWidth(450)

        self.setStyleSheet("""
            QDialog {
                background-color: #f4f7fb;
            }
            QLineEdit, QComboBox, QDateEdit {
                background-color: white;
                padding: 9px;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
            }
            QPushButton {
                background-color: #1769aa;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #10558c;
            }
        """)

        self.build_form()

    def build_form(self):

        layout = QVBoxLayout(self)

        heading = QLabel("REGISTER NEW PATIENT")
        heading.setStyleSheet(
            "font-size: 20px; font-weight: bold; color: #1769aa;"
        )

        layout.addWidget(heading)

        form = QFormLayout()

        self.patient_number = QLineEdit()
        self.patient_number.setPlaceholderText("e.g. SC-2026-002")

        self.first_name = QLineEdit()
        self.last_name = QLineEdit()

        self.date_of_birth = QDateEdit()
        self.date_of_birth.setCalendarPopup(True)
        self.date_of_birth.setDisplayFormat("yyyy-MM-dd")
        self.date_of_birth.setDate(QDate.currentDate().addYears(-20))
        self.date_of_birth.setMaximumDate(QDate.currentDate())

        self.gender = QComboBox()
        self.gender.addItems(["Select gender", "Male", "Female", "Other"])

        self.phone = QLineEdit()
        self.email = QLineEdit()
        self.address = QLineEdit()

        form.addRow("Patient Number:", self.patient_number)
        form.addRow("First Name:", self.first_name)
        form.addRow("Last Name:", self.last_name)
        form.addRow("Date of Birth:", self.date_of_birth)
        form.addRow("Gender:", self.gender)
        form.addRow("Phone:", self.phone)
        form.addRow("Email:", self.email)
        form.addRow("Address:", self.address)

        layout.addLayout(form)

        buttons = QHBoxLayout()

        save_button = QPushButton("Register Patient")
        cancel_button = QPushButton("Cancel")

        save_button.clicked.connect(self.save_patient)
        cancel_button.clicked.connect(self.reject)

        buttons.addWidget(save_button)
        buttons.addWidget(cancel_button)

        layout.addLayout(buttons)

    def save_patient(self):

        patient_number = self.patient_number.text().strip()
        first_name = self.first_name.text().strip()
        last_name = self.last_name.text().strip()

        if not patient_number or not first_name or not last_name:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Patient number, first name and last name are required."
            )
            return

        if self.gender.currentIndex() == 0:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please select a gender."
            )
            return

        try:
            result = self.patient_service.register_patient(
                patient_number=patient_number,
                first_name=first_name,
                last_name=last_name,
                date_of_birth=self.date_of_birth.date().toString("yyyy-MM-dd"),
                gender=self.gender.currentText(),
                phone=self.phone.text().strip() or None,
                email=self.email.text().strip() or None,
                address=self.address.text().strip() or None
            )

            try:
                if self.current_user and self.current_user.get("user_id"):
                    self.audit_service.log_action(
                        self.current_user["user_id"],
                        "PATIENT_REGISTERED",
                        f"Patient ID {result['patient_id']} was registered."
                    )
            except Exception as audit_error:
                print(f"Audit logging failed: {audit_error}")

            QMessageBox.information(
                self,
                "Registration Successful",
                f"Patient registered successfully!\n"
                f"Patient ID: {result['patient_id']}"
            )

            self.accept()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Registration Failed",
                str(error)
            )
        