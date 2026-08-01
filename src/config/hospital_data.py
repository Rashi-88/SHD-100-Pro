"""
Hospital knowledge base for SHD-100 Pro.

This file contains the relationships between departments,
diagnoses and attending physicians.
"""

HOSPITAL_DATA = {
    "Cardiology": {
        "diagnoses": [
            "NSTEMI",
            "Acute Inferior STEMI",
            "Heart Failure",
            "Stable Angina",
            "Atrial Fibrillation",
        ],
        "doctors": [
            "Dr. Sarah Mitchell",
            "Dr. James Carter",
        ],
    },

    "Neurology": {
        "diagnoses": [
            "Ischemic Stroke",
            "Transient Ischemic Attack",
            "Epilepsy",
            "Migraine",
        ],
        "doctors": [
            "Dr. Emily Wilson",
            "Dr. David Chen",
        ],
    },

    "Respiratory Medicine": {
        "diagnoses": [
            "Pneumonia",
            "COPD Exacerbation",
            "Asthma",
            "Pulmonary Embolism",
        ],
        "doctors": [
            "Dr. Michael Brown",
            "Dr. Olivia Taylor",
        ],
    },

    "Endocrinology": {
        "diagnoses": [
            "Type 2 Diabetes",
            "Diabetic Ketoacidosis",
            "Hypothyroidism",
            "Hyperthyroidism",
        ],
        "doctors": [
            "Dr. Sophia Green",
            "Dr. Ethan Walker",
        ],
    },

    "Emergency Medicine": {
        "diagnoses": [
            "Sepsis",
            "Syncope",
            "Chest Pain",
            "Acute Kidney Injury",
        ],
        "doctors": [
            "Dr. Benjamin Hall",
            "Dr. Ava Thompson",
        ],
    },
}