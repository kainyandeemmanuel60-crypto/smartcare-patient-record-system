
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QHeaderView
)
from PyQt6.QtCore import Qt

from services.audit_service import AuditService

class AuditLogsWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.audit_service = AuditService()

        self.setWindowTitle("SmartCare | Audit Logs")
        self.setMinimumSize(950, 550)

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
                padding: 10px 18px;
                border: none;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #12558a;
            }

            QTableWidget {
                background-color: white;
                border: 1px solid #d9e2ef;
                gridline-color: #d9e2ef;
            }

            QHeaderView::section {
                background-color: #e8eef6;
                padding: 9px;
                font-weight: bold;
            }
        """)

        self.build_interface()
        self.load_logs()

    def build_interface(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(15)

        heading = QLabel("AUDIT LOGS")
        heading.setStyleSheet(
            "font-size: 26px; font-weight: bold; color: #1769aa;"
        )

        description = QLabel(
            "Monitor important activities performed in SmartCare."
        )
        description.setStyleSheet(
            "font-size: 14px; color: #64748b;"
        )

        main_layout.addWidget(heading)
        main_layout.addWidget(description)

        button_layout = QHBoxLayout()

        self.refresh_button = QPushButton("Refresh Logs")
        self.refresh_button.clicked.connect(self.load_logs)

        button_layout.addWidget(self.refresh_button)
        button_layout.addStretch()

        main_layout.addLayout(button_layout)

        self.logs_table = QTableWidget()
        self.logs_table.setColumnCount(5)

        self.logs_table.setHorizontalHeaderLabels([
            "Log ID",
            "User ID",
            "Action",
            "Description",
            "Date and Time"
        ])

        self.logs_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.logs_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.logs_table.setAlternatingRowColors(True)

        header = self.logs_table.horizontalHeader()
        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        main_layout.addWidget(self.logs_table)

        self.status_label = QLabel("Ready")
        main_layout.addWidget(self.status_label)

    def load_logs(self):

        try:
            logs = self.audit_service.get_all_logs()

            self.logs_table.setRowCount(0)

            for log in logs:
                row = self.logs_table.rowCount()
                self.logs_table.insertRow(row)

                values = [
                    log.get("log_id"),
                    log.get("user_id"),
                    log.get("action"),
                    log.get("description"),
                    log.get("created_at")
                ]

                for column, value in enumerate(values):
                    item = QTableWidgetItem(
                        "" if value is None else str(value)
                    )

                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignVCenter
                        | Qt.AlignmentFlag.AlignLeft
                    )

                    self.logs_table.setItem(row, column, item)

            self.status_label.setText(
                f"Loaded {len(logs)} audit record(s)."
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Audit Logs Error",
                str(error)
            )

if __name__ == "__main__":

    import sys

    app = QApplication(sys.argv)

    window = AuditLogsWindow()
    window.show()

    sys.exit(app.exec())