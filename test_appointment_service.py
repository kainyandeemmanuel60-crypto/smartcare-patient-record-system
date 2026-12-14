
from services.appointment_service import AppointmentService

service = AppointmentService()

print("\nSMARTCARE APPOINTMENT SERVICE TEST")
print("-----------------------------------")

try:
    appointments = service.get_all_appointments()

    print("Database connection: Successful")
    print("Appointment service: Working")
    print("Total appointments:", len(appointments))

    for appointment in appointments:
        print(appointment)

    print("\nAPPOINTMENT SERVICE TEST COMPLETED")

except Exception as error:
    print("TEST FAILED:", error)