
from abc import ABC, abstractmethod

class Person(ABC):
    "Abstract parent class for people in SmartCare."

    def __init__(self, first_name, last_name, phone, email=None):
        self._first_name = first_name
        self._last_name = last_name
        self._phone = phone
        self._email = email

    @property
    def first_name(self):
        return self._first_name

    @property
    def last_name(self):
        return self._last_name

    @property
    def phone(self):
        return self._phone

    @property
    def email(self):
        return self._email

    @abstractmethod
    def get_details(self):
        """Return the person's details."""
        pass

    def get_full_name(self):
        return f"{self._first_name} {self._last_name}"