
from services.user_service import UserService

user_service = UserService()

print("\n===== SMARTCARE USER SERVICE TEST =====")

# 1. Create a demonstration account
try:
    user = user_service.create_user(
        username="smartcare_demo_user",
        password="DemoPass2026!",
        role="Receptionist"
    )

    print("\n1. USER ACCOUNT CREATED SUCCESSFULLY")
    print(user)

except Exception as error:
    print("\nAccount creation error:")
    print(error)
    raise

# 2. Test correct login details
login = user_service.authenticate_user(
    "smartcare_demo_user",
    "DemoPass2026!"
)

if login:
    print("\n2. CORRECT LOGIN: PASSED")
    print(login)
else:
    print("\n2. CORRECT LOGIN: FAILED")

# 3. Test incorrect password
wrong_login = user_service.authenticate_user(
    "smartcare_demo_user",
    "WrongPassword123"
)

if wrong_login is None:
    print("\n3. INCORRECT PASSWORD: REJECTED SUCCESSFULLY")
else:
    print("\n3. INCORRECT PASSWORD: FAILED")

# 4. Test account deactivation
user_id = user["user_id"]

user_service.deactivate_user(user_id)

inactive_login = user_service.authenticate_user(
    "smartcare_demo_user",
    "DemoPass2026!"
)

if inactive_login is None:
    print("\n4. INACTIVE ACCOUNT: BLOCKED SUCCESSFULLY")
else:
    print("\n4. INACTIVE ACCOUNT: FAILED")

print("\n===== USER SERVICE TEST COMPLETED =====")