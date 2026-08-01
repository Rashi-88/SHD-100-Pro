import random

CHIEF_COMPLAINTS = {
    "NSTEMI": [
        "Chest pain radiating to the left arm",
        "Severe chest discomfort",
    ],
    "Acute Inferior STEMI": [
        "Sudden severe chest pain",
        "Chest pain with sweating",
    ],
    "Heart Failure": [
        "Shortness of breath",
        "Leg swelling",
    ],
    "Stable Angina": [
        "Chest pain on exertion",
        "Tightness in the chest",
    ],
    "Atrial Fibrillation": [
        "Palpitations",
        "Irregular heartbeat",
    ],
    "Ischemic Stroke": [
        "Sudden weakness on one side",
        "Difficulty speaking",
    ],
    "Transient Ischemic Attack": [
        "Temporary weakness",
        "Brief loss of speech",
    ],
    "Epilepsy": [
        "Seizure episode",
        "Loss of consciousness",
    ],
    "Migraine": [
        "Severe headache",
        "Headache with nausea",
    ],
    "Pneumonia": [
        "Fever and productive cough",
        "Shortness of breath",
    ],
    "COPD Exacerbation": [
        "Worsening breathlessness",
        "Persistent cough",
    ],
    "Asthma": [
        "Wheezing",
        "Difficulty breathing",
    ],
    "Pulmonary Embolism": [
        "Sudden shortness of breath",
        "Sharp chest pain",
    ],
    "Type 2 Diabetes": [
        "High blood sugar",
        "Excessive thirst",
    ],
    "Diabetic Ketoacidosis": [
        "Vomiting and abdominal pain",
        "High blood sugar",
    ],
    "Hypothyroidism": [
        "Fatigue",
        "Weight gain",
    ],
    "Hyperthyroidism": [
        "Weight loss",
        "Palpitations",
    ],
    "Sepsis": [
        "Fever and chills",
        "Confusion and fever",
    ],
    "Syncope": [
        "Fainting episode",
        "Loss of consciousness",
    ],
    "Chest Pain": [
        "Central chest pain",
        "Pressure in the chest",
    ],
    "Acute Kidney Injury": [
        "Reduced urine output",
        "Generalized weakness",
    ],
}


def generate_chief_complaint(diagnosis: str) -> str:
    """
    Generate a chief complaint based on the diagnosis.
    """
    return random.choice(CHIEF_COMPLAINTS.get(diagnosis, ["General illness"]))