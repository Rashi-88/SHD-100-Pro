#  SHD-100 Pro

> A modular Python project for generating synthetic healthcare datasets and realistic hospital discharge summaries.

SHD-100 Pro is a Python-based synthetic healthcare dataset generator that creates realistic patient records and exports them in multiple formats, including **CSV**, **JSON**, and professionally formatted **PDF discharge summaries**.

---

##  Project Status

**Version:** 1.0

**Status:** ✅ Complete

The current version generates 100 synthetic patient records with clinically consistent information and exports the dataset into multiple formats for further analysis or experimentation.

---

#  About the Project

I built SHD-100 Pro to strengthen my understanding of software engineering principles while working on a healthcare-focused project.

Instead of generating completely random data, I wanted to create synthetic patient records that maintain logical relationships between different pieces of clinical information. For example, a patient's diagnosis influences the chief complaint and discharge medications, making the generated discharge summaries more realistic and internally consistent.

The dataset is completely synthetic and is intended for educational purposes, software development, and future AI experiments.

---

#  Features

- Generate **100 synthetic patient records**
- Unique patient IDs
- Random demographics
- Multiple hospitals and departments
- Diagnosis-aware chief complaints
- Diagnosis-aware discharge medications
- Admission and discharge date generation
- Automatic length of stay calculation
- CSV export
- JSON export
- Individual PDF discharge summaries
- Modular Python architecture

---

#  Project Structure

```text
SHD-100-Pro
│
├── data
│   ├── csv
│   ├── json
│   └── pdf
│
├── docs
│   └── screenshots
│
├── src
│   ├── config
│   ├── exporters
│   ├── generators
│   └── models
│
├── tests
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Technologies Used

- Python 3.12
- Pandas
- Pydantic
- ReportLab
- JSON
- Git
- GitHub
- Visual Studio Code

---

#  Getting Started

## Clone the repository

```bash
git clone https://github.com/Rashi-88/SHD-100-Pro.git
```

Move into the project directory.

```bash
cd SHD-100-Pro
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

Run the project.

```bash
python -m src.main
```

---

# Output

Running the project generates:

- 100 synthetic patient records
- CSV dataset
- JSON dataset
- 100 PDF discharge summaries

Generated files are stored inside:

```text
data/
├── csv/
├── json/
└── pdf/
```

---

#  Screenshots

## CSV Dataset

![CSV Output](docs/screenshots/csv_output.png)

---

## JSON Dataset

![JSON Output](docs/screenshots/json_output.png)

---

## PDF Discharge Summary

![PDF Output](docs/screenshots/pdf_output.png)

---

## Terminal Output

![Terminal Output](docs/screenshots/terminal_output.png)

---

#  Design Decisions

One of the main goals of this project was to keep the code modular and easy to maintain.

Instead of placing all functionality inside a single script, dedicated generators were created for different responsibilities, including:

- Patient demographics
- Hospital information
- Patient IDs
- Admission and discharge dates
- Chief complaints
- Medications

This modular approach makes it easier to extend the project with new diagnoses, hospitals, departments, medications, or export formats without changing the overall architecture.

---

#  What I Learned

This project gave me practical experience with:

- Designing modular Python applications
- Working with structured healthcare data
- Object-oriented programming
- Data modelling
- CSV and JSON processing
- PDF generation using ReportLab
- Project organization
- Version control using Git and GitHub

More importantly, it reinforced that building software is much more than writing code. Throughout development I encountered and resolved issues involving imports, JSON serialization, file handling, PDF formatting, project organization, and maintaining consistency between related clinical data. Solving those challenges significantly improved both the project and my understanding of Python development.

---

#  Future Improvements

Some ideas for future versions include:

- Laboratory reports
- Vital signs
- Imaging reports
- Multi-page discharge summaries
- Electronic Health Record (EHR) export
- FHIR compatibility
- REST API
- Web interface

---

# Disclaimer

This project generates **synthetic healthcare data only**.

No real patient information is included, and the generated records should not be used for medical, clinical, or diagnostic purposes.

---

#  Author

**Rashi**

GitHub: https://github.com/Rashi-88

Built as a personal software engineering project exploring synthetic healthcare data generation, modular Python development, and clinical document automation.