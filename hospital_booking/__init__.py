"""OOP Hospital Appointment Booking package."""
from .models import Patient, Doctor, Appointment, AppointmentStatus
from .manager import AppointmentManager

__all__ = ["Patient", "Doctor", "Appointment", "AppointmentStatus", "AppointmentManager"]
