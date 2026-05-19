-- Purani tables delete karna agar exist karti hain (Reverse order due to FK)
DROP TABLE IF EXISTS Diagnoses;
DROP TABLE IF EXISTS Appointments;
DROP TABLE IF EXISTS Patients;

-- Tables Create karna
CREATE TABLE Patients (
    patient_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100),
    dob DATE NULL, -- Missing DOB handle karne ke liye
    contact VARCHAR(100)
);

CREATE TABLE Appointments (
    appointment_id VARCHAR(10) PRIMARY KEY,
    patient_id VARCHAR(10),
    doctor_id VARCHAR(10),
    appointment_date DATE,
    appointment_time TIME,
    FOREIGN KEY (patient_id) REFERENCES Patients(patient_id)
);

CREATE TABLE Diagnoses (
    diagnosis_id VARCHAR(10) PRIMARY KEY,
    appointment_id VARCHAR(10),
    icd10_code VARCHAR(15),
    description TEXT,
    FOREIGN KEY (appointment_id) REFERENCES Appointments(appointment_id)
);


select * from [dbo].[Appointments];
select * from [dbo].[Diagnoses];
select * from [dbo].[Patients];