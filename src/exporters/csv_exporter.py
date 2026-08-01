import os
import pandas as pd


def export_to_csv(patients):
    """
    Export the synthetic patient dataset to a CSV file.
    """

    # Create the output directory if it doesn't exist
    os.makedirs("data/csv", exist_ok=True)

    # Convert every patient into a dictionary
    patient_data = [patient.model_dump() for patient in patients]

    # Create a DataFrame
    df = pd.DataFrame(patient_data)

    # Save to CSV
    output_path = "data/csv/patients.csv"
    df.to_csv(output_path, index=False)

    print(f"\n✅ CSV exported successfully to: {output_path}")