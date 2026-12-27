# Day 10 – OOP Hospital Appointment Booking

A beginner-friendly, object-oriented hospital appointment booking package. It demonstrates inheritance, abstraction, encapsulation through model objects, validation, persistence, automated tests, and GitHub Actions.

## Features
- Abstract `HospitalResource` base class with `Doctor` and `ConsultationRoom` subclasses.
- `Patient` and `Appointment` models with input validation.
- `AppointmentManager` to book and cancel appointments.
- Prevents booking the same doctor for the same date and time twice.
- Saves appointment records as JSON.
- Automated edge-case tests and GitHub Actions on every push.
- Execution-time measurement in the demo.

## Run with one command
Install the package once:

```powershell
python -m pip install .
```

Then run from any terminal where the package is installed:

```powershell
hospital-booking
```

Or run directly from the project folder without installation:

```powershell
python -m hospital_booking
```

## Development setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v --cov=hospital_booking
```

## Configuration and data
Hospital settings are stored in `config/settings.json`. Appointment records are written to `data/appointments.json`. The demo currently uses sample values; change them in `hospital_booking/manager.py` to try another example.

## Design
See [DESIGN.md](DESIGN.md) for class responsibilities, relationships, and design decisions.
