from src.generators.chief_complaint_generator import generate_chief_complaint
from src.generators.date_generator import (
    generate_admission_date,
    generate_discharge_date,
)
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
from src.generators.medication_generator import generate_medications
from src.generators.patient_id_generator import PatientIDGenerator
from src.models.patient import Patient

patient_id_generator = PatientIDGenerator()


def generate_patient() -> Patient:
    """
    Generate one synthetic patient.
    """

    gender = generate_gender()
    department = generate_department()

    admission_date = generate_admission_date()
    discharge_date = generate_discharge_date(admission_date)

    diagnosis = generate_diagnosis(department)
    chief_complaint = generate_chief_complaint(diagnosis)
    medications = generate_medications(diagnosis)

    patient = Patient(
        patient_id=patient_id_generator.generate(),

        first_name=generate_first_name(gender),
        last_name=generate_last_name(),
        age=generate_age(),
        gender=gender,

        hospital=generate_hospital(),
        department=department,
        attending_physician=generate_doctor(department),

        admission_date=admission_date,
        discharge_date=discharge_date,

        chief_complaint=chief_complaint,
        primary_diagnosis=diagnosis,

        medications=medications,
    )

    return patient