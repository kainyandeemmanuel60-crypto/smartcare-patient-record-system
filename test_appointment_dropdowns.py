
from services.patient_service import PatientService
from services.staff_service import StaffService

patient_service = PatientService()
staff_service = StaffService()

print("\nSMARTCARE DROPDOWN TEST")
print("-----------------------")

try:
    patients = patient_service.get_all_patients()
    print("\nPATIENTS FOUND:", len(patients))

    for patient in patients:
        print(
            patient["patient_id"],
            patient["first_name"],
            patient["last_name"]
        )

    staff_members = staff_service.get_all_staff()
    print("\nSTAFF MEMBERS FOUND:", len(staff_members))

    for staff in staff_members:
        print(
            staff["staff_id"],
            staff["first_name"],
            staff["last_name"]
        )

except Exception as error:
    print("\nERROR:", error)
