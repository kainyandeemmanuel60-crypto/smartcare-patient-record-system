
from services.medical_record_service import MedicalRecordService

def main():
    service = MedicalRecordService()

    print("\n===== SMARTCARE MEDICAL RECORD TEST =====")

    # Test 1: Retrieve registered staff
    print("\n1. REGISTERED STAFF")

    staff = service.get_all_staff()

    if staff:
        for member in staff:
            print(
                member["staff_id"],
                member["staff_number"],
                member["first_name"],
                member["last_name"]
            )
    else:
        print("No staff members registered yet.")

    # Test 2: Retrieve patient medical history
    print("\n2. PATIENT MEDICAL HISTORY")

    patient_id = 1

    records = service.get_patient_medical_history(patient_id)

    if records:
        for record in records:
            print("Record ID:", record["record_id"])
            print("Patient ID:", record["patient_id"])
            print("Diagnosis:", record["diagnosis"])
            print("Visit Date:", record["visit_date"])
            print("-----------------------------")
    else:
        print("No medical records found for this patient.")

    print("\nMEDICAL RECORD SERVICE TEST COMPLETED.")

if __name__ == "__main__":
    main()