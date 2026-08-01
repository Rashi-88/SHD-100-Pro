from datetime import datetime

from pydantic import BaseModel


class Patient(BaseModel):
    """
    Represents a synthetic patient in the SHD-100 Pro dataset.
    """

    patient_id: str

    first_name: str
    last_name: str
    age: int
    gender: str

    hospital: str
    department: str
    attending_physician: str

    admission_date: datetime
    discharge_date: datetime

    chief_complaint: str
    primary_diagnosis: str

    medications: list[str]