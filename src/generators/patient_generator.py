from src.generators.demographics_generator import (
    generate_age,
    generate_first_name,
    generate_gender,
    generate_last_name,
)
from src.generators.hospital_generator import (
    generate_department,
    generate_diagnosis,
    generate_doctor,
    generate_hospital,
)
from src.generators.patient_id_generator import PatientIDGenerator
from src.models.patient import Patient

# Create one Patient ID generator
patient_id_generator = PatientIDGenerator()


def generate_patient() -> Patient:
    """
    Generate one synthetic patient.
    """

    # Generate values once so they stay consistent
    gender = generate_gender()
    department = generate_department()

    patient = Patient(
        patient_id=patient_id_generator.generate(),
        first_name=generate_first_name(gender),
        last_name=generate_last_name(),
        age=generate_age(),
        gender=gender,

        hospital=generate_hospital(),
        department=department,
        attending_physician=generate_doctor(department),

        primary_diagnosis=generate_diagnosis(department),
    )

    return patient