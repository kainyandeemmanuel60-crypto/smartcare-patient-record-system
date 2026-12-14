
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox,
    QTableWidget, QTableWidgetItem, QMessageBox,
    QHeaderView
)
from PyQt6.QtCore import Qt

from services.user_service import UserService
from services.staff_service import StaffService
from services.audit_service import AuditService


class UserManagementWindow(QMainWindow):

    def __init__(self, current_user=None):
        super().__init__()

        self.current_user = current_user or {}
        self.user_service = UserService()
        self.staff_service = StaffService()
        self.audit_service = AuditService()

        self.setWindowTitle("SmartCare - User Management")
        self.setMinimumSize(950, 650)

        self.build_interface()
        self.load_users()
        self.load_staff()

    def build_interface(self):
        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        title = QLabel("USER MANAGEMENT")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 24px; font-weight: bold; padding: 15px;"
        )
        layout.addWidget(title)

        form_layout = QVBoxLayout()

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.role_combo = QComboBox()
        self.role_combo.addItems([
            "Admin", "Doctor", "Nurse", "Receptionist"
        ])

        self.staff_combo = QComboBox()
        self.staff_combo.addItem("No staff link", None)

        form_layout.addWidget(QLabel("Username"))
        form_layout.addWidget(self.username_input)

        form_layout.addWidget(QLabel("Password"))
        form_layout.addWidget(self.password_input)

        form_layout.addWidget(QLabel("Role"))
        form_layout.addWidget(self.role_combo)

        form_layout.addWidget(QLabel("Link Staff Member"))
        form_layout.addWidget(self.staff_combo)

        layout.addLayout(form_layout)

        create_button = QPushButton("Create User Account")
        create_button.clicked.connect(self.create_user)
        layout.addWidget(create_button)

        refresh_button = QPushButton("Refresh Users")
        refresh_button.clicked.connect(self.load_users)
        layout.addWidget(refresh_button)

        self.users_table = QTableWidget()
        self.users_table.setColumnCount(6)
        self.users_table.setHorizontalHeaderLabels([
            "User ID", "Username", "Staff ID",
            "Role", "Status", "Created At"
        ])

        self.users_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        layout.addWidget(self.users_table)

        deactivate_button = QPushButton("Deactivate Selected User")
        deactivate_button.clicked.connect(self.deactivate_user)
        layout.addWidget(deactivate_button)

    def load_staff(self):
        try:
            staff_members = self.staff_service.get_all_staff()

            for staff in staff_members:
                self.staff_combo.addItem(
                    f"{staff['staff_number']} - "
                    f"{staff['first_name']} {staff['last_name']}",
                    staff["staff_id"]
                )

        except Exception as error:
            QMessageBox.warning(
                self, "Staff Error", str(error)
            )

    def load_users(self):
        try:
            users = self.user_service.get_all_users()

            self.users_table.setRowCount(len(users))

            for row, user in enumerate(users):
                values = [
                    user.get("user_id"),
                    user.get("username"),
                    user.get("staff_id"),
                    user.get("role"),
                    "Active" if user.get("is_active") else "Inactive",
                    user.get("created_at")
                ]

                for column, value in enumerate(values):
                    self.users_table.setItem(
                        row,
                        column,
                        QTableWidgetItem(
                            str(value) if value is not None else "-"
                        )
                    )

        except Exception as error:
            QMessageBox.critical(
                self, "Loading Error", str(error)
            )

    def create_user(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        role = self.role_combo.currentText()
        staff_id = self.staff_combo.currentData()

        if not username or not password:
            QMessageBox.warning(
                self, "Missing Information",
                "Enter both username and password."
            )
            return

        if len(password) < 8:
            QMessageBox.warning(
                self, "Weak Password",
                "Password must contain at least 8 characters."
            )
            return

        try:
            success = self.user_service.create_user(
                username=username,
                password=password,
                role=role,
                staff_id=staff_id
            )

            if success:
                try:
                    if self.current_user.get("user_id"):
                        self.audit_service.log_action(
                            self.current_user["user_id"],
                            "USER_CREATED",
                            f"Created account '{username}' "
                            f"with role '{role}'."
                        )
                except Exception as audit_error:
                    print("Audit logging failed:", audit_error)

                QMessageBox.information(
                    self, "Success",
                    "User account created successfully."
                )

                self.username_input.clear()
                self.password_input.clear()
                self.load_users()

        except Exception as error:
            QMessageBox.critical(
                self, "Creation Failed", str(error)
            )

    def deactivate_user(self):
        selected_row = self.users_table.currentRow()

        if selected_row < 0:
            QMessageBox.warning(
                self, "Selection Required",
                "Select a user account first."
            )
            return

        user_id_item = self.users_table.item(selected_row, 0)
        username_item = self.users_table.item(selected_row, 1)

        if not user_id_item or not username_item:
            return

        user_id = int(user_id_item.text())
        username = username_item.text()

        if user_id == self.current_user.get("user_id"):
            QMessageBox.warning(
                self, "Not Allowed",
                "You cannot deactivate your own account."
            )
            return

        confirmation = QMessageBox.question(
            self,
            "Confirm Deactivation",
            f"Deactivate account '{username}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        try:
            success = self.user_service.deactivate_user(user_id)

            if success:
                try:
                    self.audit_service.log_action(
                        self.current_user["user_id"],
                        "USER_DEACTIVATED",
                        f"Deactivated account '{username}'."
                    )
                except Exception as audit_error:
                    print("Audit logging failed:", audit_error)

                QMessageBox.information(
                    self, "Success",
                    "User account deactivated."
                )

                self.load_users()

        except Exception as error:
            QMessageBox.critical(
                self, "Deactivation Failed", str(error)
            )
