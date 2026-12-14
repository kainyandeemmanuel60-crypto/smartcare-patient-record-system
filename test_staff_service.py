
from services.staff_service import StaffService


def main():

    service = StaffService()

    print("\n===== SMARTCARE STAFF MANAGEMENT TEST =====")

    # 1. Register a demo staff member
    print("\n1. STAFF REGISTRATION")

    try:
        staff = service.register_staff(
            staff_number="SC-STAFF-002",
            first_name="David",
            last_name="Conteh",
            email="david.conteh.demo@example.com",
            phone="0760000000",
            department="General Medicine",
            position="Medical Officer"
        )

        if staff:
            print("Staff registered successfully!")
            print("Staff ID:", staff["staff_id"])
            print("Staff Number:", staff["staff_number"])
            print("Name:", staff["first_name"], staff["last_name"])

    except Exception as error:
        print("Registration error:", error)

    # 2. Display all staff
    print("\n2. ALL REGISTERED STAFF")

    try:
        staff_list = service.get_all_staff()

        if staff_list:
            for member in staff_list:
                print(
                    member["staff_id"],
                    member["staff_number"],
                    member["first_name"],
                    member["last_name"],
                    member["department"]
                )
        else:
            print("No staff members found.")

    except Exception as error:
        print("Staff listing error:", error)

    # 3. Search for staff
    print("\n3. STAFF SEARCH")

    try:
        results = service.search_staff("David")

        for member in results:
            print(
                "Found:",
                member["first_name"],
                member["last_name"]
            )

        if not results:
            print("No matching staff found.")

    except Exception as error:
        print("Search error:", error)

    print("\n===== STAFF SERVICE TEST COMPLETED =====")


if __name__ == "__main__":
    main()
