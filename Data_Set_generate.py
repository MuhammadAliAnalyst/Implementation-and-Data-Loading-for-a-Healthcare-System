import pandas as pd
import numpy as np
from faker import Faker
import random
import os

fake = Faker()

# --- Folder Path Setup ---
folder_name = "Implementation and Data Loading for a Healthcare System"
base_downloads = os.path.join(os.path.expanduser("~"), "Downloads")
project_folder = os.path.join(base_downloads, folder_name)

# Folder create karna agar nahi bana hua
os.makedirs(project_folder, exist_ok=True)

def generate_mock_data():
    print(f"Data generate ho raha hai aur '{folder_name}' mein save hoga...")

    # 1. Patients
    p_ids = [f"P{i:05d}" for i in range(1, 10001)]
    df_p = pd.DataFrame({
        'patient_id': p_ids,
        'name': [fake.name() for _ in range(10000)],
        'dob': [fake.date_of_birth(minimum_age=1, maximum_age=90) for _ in range(10000)],
        'contact': [fake.email() for _ in range(10000)]
    })
    df_p.loc[df_p.sample(frac=0.05).index, 'dob'] = np.nan
    df_p.to_csv(os.path.join(project_folder, 'patients.csv'), index=False)

    # 2. Appointments
    a_ids = [f"A{i:06d}" for i in range(1, 50001)]
    df_a = pd.DataFrame({
        'appointment_id': a_ids,
        'patient_id': [random.choice(p_ids) for _ in range(50000)],
        'doctor_id': [f"D{random.randint(1,100):03d}" for _ in range(50000)],
        'appointment_date': [fake.date_between(start_date='-1y', end_date='today') for _ in range(50000)],
        'appointment_time': [f"{random.randint(9,17)}:00" for _ in range(50000)]
    })
    dups = df_a.sample(frac=0.01)
    df_a = pd.concat([df_a, dups], ignore_index=True)
    df_a.to_csv(os.path.join(project_folder, 'appointments.csv'), index=False)

    # 3. Diagnoses
    df_d = pd.DataFrame({
        'diagnosis_id': [f"DI{i:06d}" for i in range(1, 20001)],
        'appointment_id': [f"A{random.randint(1, 50000):06d}" for _ in range(20000)],
        'icd10_code': [random.choice(["J45.909", "E11.9", "I10"]) for _ in range(20000)],
        'description': ["General Checkup" for _ in range(20000)]
    })
    df_d.loc[df_d.sample(frac=0.02).index, 'icd10_code'] = "INVALID_CODE"
    df_d.to_csv(os.path.join(project_folder, 'diagnoses.csv'), index=False)

    print("✅ Files Download folder ke project folder mein save ho gayi hain!")

if __name__ == "__main__":
    generate_mock_data()