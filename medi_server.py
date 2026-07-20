from datetime import datetime
import json
import os
patients = {}
# medi_server.py
from mcp.server.fastmcp import FastMCP
from datetime import datetime

# Create the MCP server
mcp = FastMCP("MediCareAssistant")

# ============================================================
# SECTION 1: PATIENT RECORDS MANAGER
# ============================================================

# In-memory "database" - just a Python dictionary for this demo
DATA_FILE = "patients.json"

def load_patients():
    """Load patient data from the JSON file if it exists"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_patients():
    """Save current patient data to the JSON file"""
    with open(DATA_FILE, "w") as f:
        json.dump(patients, f, indent=2)

patients = load_patients()

@mcp.tool()
def add_patient(patient_id: str, name: str, age: int, gender: str) -> str:
    """Add a new patient record
    Args:
        patient_id: unique ID for the patient (e.g. P001)
        name: patient's full name
        age: patient's age in years
        gender: patient's gender
    """
    if patient_id in patients:
        return f"Patient ID {patient_id} already exists."

    patients[patient_id] = {
        "name": name,
        "age": age,
        "gender": gender,
        "symptoms": [],
        "appointments": []
    }
    save_patients()
    return f"Patient {name} (ID: {patient_id}) added successfully."


@mcp.tool()
def get_patient(patient_id: str) -> str:
    """View a patient's full record
    Args:
        patient_id: the patient's unique ID
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}."

    p = patients[patient_id]
    return (
        f"Patient ID: {patient_id}\n"
        f"Name: {p['name']}\n"
        f"Age: {p['age']}\n"
        f"Gender: {p['gender']}\n"
        f"Symptoms logged: {len(p['symptoms'])}\n"
        f"Appointments: {len(p['appointments'])}"
    )


@mcp.tool()
def list_patients() -> str:
    """List all patients currently in the system"""
    if not patients:
        return "No patients in the system yet."

    result = "Patients in system:\n"
    for pid, p in patients.items():
        result += f"- {pid}: {p['name']} ({p['age']} yrs, {p['gender']})\n"
    return result


# ============================================================
# SECTION 2: BMI & HEALTH METRICS CALCULATOR
# ============================================================

@mcp.tool()
def calculate_bmi(weight_kg: float, height_m: float) -> str:
    """Calculate Body Mass Index (BMI) from weight and height
    Args:
        weight_kg: weight in kilograms
        height_m: height in meters
    """
    if height_m <= 0 or weight_kg <= 0:
        return "Weight and height must be positive numbers."

    bmi = weight_kg / (height_m ** 2)
    bmi = round(bmi, 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return f"BMI: {bmi} — Category: {category} (general reference only, not a diagnosis)"


# ============================================================
# SECTION 3: APPOINTMENT SCHEDULER
# ============================================================

@mcp.tool()
def book_appointment(patient_id: str, date: str, reason: str) -> str:
    """Book an appointment for a patient
    Args:
        patient_id: the patient's unique ID
        date: appointment date, format YYYY-MM-DD
        reason: reason for the visit
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}. Add them first."

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return "Invalid date format. Please use YYYY-MM-DD."

    appointment = {"date": date, "reason": reason}
    patients[patient_id]["appointments"].append(appointment)
    save_patients()

    return f"Appointment booked for {patients[patient_id]['name']} on {date} — Reason: {reason}"

@mcp.tool()
def view_appointments(patient_id: str) -> str:
    """View all appointments for a patient
    Args:
        patient_id: the patient's unique ID
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}."

    appts = patients[patient_id]["appointments"]
    if not appts:
        return f"No appointments scheduled for {patients[patient_id]['name']}."

    result = f"Appointments for {patients[patient_id]['name']}:\n"
    for a in appts:
        result += f"- {a['date']}: {a['reason']}\n"
    return result


# ============================================================
# SECTION 4: SYMPTOM LOGGER (tracking only, NOT diagnosis)
# ============================================================

@mcp.tool()
def log_symptom(patient_id: str, symptom: str, severity: str) -> str:
    """Log a symptom for a patient (for tracking purposes only, not a diagnosis)
    Args:
        patient_id: the patient's unique ID
        symptom: description of the symptom (e.g. 'headache', 'fever')
        severity: severity level (e.g. 'mild', 'moderate', 'severe')
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}. Add them first."

    entry = {
        "symptom": symptom,
        "severity": severity,
        "logged_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    patients[patient_id]["symptoms"].append(entry)
    save_patients()

    return f"Symptom logged for {patients[patient_id]['name']}: {symptom} ({severity})"
@mcp.tool()
def delete_patient(patient_id: str) -> str:
    """Delete a patient record permanently
    Args:
        patient_id: the patient's unique ID to delete
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}."

    name = patients[patient_id]["name"]
    del patients[patient_id]
    save_patients()

    return f"Patient {name} (ID: {patient_id}) has been deleted."

@mcp.tool()
def view_symptom_history(patient_id: str) -> str:
    """View a patient's logged symptom history
    Args:
        patient_id: the patient's unique ID
    """
    if patient_id not in patients:
        return f"No patient found with ID {patient_id}."

    history = patients[patient_id]["symptoms"]
    if not history:
        return f"No symptoms logged for {patients[patient_id]['name']}."

    result = f"Symptom history for {patients[patient_id]['name']}:\n"
    for s in history:
        result += f"- [{s['logged_at']}] {s['symptom']} — {s['severity']}\n"
    return result


# ============================================================
# RUN THE SERVER
# ============================================================
if __name__ == "__main__":
    mcp.run()