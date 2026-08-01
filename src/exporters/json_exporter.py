import json
import os


def export_to_json(patients):
    """
    Export the synthetic patient dataset to a JSON file.
    """

    # Create the output directory if it doesn't exist
    os.makedirs("data/json", exist_ok=True)

    # Convert patients to dictionaries
    patient_data = [patient.model_dump() for patient in patients]

    # Save JSON
    output_path = "data/json/patients.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(patient_data, file, indent=4)

    print(f"\n✅ JSON exported successfully to: {output_path}")