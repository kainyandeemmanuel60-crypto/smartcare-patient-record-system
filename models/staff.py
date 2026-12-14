
from .person import Person

class Staff(Person):

    def __init__(
        self,
        staff_number,
        first_name,
        last_name,
        phone,
        email,
        department,
        position
    ):
        super().__init__(first_name, last_name, phone, email)

        self.staff_number = staff_number
        self._department = department
        self._position = position

    @property
    def department(self):
        return self._department

    @property
    def position(self):
        return self._position

    def get_details(self):
        return {
            "staff_number": self.staff_number,
            "full_name": self.get_full_name(),
            "phone": self.phone,
            "email": self.email,
            "department": self.department,
            "position": self.position
        }

    def change_department(self, new_department):
        self._department = new_department