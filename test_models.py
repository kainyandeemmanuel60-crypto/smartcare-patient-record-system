
from datetime import date

from models import Patient, Staff, MedicalRecord

# Create a patient object
patient = Patient(
    patient_number="SC0001",
    first_name="John",
    last_name="Kamara",
    date_of_birth=date(2000, 5, 15),
    gender="Male",
    phone="076123456",
    email="john@example.com",
    address="Freetown"
)

# Create a staff object
staff = Staff(
    staff_number="ST0001",
    first_name="Mary",
    last_name="Conteh",
    phone="077123456",
    email="mary@example.com",
    department="General Medicine",
    position="Doctor"
)

# Create a medical record
record = MedicalRecord(
    patient_id=1,
    staff_id=1,
    diagnosis="General check-up",
    symptoms="Routine examination",
    treatment="Follow-up appointment"
)

print("===== SMARTCARE OOP TEST =====")

print("\nPATIENT INFORMATION")
print(patient.get_details())

print("\nSTAFF INFORMATION")
print(staff.get_details())

print("\nMEDICAL RECORD")
print(record.get_details())

print("\nOOP TEST COMPLETED SUCCESSFULLY")