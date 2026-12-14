"""RBAC tests: call services directly (bypassing the UI) and confirm
the service layer refuses restricted operations.

Allowed calls pass the permission check and then hit the database, so
they raise some other error (or succeed) instead of PermissionError.
The tests only care that PermissionError is NOT raised.
"""
import pytest

from services.patient_service import PatientService
from services.medical_record_service import MedicalRecordService
from services.user_service import UserService


def user(role, user_id=1, staff_id=10):
    return {"user_id": user_id, "staff_id": staff_id,
            "username": role.lower(), "role": role}


def denied(fn, *a, **k):
    with pytest.raises(PermissionError):
        fn(*a, **k)


def not_denied(fn, *a, **k):
    try:
        fn(*a, **k)
    except PermissionError:
        pytest.fail("PermissionError raised but access should be allowed")
    except Exception:
        pass  # passed the permission check; DB result is not under test


REGISTER = ("P1", "A", "B", "2000-01-01", "F")


def test_no_user_is_denied_everywhere():
    denied(PatientService(None).get_all_patients)
    denied(MedicalRecordService(None).get_patient_medical_history, 1)
    denied(UserService(None).get_all_users)


def test_unknown_role_is_denied():
    denied(PatientService(user("Janitor")).get_all_patients)


def test_receptionist():
    u = user("Receptionist")
    not_denied(PatientService(u).register_patient, *REGISTER)
    not_denied(PatientService(u).search_patient, "a")
    denied(MedicalRecordService(u).get_patient_medical_history, 1)
    denied(MedicalRecordService(u).add_medical_record, 1, "dx")


def test_nurse():
    u = user("Nurse")
    not_denied(MedicalRecordService(u).get_patient_medical_history, 1)
    denied(MedicalRecordService(u).add_medical_record, 1, "dx")
    denied(MedicalRecordService(u).update_medical_record, 1, "dx")
    denied(PatientService(u).register_patient, *REGISTER)


def test_doctor():
    u = user("Doctor")
    not_denied(MedicalRecordService(u).add_medical_record, 1, "dx")
    not_denied(MedicalRecordService(u).update_medical_record, 1, "dx")
    denied(UserService(u).create_user, "x", "password123", "Admin")
    denied(UserService(u).deactivate_user, 5)


def test_admin():
    u = user("Admin")
    not_denied(UserService(u).get_all_users)
    not_denied(UserService(u).create_user, "x", "password123", "Nurse")


def test_user_can_view_self_only():
    u = user("Nurse", user_id=7)
    not_denied(UserService(u).get_user_by_id, 7)
    denied(UserService(u).get_user_by_id, 8)


def test_admin_cannot_deactivate_self():
    with pytest.raises(ValueError):
        UserService(user("Admin", user_id=3)).deactivate_user(3)