from pydantic import BaseModel


class Patient(BaseModel):
    """
    Represents a synthetic patient in the SHD-100 Pro dataset.
    """

    # Identity
    patient_id: str
    first_name: str
    last_name: str
    age: int
    gender: str

    # Hospital Information
    hospital: str
    department: str
    attending_physician: str

    # Clinical Information
    primary_diagnosis: str