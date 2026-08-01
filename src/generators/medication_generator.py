import random

MEDICATIONS = {
    "NSTEMI": [
        "Aspirin 81 mg once daily",
        "Atorvastatin 40 mg at night",
        "Metoprolol 25 mg twice daily",
    ],
    "Acute Inferior STEMI": [
        "Aspirin 81 mg once daily",
        "Clopidogrel 75 mg once daily",
        "Atorvastatin 80 mg at night",
    ],
    "Heart Failure": [
        "Furosemide 40 mg once daily",
        "Lisinopril 10 mg once daily",
        "Spironolactone 25 mg once daily",
    ],
    "Stable Angina": [
        "Aspirin 81 mg once daily",
        "Nitroglycerin 0.4 mg as needed",
    ],
    "Atrial Fibrillation": [
        "Apixaban 5 mg twice daily",
        "Metoprolol 25 mg twice daily",
    ],
    "Ischemic Stroke": [
        "Aspirin 81 mg once daily",
        "Atorvastatin 40 mg at night",
    ],
    "Transient Ischemic Attack": [
        "Clopidogrel 75 mg once daily",
        "Atorvastatin 40 mg at night",
    ],
    "Epilepsy": [
        "Levetiracetam 500 mg twice daily",
    ],
    "Migraine": [
        "Sumatriptan 50 mg as needed",
    ],
    "Pneumonia": [
        "Amoxicillin 500 mg three times daily",
        "Azithromycin 500 mg once daily",
    ],
    "COPD Exacerbation": [
        "Salbutamol inhaler",
        "Prednisolone 40 mg once daily",
    ],
    "Asthma": [
        "Salbutamol inhaler",
    ],
    "Pulmonary Embolism": [
        "Apixaban 5 mg twice daily",
    ],
    "Type 2 Diabetes": [
        "Metformin 500 mg twice daily",
    ],
    "Diabetic Ketoacidosis": [
        "Insulin therapy",
    ],
    "Hypothyroidism": [
        "Levothyroxine 50 mcg once daily",
    ],
    "Hyperthyroidism": [
        "Methimazole 10 mg once daily",
    ],
    "Sepsis": [
        "Piperacillin-Tazobactam IV",
    ],
    "Syncope": [
        "No discharge medications",
    ],
    "Chest Pain": [
        "Aspirin 81 mg once daily",
    ],
    "Acute Kidney Injury": [
        "Supportive care",
    ],
}


def generate_medications(diagnosis: str) -> list[str]:
    """
    Generate discharge medications based on diagnosis.
    """
    return MEDICATIONS.get(diagnosis, ["No medications prescribed"])