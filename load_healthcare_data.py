import pandas as pd
import os
import numpy as np
from sqlalchemy import create_engine

# --- Configuration ---
CONNECTION_STR = "mssql+pyodbc://@LPT-MUHAMMADSHA/HealthcareDB?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
folder_path = os.path.join(os.path.expanduser("~"), "Downloads", "Implementation and Data Loading for a Healthcare System")

def run_healthcare_etl():
    engine = create_engine(CONNECTION_STR)
    print("🚀 ETL Process Started...")

    # ==========================
    # STEP 1: EXTRACT
    # ==========================
    print("Reading CSV files...")
    df_p = pd.read_csv(os.path.join(folder_path, 'patients.csv'))
    df_a = pd.read_csv(os.path.join(folder_path, 'appointments.csv'))
    df_d = pd.read_csv(os.path.join(folder_path, 'diagnoses.csv'))

    # ==========================
    # STEP 2: TRANSFORM (Data Quality Fixes)
    # ==========================
    print("Transforming & Cleaning Data...")

    # Fix 1: Handle Missing DOBs (Requirement: 5% missing)
    # Hum '1900-01-01' as a placeholder use kar rahe hain ya Null chhor sakte hain
    p_missing_before = df_p['dob'].isnull().sum()
    df_p['dob'] = df_p['dob'].fillna('1900-01-01') 

    # Fix 2: Handle Duplicate Appointments (Requirement: 1% duplicates)
    a_count_before = len(df_a)
    df_a = df_a.drop_duplicates(subset=['appointment_id'], keep='first')
    a_duplicates_removed = a_count_before - len(df_a)

    # Fix 3: Handle Invalid ICD-10 Codes (Requirement: 2% invalid)
    # Hum invalid codes ko 'U00.0' (Unknown) se replace kar rahe hain
    d_invalid_before = len(df_d[df_d['icd10_code'] == 'INVALID_CODE'])
    df_d['icd10_code'] = df_d['icd10_code'].replace('INVALID_CODE', 'U00.0')

    # ==========================
    # STEP 3: LOAD
    # ==========================
    print("Loading Data into SQL Server...")
    try:
        # Note: Order is important for Foreign Keys!
        # 1. Load Patients
        df_p.to_sql('Patients', engine, if_exists='append', index=False)
        print("✅ Patients Loaded.")

        # 2. Load Appointments
        df_a.to_sql('Appointments', engine, if_exists='append', index=False)
        print("✅ Appointments Loaded.")

        # 3. Load Diagnoses
        df_d.to_sql('Diagnoses', engine, if_exists='append', index=False)
        print("✅ Diagnoses Loaded.")

        # ==========================
        # VALIDATION REPORT (Console Output)
        # ==========================
        print("\n--- DATA QUALITY REPORT ---")
        print(f"1. Patients: {p_missing_before} missing DOBs fixed (set to 1900-01-01).")
        print(f"2. Appointments: {a_duplicates_removed} duplicate records removed.")
        print(f"3. Diagnoses: {d_invalid_before} invalid ICD-10 codes flagged/corrected.")
        print("---------------------------\n")
        print("Mubarak ho! ETL Process Successfully Complete.")

    except Exception as e:
        print(f"❌ Error during loading: {e}")

if __name__ == "__main__":
    run_healthcare_etl()