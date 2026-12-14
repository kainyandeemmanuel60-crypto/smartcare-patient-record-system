
from getpass import getpass
from services.user_service import UserService

service = UserService()

username = input("Enter administrator username: ").strip()

if any(user["username"] == username for user in service.get_all_users()):
    print("This username already exists. Choose another username.")
else:
    password = getpass("Enter administrator password: ")
    confirm_password = getpass("Confirm administrator password: ")

    if password != confirm_password:
        print("Passwords do not match.")
    elif len(password) < 8:
        print("Password must contain at least 8 characters.")
    else:
        try:
            account = service.create_user(
                username=username,
                password=password,
                role="Admin"
            )

            print("\nAdministrator account created successfully!")
            print("Username:", account["username"])
            print("Role:", account["role"])

        except Exception as error:
            print("Account creation failed:", error)