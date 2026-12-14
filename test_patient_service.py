
from services.patient_service import PatientService

patient_service = PatientService()

try:
    patient = patient_service.register_patient(
        patient_number="SC-DEMO-001",
        first_name="John",
        last_name="Kamara",
        date_of_birth="2000-05-15",
        gender="Male",
        phone="000000000",
        email="john.demo@example.com",
        address="Freetown"
    )

    print("Patient registered successfully!")
    print("Patient ID:", patient["patient_id"])

except Exception as error:
    print("Registration failed:", error)
