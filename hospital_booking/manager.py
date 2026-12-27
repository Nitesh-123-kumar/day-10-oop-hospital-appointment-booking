import json
import time as timer
from pathlib import Path
from datetime import date, time
from .models import Patient, Doctor, ConsultationRoom, Appointment, AppointmentStatus


class AppointmentManager:
    def __init__(self, data_file="data/appointments.json"):
        self.data_file = Path(data_file)
        self.appointments = []

    def book(self, patient: Patient, doctor: Doctor, room: ConsultationRoom,
             appointment_date: date, appointment_time: time) -> Appointment:
        if not isinstance(patient, Patient) or not isinstance(doctor, Doctor) or not isinstance(room, ConsultationRoom):
            raise TypeError("Use valid Patient, Doctor, and ConsultationRoom objects.")
        if appointment_date < date.today():
            raise ValueError("Appointment date cannot be in the past.")
        for item in self.appointments:
            if item.status == AppointmentStatus.BOOKED and item.doctor.resource_id == doctor.resource_id and item.appointment_date == appointment_date and item.appointment_time == appointment_time:
                raise ValueError("Doctor already has an appointment at this date and time.")
        appointment = Appointment(f"APT-{len(self.appointments)+1:04d}", patient, doctor, room, appointment_date, appointment_time)
        self.appointments.append(appointment)
        self._save()
        return appointment

    def cancel(self, appointment_id: str) -> bool:
        for item in self.appointments:
            if item.appointment_id == appointment_id and item.status == AppointmentStatus.BOOKED:
                item.status = AppointmentStatus.CANCELLED
                self._save()
                return True
        return False

    def _save(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        payload = [{"appointment_id": a.appointment_id, "patient_id": a.patient.patient_id,
                    "patient_name": a.patient.name, "doctor_id": a.doctor.resource_id,
                    "doctor": a.doctor.name, "specialty": a.doctor.specialty,
                    "room": a.room.name, "date": a.appointment_date.isoformat(),
                    "time": a.appointment_time.strftime("%H:%M"), "status": a.status.value}
                   for a in self.appointments]
        self.data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def run_demo():
    manager = AppointmentManager()
    patient = Patient("P-101", "Aarav Sharma", "9876543210")
    doctor = Doctor("D-01", "Meera Shah", "Cardiology")
    room = ConsultationRoom("R-12", "Consultation Room 12", 1)
    start = timer.perf_counter()
    booked = manager.book(patient, doctor, room, date.today().replace(day=min(date.today().day+1, 28)), time(10, 30))
    elapsed = timer.perf_counter() - start
    print("Hospital Appointment Booking - OOP Demo")
    print(f"Appointment: {booked.appointment_id} | {patient.name} | {doctor.describe()}")
    print(f"Room: {room.describe()} | Date: {booked.appointment_date} | Time: {booked.appointment_time}")
    print(f"Status: {booked.status.value} | Execution time: {elapsed:.6f} seconds")
    print(f"Saved to: {manager.data_file}")
