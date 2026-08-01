import random

from src.config.hospital_data import HOSPITAL_DATA

HOSPITALS = [
    "University Hospital",
    "City General Hospital",
    "St. Mary's Medical Center",
    "Central Healthcare Institute",
    "Riverside Hospital",
]


def generate_hospital() -> str:
    """Generate a random hospital."""
    return random.choice(HOSPITALS)


def generate_department() -> str:
    """Generate a department."""
    return random.choice(list(HOSPITAL_DATA.keys()))


def generate_doctor(department: str) -> str:
    """Generate a doctor based on department."""
    return random.choice(HOSPITAL_DATA[department]["doctors"])


def generate_diagnosis(department: str) -> str:
    """Generate a diagnosis based on department."""
    return random.choice(HOSPITAL_DATA[department]["diagnoses"])