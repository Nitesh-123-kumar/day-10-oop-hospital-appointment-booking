from datetime import date, time, timedelta
import pytest
from hospital_booking.models import Patient, Doctor, ConsultationRoom
from hospital_booking.manager import AppointmentManager


def setup_manager(tmp_path):
    manager = AppointmentManager(tmp_path / "appointments.json")
    patient = Patient("P1", "Asha", "9999999999")
    doctor = Doctor("D1", "Rao", "Cardiology")
    room = ConsultationRoom("R1", "Room 1", 1)
    return manager, patient, doctor, room


def test_book_saves_appointment(tmp_path):
    manager, patient, doctor, room = setup_manager(tmp_path)
    result = manager.book(patient, doctor, room, date.today()+timedelta(days=1), time(10, 0))
    assert result.appointment_id == "APT-0001"
    assert (tmp_path / "appointments.json").exists()


def test_prevent_doctor_double_booking(tmp_path):
    manager, patient, doctor, room = setup_manager(tmp_path)
    tomorrow = date.today()+timedelta(days=1)
    manager.book(patient, doctor, room, tomorrow, time(10, 0))
    with pytest.raises(ValueError, match="already has"):
        manager.book(patient, doctor, room, tomorrow, time(10, 0))


def test_cancel_appointment(tmp_path):
    manager, patient, doctor, room = setup_manager(tmp_path)
    result = manager.book(patient, doctor, room, date.today()+timedelta(days=1), time(10, 0))
    assert manager.cancel(result.appointment_id) is True
    assert manager.cancel("missing") is False


def test_invalid_model_type(tmp_path):
    manager, patient, doctor, room = setup_manager(tmp_path)
    with pytest.raises(TypeError):
        manager.book("patient", doctor, room, date.today()+timedelta(days=1), time(10, 0))
