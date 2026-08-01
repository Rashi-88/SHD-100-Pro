import os

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate


def export_patient_pdf(patient):
    """
    Generate a discharge summary PDF for one patient.
    """

    os.makedirs("data/pdf", exist_ok=True)

    output_path = f"data/pdf/{patient.patient_id}.pdf"

    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()

    story = []

    # ==========================================================
    # Header
    # ==========================================================

    story.append(
        Paragraph(f"<b>{patient.hospital.upper()}</b>", styles["Title"])
    )

    story.append(
        Paragraph("<b>DISCHARGE SUMMARY</b>", styles["Heading1"])
    )

    story.append(Paragraph("<br/><br/>", styles["Normal"]))

    # ==========================================================
    # Patient Information
    # ==========================================================

    story.append(
        Paragraph("<b>PATIENT INFORMATION</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(f"Patient ID: {patient.patient_id}", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"Name: {patient.first_name} {patient.last_name}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(f"Age: {patient.age}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Gender: {patient.gender}", styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Hospital Information
    # ==========================================================

    story.append(
        Paragraph("<b>HOSPITAL INFORMATION</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(f"Hospital: {patient.hospital}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Department: {patient.department}", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"Attending Physician: {patient.attending_physician}",
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Admission Details
    # ==========================================================

    story.append(
        Paragraph("<b>ADMISSION DETAILS</b>", styles["Heading2"])
    )

    admission = patient.admission_date.strftime("%d-%b-%Y")
    discharge = patient.discharge_date.strftime("%d-%b-%Y")
    stay = (patient.discharge_date - patient.admission_date).days

    story.append(
        Paragraph(f"Admission Date: {admission}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Discharge Date: {discharge}", styles["Normal"])
    )

    story.append(
        Paragraph(f"Length of Stay: {stay} days", styles["Normal"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Clinical Information
    # ==========================================================

    story.append(
        Paragraph("<b>CLINICAL INFORMATION</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"Chief Complaint: {patient.chief_complaint}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"Primary Diagnosis: {patient.primary_diagnosis}",
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Discharge Medications
    # ==========================================================

    story.append(
        Paragraph("<b>DISCHARGE MEDICATIONS</b>", styles["Heading2"])
    )

    for medication in patient.medications:
        story.append(
            Paragraph(f"• {medication}", styles["Normal"])
        )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Discharge Summary
    # ==========================================================

    story.append(
        Paragraph("<b>DISCHARGE SUMMARY</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            "The patient was admitted for evaluation and treatment. "
            "Following appropriate medical management and clinical improvement, "
            "the patient was discharged in stable condition.",
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Follow-up
    # ==========================================================

    story.append(
        Paragraph("<b>FOLLOW-UP</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(
            "• Follow up with primary care physician.",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            "• Continue prescribed medications.",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            "• Seek emergency care if symptoms worsen.",
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/><br/>", styles["Normal"]))

    # ==========================================================
    # Physician Signature
    # ==========================================================

    story.append(
        Paragraph(
            "__________________________________________",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            "<b>Attending Physician</b>",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            patient.attending_physician,
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            patient.department,
            styles["Normal"],
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    # ==========================================================
    # Footer
    # ==========================================================

    story.append(
        Paragraph(
            "<i>Generated by SHD-100 Pro | Synthetic Medical Dataset</i>",
            styles["Normal"],
        )
    )

    doc.build(story)

    print(f"✅ PDF generated: {output_path}")