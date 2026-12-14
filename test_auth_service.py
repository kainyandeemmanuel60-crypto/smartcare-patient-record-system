
from services.auth_service import AuthService

auth = AuthService()

test_users = [
    {"username": "smartcare_admin", "role": "Admin"},
    {"username": "doctor_demo", "role": "Doctor"},
    {"username": "nurse_demo", "role": "Nurse"},
    {"username": "reception_demo", "role": "Receptionist"}
]

for user in test_users:
    print(f"\nROLE: {user['role']}")

    permissions = auth.get_permissions(user)

    for permission in sorted(permissions):
        print(" -", permission)

print("\n===== PERMISSION TESTS =====")

print(
    "Admin can manage users:",
    auth.has_permission(test_users[0], "manage_users")
)

print(
    "Doctor can manage medical records:",
    auth.has_permission(test_users[1], "manage_medical_records")
)

print(
    "Nurse can manage users:",
    auth.has_permission(test_users[2], "manage_users")
)

print(
    "Receptionist can register patients:",
    auth.has_permission(test_users[3], "register_patients")
)

print("\nAUTHENTICATION PERMISSION TEST COMPLETED")