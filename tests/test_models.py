from datetime import date, time, timedelta
import pytest
from hospital_booking.models import Patient, Doctor, ConsultationRoom, Appointment


def test_patient_creation():
    assert Patient("P1", "Asha", "9999999999").name == "Asha"


def test_patient_requires_name():
    with pytest.raises(ValueError):
        Patient("P1", "", "9999999999")


def test_doctor_is_hospital_resource():
    doctor = Doctor("D1", "Rao", "Cardiology")
    assert doctor.describe() == "Dr. Rao (Cardiology)"


def test_room_rejects_negative_floor():
    with pytest.raises(ValueError):
        ConsultationRoom("R1", "Room", -1)


def test_appointment_rejects_past_date():
    with pytest.raises(ValueError):
        Appointment("A1", Patient("P1", "Asha", "999"), Doctor("D1", "Rao", "Heart"), ConsultationRoom("R1", "Room", 1), date.today()-timedelta(days=1), time(10, 0))
