from src.generators.patient_generator import generate_patient


def generate_dataset(number_of_patients: int):
    """
    Generate a list of synthetic patients.
    """

    patients = []

    for _ in range(number_of_patients):
        patient = generate_patient()
        patients.append(patient)

    return patients