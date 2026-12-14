
from datetime import date
from .person import Person

class Patient(Person):

    def __init__(
        self,
        patient_number,
        first_name,
        last_name,
        date_of_birth,
        gender,
        phone,
        email=None,
        address=None,
        emergency_contact=None,
        emergency_phone=None
    ):
        super().__init__(first_name, last_name, phone, email)

        self.patient_number = patient_number
        self._date_of_birth = date_of_birth
        self._gender = gender
        self._address = address
        self._emergency_contact = emergency_contact
        self._emergency_phone = emergency_phone

    @property
    def date_of_birth(self):
        return self._date_of_birth

    @property
    def gender(self):
        return self._gender

    @property
    def address(self):
        return self._address

    def calculate_age(self):
        today = date.today()
        return (
            today.year - self._date_of_birth.year
            - ((today.month, today.day) <
               (self._date_of_birth.month, self._date_of_birth.day))
        )

    def get_details(self):
        return {
            "patient_number": self.patient_number,
            "full_name": self.get_full_name(),
            "date_of_birth": self.date_of_birth,
            "age": self.calculate_age(),
            "gender": self.gender,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }

    def update_contact(self, phone, email, address):
        self._phone = phone
        self._email = email
        self._address = address