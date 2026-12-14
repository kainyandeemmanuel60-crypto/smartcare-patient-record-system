
from services.patient_service import PatientService

service = PatientService()

try:
    patients = service.get_all_patients()

    print("\n===== SMARTCARE PATIENT LIST =====")

    if patients:
        for patient in patients:
            print("------------------------------")
            print("Patient ID:", patient["patient_id"])
            print("Patient Number:", patient["patient_number"])
            print("Name:", patient["first_name"], patient["last_name"])
            print("Gender:", patient["gender"])
            print("Date of Birth:", patient["date_of_birth"])
    else:
        print("No patients registered yet.")

except Exception as error:
    print("Error:", error)
