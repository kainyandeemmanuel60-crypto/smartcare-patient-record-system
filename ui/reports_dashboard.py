
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView
)
from PyQt6.QtCore import Qt

from services.report_service import ReportService


class ReportsDashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.report_service = ReportService()

        self.setWindowTitle("SmartCare | Reports & Analytics")
        self.setMinimumSize(1000, 650)

        self.build_interface()
        self.load_reports()

    def build_interface(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(18)

        # Page heading
        heading = QLabel("REPORTS & ANALYTICS")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
            color: #1769aa;
            padding: 12px;
        """)

        description = QLabel(
            "Monitor SmartCare statistics and appointment activity"
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setStyleSheet(
            "font-size: 13px; color: #64748b;"
        )

        main_layout.addWidget(heading)
        main_layout.addWidget(description)

        # Statistics cards
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(15)

        self.patient_count = self.create_stat_card(
            "TOTAL PATIENTS"
        )

        self.staff_count = self.create_stat_card(
            "TOTAL HEALTHCARE STAFF"
        )

        self.record_count = self.create_stat_card(
            "TOTAL MEDICAL RECORDS"
        )

        self.appointment_count = self.create_stat_card(
            "TOTAL APPOINTMENTS"
        )

        cards_layout.addWidget(self.patient_count["card"])
        cards_layout.addWidget(self.staff_count["card"])
        cards_layout.addWidget(self.record_count["card"])
        cards_layout.addWidget(self.appointment_count["card"])

        main_layout.addLayout(cards_layout)

        # Appointment summary heading
        status_heading = QLabel("APPOINTMENT STATUS SUMMARY")
        status_heading.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
            color: #1769aa;
        """)

        main_layout.addWidget(status_heading)

        self.status_table = QTableWidget()
        self.status_table.setColumnCount(2)
        self.status_table.setHorizontalHeaderLabels([
            "Appointment Status",
            "Total Appointments"
        ])

        self.status_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.status_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.status_table.setAlternatingRowColors(True)
        self.status_table.setMaximumHeight(180)

        main_layout.addWidget(self.status_table)

        # Recent registrations heading
        recent_heading = QLabel("RECENT PATIENT REGISTRATIONS")
        recent_heading.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
            color: #1769aa;
        """)

        main_layout.addWidget(recent_heading)

        self.recent_table = QTableWidget()
        self.recent_table.setColumnCount(5)

        self.recent_table.setHorizontalHeaderLabels([
            "Patient ID",
            "Patient Number",
            "First Name",
            "Last Name",
            "Registration Date"
        ])

        self.recent_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.recent_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.recent_table.setAlternatingRowColors(True)

        main_layout.addWidget(self.recent_table)

        # Refresh button
        refresh_button = QPushButton("Refresh Reports")
        refresh_button.setMinimumHeight(40)
        refresh_button.setStyleSheet("""
            QPushButton {
                background-color: #1769aa;
                color: white;
                font-weight: bold;
                border-radius: 6px;
                padding: 8px;
            }

            QPushButton:hover {
                background-color: #12558a;
            }
        """)

        refresh_button.clicked.connect(self.load_reports)

        main_layout.addWidget(refresh_button)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3f6fb;
            }

            QTableWidget {
                background-color: white;
                border: 1px solid #d8e0eb;
                gridline-color: #e1e7ef;
                font-size: 12px;
            }

            QHeaderView::section {
                background-color: #e8eef6;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
        """)

    def create_stat_card(self, title):

        card = QFrame()
        card.setMinimumHeight(115)

        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 8px;
            }
        """)

        layout = QVBoxLayout(card)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("""
            font-size: 11px;
            font-weight: bold;
            color: #64748b;
            background: transparent;
        """)

        count_label = QLabel("0")
        count_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        count_label.setStyleSheet("""
            font-size: 25px;
            font-weight: bold;
            color: #1769aa;
            background: transparent;
        """)

        layout.addWidget(title_label)
        layout.addWidget(count_label)

        return {
            "card": card,
            "label": count_label
        }

    def load_reports(self):

        try:
            # Load overview statistics
            statistics = (
                self.report_service.get_overview_statistics()
            )

            self.patient_count["label"].setText(
                str(statistics.get("total_patients", 0))
            )

            self.staff_count["label"].setText(
                str(statistics.get("total_staff", 0))
            )

            self.record_count["label"].setText(
                str(statistics.get("total_medical_records", 0))
            )

            self.appointment_count["label"].setText(
                str(statistics.get("total_appointments", 0))
            )

            # Load appointment status summary
            statuses = (
                self.report_service.get_appointment_status_summary()
            )

            self.status_table.setRowCount(len(statuses))

            for row_index, row in enumerate(statuses):

                self.status_table.setItem(
                    row_index, 0,
                    QTableWidgetItem(str(row.get("status", "")))
                )

                self.status_table.setItem(
                    row_index, 1,
                    QTableWidgetItem(str(row.get("total", 0)))
                )

            # Load recent patient registrations
            patients = self.report_service.get_recent_patients(10)

            self.recent_table.setRowCount(len(patients))

            for row_index, patient in enumerate(patients):

                values = [
                    patient.get("patient_id", ""),
                    patient.get("patient_number", ""),
                    patient.get("first_name", ""),
                    patient.get("last_name", ""),
                    patient.get("created_at", "")
                ]

                for column_index, value in enumerate(values):

                    if column_index == 4 and value:
                        value = str(value)

                    item = QTableWidgetItem(str(value or ""))
                    self.recent_table.setItem(
                        row_index,
                        column_index,
                        item
                    )

            self.statusBar().showMessage(
                "Reports loaded successfully."
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Reports Error",
                f"Could not load reports:\n\n{error}"
            )


if __name__ == "__main__":

    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = ReportsDashboard()
    window.show()

    sys.exit(app.exec())
