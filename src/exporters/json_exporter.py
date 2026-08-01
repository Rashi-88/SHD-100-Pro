import json
import os


def export_to_json(patients):
    """
    Export the synthetic patient dataset to a JSON file.
    """

    os.makedirs("data/json", exist_ok=True)

    patient_data = []

    for patient in patients:
        data = patient.model_dump()

        # Convert datetime objects to strings
        data["admission_date"] = patient.admission_date.strftime("%Y-%m-%d")
        data["discharge_date"] = patient.discharge_date.strftime("%Y-%m-%d")

        patient_data.append(data)

    output_path = "data/json/patients.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(patient_data, file, indent=4)

    print(f"\n✅ JSON exported successfully to: {output_path}")