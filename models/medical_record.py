
from datetime import datetime

class MedicalRecord:

    def __init__(
        self,
        patient_id,
        diagnosis,
        symptoms=None,
        treatment=None,
        notes=None,
        staff_id=None
    ):
        self.patient_id = patient_id
        self.staff_id = staff_id
        self._diagnosis = diagnosis
        self._symptoms = symptoms
        self._treatment = treatment
        self._notes = notes
        self._visit_date = datetime.now()

    @property
    def diagnosis(self):
        return self._diagnosis

    @property
    def visit_date(self):
        return self._visit_date

    def update_record(self, diagnosis, treatment, notes):
        self._diagnosis = diagnosis
        self._treatment = treatment
        self._notes = notes

    def get_details(self):
        return {
            "patient_id": self.patient_id,
            "staff_id": self.staff_id,
            "visit_date": self.visit_date,
            "symptoms": self._symptoms,
            "diagnosis": self.diagnosis,
            "treatment": self._treatment,
            "notes": self._notes
        }