from dataclasses import dataclass, field
from datetime import date, time
from enum import Enum
from abc import ABC, abstractmethod


class HospitalResource(ABC):
    """Base class for bookable hospital resources."""
    def __init__(self, resource_id: str, name: str):
        if not resource_id.strip() or not name.strip():
            raise ValueError("Resource ID and name are required.")
        self.resource_id = resource_id.strip()
        self.name = name.strip()

    @abstractmethod
    def describe(self) -> str:
        raise NotImplementedError


class Doctor(HospitalResource):
    def __init__(self, doctor_id: str, name: str, specialty: str):
        super().__init__(doctor_id, name)
        if not specialty.strip():
            raise ValueError("Doctor specialty is required.")
        self.specialty = specialty.strip()

    def describe(self) -> str:
        return f"Dr. {self.name} ({self.specialty})"


class ConsultationRoom(HospitalResource):
    def __init__(self, room_id: str, name: str, floor: int):
        super().__init__(room_id, name)
        if floor < 0:
            raise ValueError("Floor cannot be negative.")
        self.floor = floor

    def describe(self) -> str:
        return f"{self.name}, Floor {self.floor}"


@dataclass(frozen=True)
class Patient:
    patient_id: str
    name: str
    phone: str

    def __post_init__(self):
        if not self.patient_id.strip() or not self.name.strip():
            raise ValueError("Patient ID and name are required.")
        if not self.phone.strip():
            raise ValueError("Patient phone is required.")


class AppointmentStatus(str, Enum):
    BOOKED = "Booked"
    CANCELLED = "Cancelled"


@dataclass
class Appointment:
    appointment_id: str
    patient: Patient
    doctor: Doctor
    room: ConsultationRoom
    appointment_date: date
    appointment_time: time
    status: AppointmentStatus = field(default=AppointmentStatus.BOOKED)

    def __post_init__(self):
        if not self.appointment_id.strip():
            raise ValueError("Appointment ID is required.")
        if self.appointment_date < date.today():
            raise ValueError("Appointment date cannot be in the past.")
