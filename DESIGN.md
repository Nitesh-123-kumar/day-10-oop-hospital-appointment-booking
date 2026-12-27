# Design Notes

## Class hierarchy

```text
HospitalResource (abstract)
├── Doctor
└── ConsultationRoom

Patient (validated data model)
Appointment (Patient + Doctor + ConsultationRoom)
AppointmentManager (booking, cancellation, JSON persistence)
```

## Key decisions
- `HospitalResource` defines a common identity and abstract `describe()` operation.
- `Doctor` and `ConsultationRoom` inherit the common resource contract.
- `AppointmentManager` owns booking rules and persistence rather than placing them in the UI/demo.
- Validation rejects blank identifiers, missing patient details, negative room floors, past dates, and invalid object types.
- Double-booking protection checks doctor, date, and time.
- JSON is used for a simple, dependency-free local persistence layer. A production deployment would replace it with a transactional database and authentication/authorization.

## Error handling and edge cases
- Empty patient or resource fields.
- Invalid room floor.
- Past appointment date.
- Wrong object type passed to the manager.
- Duplicate doctor slot.
- Cancelling a missing or already-cancelled appointment.

## Timing
The demo measures booking operation duration with `time.perf_counter()`. Actual timing varies by machine and filesystem.
