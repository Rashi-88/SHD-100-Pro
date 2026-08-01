from src.exporters.csv_exporter import export_to_csv
from src.exporters.json_exporter import export_to_json
from src.exporters.pdf_exporter import export_patient_pdf
from src.generators.dataset_generator import generate_dataset


def main():
    """
    Generate the SHD-100 synthetic dataset.
    """

    print("🏥 Generating SHD-100 Dataset...\n")

    patients = generate_dataset(100)

    # Export dataset
    export_to_csv(patients)
    export_to_json(patients)

    # Generate a PDF for every patient
    for patient in patients:
        export_patient_pdf(patient)

    print("\n🎉 SHD-100 generation completed successfully!")


if __name__ == "__main__":
    main()