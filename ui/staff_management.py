
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QFormLayout, QLineEdit, QPushButton,
    QLabel, QTableWidget, QTableWidgetItem, QMessageBox,
    QHeaderView
)
from PyQt6.QtCore import Qt

from services.staff_service import StaffService
from services.audit_service import AuditService

class StaffManagementWindow(QMainWindow):

    def __init__(self, current_user=None):
        super().__init__()

        self.current_user = current_user or {}
        self.audit_service = AuditService()

        self.staff_service = StaffService()

        self.setWindowTitle("SmartCare - Staff Management")
        self.setMinimumSize(1050, 650)

        self.build_interface()
        self.load_staff()

    def build_interface(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        title = QLabel("STAFF MANAGEMENT")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold; color: #176B55;"
            "padding: 15px;"
        )
        main_layout.addWidget(title)

        subtitle = QLabel(
            "Register, search, view and update healthcare staff"
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(subtitle)

        # Staff registration form
        form_layout = QFormLayout()

        self.staff_number_input = QLineEdit()
        self.first_name_input = QLineEdit()
        self.last_name_input = QLineEdit()
        self.email_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.department_input = QLineEdit()
        self.position_input = QLineEdit()

        form_layout.addRow("Staff Number:", self.staff_number_input)
        form_layout.addRow("First Name:", self.first_name_input)
        form_layout.addRow("Last Name:", self.last_name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Phone:", self.phone_input)
        form_layout.addRow("Department:", self.department_input)
        form_layout.addRow("Position:", self.position_input)

        main_layout.addLayout(form_layout)

        # Action buttons
        button_layout = QHBoxLayout()

        self.register_button = QPushButton("Register Staff")
        self.register_button.clicked.connect(self.register_staff)

        self.update_button = QPushButton("Update Selected Staff")
        self.update_button.clicked.connect(self.update_staff)

        self.clear_button = QPushButton("Clear Form")
        self.clear_button.clicked.connect(self.clear_form)

        self.refresh_button = QPushButton("Refresh Staff")
        self.refresh_button.clicked.connect(self.load_staff)

        button_layout.addWidget(self.register_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.refresh_button)

        main_layout.addLayout(button_layout)

        # Search
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by staff number, name or email..."
        )

        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.search_staff)

        self.show_all_button = QPushButton("Show All")
        self.show_all_button.clicked.connect(self.load_staff)

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_button)
        search_layout.addWidget(self.show_all_button)

        main_layout.addLayout(search_layout)

        # Staff table
        self.staff_table = QTableWidget()
        self.staff_table.setColumnCount(9)

        self.staff_table.setHorizontalHeaderLabels([
            "ID", "Staff Number", "First Name", "Last Name",
            "Email", "Phone", "Department", "Position", "Created At"
        ])

        self.staff_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        self.staff_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.staff_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.staff_table.cellClicked.connect(self.select_staff)

        main_layout.addWidget(self.staff_table)

        self.status_label = QLabel("Ready")
        main_layout.addWidget(self.status_label)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #F4F8F7;
            }

            QLineEdit {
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

    def load_staff(self):
        try:
            staff_list = self.staff_service.get_all_staff()
            self.display_staff(staff_list)
            self.status_label.setText(
                f"Total staff members: {len(staff_list)}"
            )
        except Exception as error:
            QMessageBox.critical(
                self, "Database Error", str(error)
            )

    def display_staff(self, staff_list):
        self.staff_table.setRowCount(0)

        for row_number, staff in enumerate(staff_list):
            self.staff_table.insertRow(row_number)

            values = [
                staff.get("staff_id"),
                staff.get("staff_number"),
                staff.get("first_name"),
                staff.get("last_name"),
                staff.get("email"),
                staff.get("phone"),
                staff.get("department"),
                staff.get("position"),
                staff.get("created_at")
            ]

            for column_number, value in enumerate(values):
                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )
                self.staff_table.setItem(
                    row_number, column_number, item
                )

    def register_staff(self):
        staff_number = self.staff_number_input.text().strip()
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        email = self.email_input.text().strip()

        if not all([staff_number, first_name, last_name, email]):
            QMessageBox.warning(
                self,
                "Missing Information",
                "Staff number, first name, last name and email are required."
            )
            return

        try:
            self.staff_service.register_staff(
                staff_number=staff_number,
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=self.phone_input.text().strip() or None,
                department=self.department_input.text().strip() or None,
                position=self.position_input.text().strip() or None
            )

            if self.current_user.get("user_id"):
                self.audit_service.log_action(
                    self.current_user["user_id"],
                    "STAFF_REGISTERED",
                    f"Staff member {staff_number} was registered."
                )

            QMessageBox.information(
                self, "Success", "Staff registered successfully."
            )

            self.clear_form()
            self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self, "Registration Error", str(error)
            )

    def search_staff(self):
        keyword = self.search_input.text().strip()

        if not keyword:
            self.load_staff()
            return

        try:
            results = self.staff_service.search_staff(keyword)
            self.display_staff(results)
            self.status_label.setText(
                f"Search results: {len(results)}"
            )
        except Exception as error:
            QMessageBox.critical(
                self, "Search Error", str(error)
            )

    def select_staff(self, row, column):
        staff_id_item = self.staff_table.item(row, 0)

        if staff_id_item is None:
            return

        self.selected_staff_id = int(staff_id_item.text())

        fields = [
            self.staff_number_input,
            self.first_name_input,
            self.last_name_input,
            self.email_input,
            self.phone_input,
            self.department_input,
            self.position_input
        ]

        for index, field in enumerate(fields, start=1):
            item = self.staff_table.item(row, index)
            field.setText(item.text() if item else "")

        self.status_label.setText(
            f"Selected staff ID: {self.selected_staff_id}"
        )

    def update_staff(self):
        if not hasattr(self, "selected_staff_id"):
            QMessageBox.warning(
                self, "No Selection",
                "Please select a staff member from the table first."
            )
            return

        try:
            self.staff_service.update_staff(
                staff_id=self.selected_staff_id,
                first_name=self.first_name_input.text().strip(),
                last_name=self.last_name_input.text().strip(),
                email=self.email_input.text().strip(),
                phone=self.phone_input.text().strip() or None,
                department=self.department_input.text().strip() or None,
                position=self.position_input.text().strip() or None
            )

            QMessageBox.information(
                self, "Success", "Staff information updated."
            )

            self.clear_form()
            self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self, "Update Error", str(error)
            )

    def clear_form(self):
        self.staff_number_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.department_input.clear()
        self.position_input.clear()

        if hasattr(self, "selected_staff_id"):
            del self.selected_staff_id

        self.status_label.setText("Form cleared")

if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    window = StaffManagementWindow()
    window.show()
    sys.exit(app.exec())