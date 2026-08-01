class PatientIDGenerator:
    """
    Generates unique patient IDs for SHD-100 Pro.
    """

    def __init__(self):
        self.current_id = 1

    def generate(self) -> str:
        """
        Generate the next patient ID.
        """

        patient_id = f"SHD{self.current_id:04d}"

        self.current_id += 1

        return patient_id