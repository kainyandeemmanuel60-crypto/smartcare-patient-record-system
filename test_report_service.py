
from services.report_service import ReportService

report_service = ReportService()

print("\nSMARTCARE REPORT SERVICE TEST")
print("=" * 40)

print("\nOVERVIEW STATISTICS")

statistics = report_service.get_overview_statistics()

for name, total in statistics.items():
    print(f"{name}: {total}")

print("\nAPPOINTMENT STATUS SUMMARY")

statuses = report_service.get_appointment_status_summary()

for item in statuses:
    print(item["status"], ":", item["total"])

print("\nRECENT PATIENT REGISTRATIONS")

patients = report_service.get_recent_patients()

for patient in patients:
    print(
        patient["patient_number"],
        patient["first_name"],
        patient["last_name"]
    )

print("\nREPORT SERVICE TEST COMPLETED")