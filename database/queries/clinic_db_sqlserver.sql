-- =====================================================
-- Clinic Database (SQL Server / T-SQL)
-- Generated from the Clinic ER (Chen notation) diagram
-- =====================================================

USE master;
GO

IF DB_ID('clinic_db') IS NOT NULL
BEGIN
    ALTER DATABASE clinic_db SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE clinic_db;
END
GO

CREATE DATABASE clinic_db;
GO

USE clinic_db;
GO

-- ---------------------- Department ----------------------
CREATE TABLE Department (
    Department_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Department_Name NVARCHAR(100) NOT NULL UNIQUE,
    Description     NVARCHAR(MAX),
    Location        NVARCHAR(100)
);
GO

-- ---------------------- Doctor ----------------------
-- Department 1 --Works In--> N Doctor
CREATE TABLE Doctor (
    Doctor_ID        INT IDENTITY(1,1) PRIMARY KEY,
    Doctor_Name      NVARCHAR(100) NOT NULL,
    Phone            VARCHAR(20),
    Email            VARCHAR(100),
    Experience       INT CHECK (Experience >= 0),            -- years
    Consultation_Fee DECIMAL(10,2) NOT NULL DEFAULT 0,
    Department_ID    INT NOT NULL,
    FOREIGN KEY (Department_ID) REFERENCES Department(Department_ID)
);
GO

-- unique email, but allows many NULLs
CREATE UNIQUE INDEX UX_Doctor_Email ON Doctor(Email) WHERE Email IS NOT NULL;
GO

-- ---------------------- Staff ----------------------
-- Department 1 --Employs--> N Staff
CREATE TABLE Staff (
    Staff_ID      INT IDENTITY(1,1) PRIMARY KEY,
    Staff_Name    NVARCHAR(100) NOT NULL,
    Job_Title     NVARCHAR(100),
    Phone         VARCHAR(20),
    Salary        DECIMAL(10,2) CHECK (Salary >= 0),
    Department_ID INT NOT NULL,
    FOREIGN KEY (Department_ID) REFERENCES Department(Department_ID)
);
GO

-- ---------------------- Patient ----------------------
CREATE TABLE Patient (
    Patient_ID      INT IDENTITY(1,1) PRIMARY KEY,
    Patient_Name    NVARCHAR(100) NOT NULL,
    Gender          VARCHAR(10) NOT NULL CHECK (Gender IN ('Male','Female')),
    Date_Of_Birth   DATE NOT NULL,
    Phone           VARCHAR(20),
    Email           VARCHAR(100),
    Address         NVARCHAR(255),
    Blood_Type      VARCHAR(3) CHECK (Blood_Type IN ('A+','A-','B+','B-','AB+','AB-','O+','O-')),
    Emergency_Phone VARCHAR(20)
);
GO

-- ---------------------- Medical_History ----------------------
-- Patient 1 --Has--> N Medical_History
CREATE TABLE Medical_History (
    History_ID         INT IDENTITY(1,1) PRIMARY KEY,
    Patient_ID         INT NOT NULL,
    Medical_Condition  NVARCHAR(255),
    Allergies          NVARCHAR(MAX),
    Previous_Surgeries NVARCHAR(MAX),
    Chronic_Diseases   NVARCHAR(MAX),
    FOREIGN KEY (Patient_ID) REFERENCES Patient(Patient_ID) ON DELETE CASCADE
);
GO

-- ---------------------- Appointment ----------------------
-- Patient 1 --Books--> N Appointment
-- Doctor  1 --Assigned To--> N Appointment
CREATE TABLE Appointment (
    Appointment_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Patient_ID       INT NOT NULL,
    Doctor_ID        INT NOT NULL,
    Appointment_Date DATE NOT NULL,
    Appointment_Time TIME NOT NULL,
    Booking_Date     DATETIME NOT NULL DEFAULT GETDATE(),
    Status           VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
                     CHECK (Status IN ('Scheduled','Completed','Cancelled','No-Show')),
    FOREIGN KEY (Patient_ID) REFERENCES Patient(Patient_ID),
    FOREIGN KEY (Doctor_ID)  REFERENCES Doctor(Doctor_ID),
    -- the doctor can't have two appointments at the same time
    UNIQUE (Doctor_ID, Appointment_Date, Appointment_Time)
);
GO

-- ---------------------- Medical_Visit ----------------------
-- Appointment 1 --Results In--> 0..1 Medical_Visit
CREATE TABLE Medical_Visit (
    Visit_ID       INT IDENTITY(1,1) PRIMARY KEY,
    Appointment_ID INT NOT NULL UNIQUE,                      -- UNIQUE => max one visit per appointment
    Visit_Date     DATETIME NOT NULL DEFAULT GETDATE(),
    Symptoms       NVARCHAR(MAX),
    Diagnosis      NVARCHAR(MAX),
    Doctor_Notes   NVARCHAR(MAX),
    Follow_Up_Date DATE,
    FOREIGN KEY (Appointment_ID) REFERENCES Appointment(Appointment_ID)
);
GO

-- ---------------------- Medicine ----------------------
CREATE TABLE Medicine (
    Medicine_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Medicine_Name NVARCHAR(100) NOT NULL,
    Manufacturer  NVARCHAR(100),
    Description   NVARCHAR(MAX)
);
GO

-- ---------------------- Prescription ----------------------
-- Medical_Visit 1 --Issues--> N Prescription
CREATE TABLE Prescription (
    Prescription_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Visit_ID          INT NOT NULL,
    Prescription_Date DATE NOT NULL DEFAULT GETDATE(),
    FOREIGN KEY (Visit_ID) REFERENCES Medical_Visit(Visit_ID) ON DELETE CASCADE
);
GO

-- ---------------------- Prescription_Item ----------------------
-- Prescription 1 --Contains--> N Prescription_Item
-- Medicine     1 --Listed In--> N Prescription_Item
CREATE TABLE Prescription_Item (
    Prescription_Item_ID INT IDENTITY(1,1) PRIMARY KEY,
    Prescription_ID      INT NOT NULL,
    Medicine_ID          INT NOT NULL,
    Dosage               NVARCHAR(50),
    Frequency            NVARCHAR(50),
    Duration             NVARCHAR(50),
    FOREIGN KEY (Prescription_ID) REFERENCES Prescription(Prescription_ID) ON DELETE CASCADE,
    FOREIGN KEY (Medicine_ID)     REFERENCES Medicine(Medicine_ID)
);
GO

-- ---------------------- Medical_Service ----------------------
CREATE TABLE Medical_Service (
    Service_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Service_Name NVARCHAR(100) NOT NULL,
    Description  NVARCHAR(MAX),
    Service_Cost DECIMAL(10,2) NOT NULL CHECK (Service_Cost >= 0)
);
GO

-- ---------------------- Visit_Service ----------------------
-- Medical_Visit   1 --Includes--> N Visit_Service
-- Medical_Service 1 --Provided As--> N Visit_Service
CREATE TABLE Visit_Service (
    Visit_Service_ID INT IDENTITY(1,1) PRIMARY KEY,
    Visit_ID         INT NOT NULL,
    Service_ID       INT NOT NULL,
    Quantity         INT NOT NULL DEFAULT 1 CHECK (Quantity > 0),
    FOREIGN KEY (Visit_ID)   REFERENCES Medical_Visit(Visit_ID) ON DELETE CASCADE,
    FOREIGN KEY (Service_ID) REFERENCES Medical_Service(Service_ID)
);
GO

-- ---------------------- Lab_Test ----------------------
CREATE TABLE Lab_Test (
    Test_ID   INT IDENTITY(1,1) PRIMARY KEY,
    Test_Name NVARCHAR(100) NOT NULL,
    Test_Type NVARCHAR(50),
    Test_Cost DECIMAL(10,2) NOT NULL CHECK (Test_Cost >= 0)
);
GO

-- ---------------------- Lab_Order ----------------------
-- Lab_Test      1 --Ordered In--> N Lab_Order
-- Medical_Visit 1 --Requires--> N Lab_Order
CREATE TABLE Lab_Order (
    Lab_Order_ID INT IDENTITY(1,1) PRIMARY KEY,
    Visit_ID     INT NOT NULL,
    Test_ID      INT NOT NULL,
    Order_Date   DATE NOT NULL DEFAULT GETDATE(),
    Result       NVARCHAR(MAX),
    Status       VARCHAR(20) NOT NULL DEFAULT 'Ordered'
                 CHECK (Status IN ('Ordered','In Progress','Completed','Cancelled')),
    FOREIGN KEY (Visit_ID) REFERENCES Medical_Visit(Visit_ID) ON DELETE CASCADE,
    FOREIGN KEY (Test_ID)  REFERENCES Lab_Test(Test_ID)
);
GO

-- ---------------------- Invoice ----------------------
-- Medical_Visit 1 --Generates--> 0..1 Invoice
CREATE TABLE Invoice (
    Invoice_ID     INT IDENTITY(1,1) PRIMARY KEY,
    Visit_ID       INT NOT NULL UNIQUE,
    Invoice_Date   DATE NOT NULL DEFAULT GETDATE(),
    Total_Amount   DECIMAL(10,2) NOT NULL CHECK (Total_Amount >= 0),
    Discount       DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (Discount >= 0),
    Final_Amount   AS (Total_Amount - Discount) PERSISTED,
    Payment_Status VARCHAR(20) NOT NULL DEFAULT 'Unpaid'
                   CHECK (Payment_Status IN ('Unpaid','Partially Paid','Paid')),
    FOREIGN KEY (Visit_ID) REFERENCES Medical_Visit(Visit_ID),
    CHECK (Discount <= Total_Amount)
);
GO

-- ---------------------- Payment ----------------------
-- Invoice 1 --Paid By--> N Payment
CREATE TABLE Payment (
    Payment_ID     INT IDENTITY(1,1) PRIMARY KEY,
    Invoice_ID     INT NOT NULL,
    Payment_Date   DATETIME NOT NULL DEFAULT GETDATE(),
    Amount         DECIMAL(10,2) NOT NULL CHECK (Amount > 0),
    Payment_Method VARCHAR(20) NOT NULL
                   CHECK (Payment_Method IN ('Cash','Credit Card','Debit Card','Insurance','Online')),
    FOREIGN KEY (Invoice_ID) REFERENCES Invoice(Invoice_ID)
);
GO

-- ---------------------- Queue_Ticket ----------------------
-- Appointment 0..1 --Gets--> 1 Queue_Ticket
CREATE TABLE Queue_Ticket (
    Ticket_ID           INT IDENTITY(1,1) PRIMARY KEY,
    Appointment_ID      INT NOT NULL UNIQUE,
    Queue_Number        INT NOT NULL,
    Check_In_Time       DATETIME NOT NULL DEFAULT GETDATE(),
    Estimated_Wait_Time INT,                                 -- minutes
    Queue_Status        VARCHAR(20) NOT NULL DEFAULT 'Waiting'
                        CHECK (Queue_Status IN ('Waiting','Called','In Consultation','Done','Skipped')),
    FOREIGN KEY (Appointment_ID) REFERENCES Appointment(Appointment_ID) ON DELETE CASCADE
);
GO

-- ---------------------- Waitlist ----------------------
-- Patient 1 --Joins--> N Waitlist
-- Doctor  1 --Requested For--> N Waitlist
CREATE TABLE Waitlist (
    Waitlist_ID    INT IDENTITY(1,1) PRIMARY KEY,
    Patient_ID     INT NOT NULL,
    Doctor_ID      INT NOT NULL,
    Preferred_Date DATE NOT NULL,
    Request_Date   DATETIME NOT NULL DEFAULT GETDATE(),
    Status         VARCHAR(20) NOT NULL DEFAULT 'Waiting'
                   CHECK (Status IN ('Waiting','Notified','Booked','Expired')),
    FOREIGN KEY (Patient_ID) REFERENCES Patient(Patient_ID) ON DELETE CASCADE,
    FOREIGN KEY (Doctor_ID)  REFERENCES Doctor(Doctor_ID)  ON DELETE CASCADE
);
GO

-- ---------------------- Helpful indexes ----------------------
CREATE INDEX idx_appt_patient  ON Appointment(Patient_ID);
CREATE INDEX idx_appt_date     ON Appointment(Appointment_Date);
CREATE INDEX idx_payment_inv   ON Payment(Invoice_ID);
CREATE INDEX idx_waitlist_stat ON Waitlist(Status, Preferred_Date);
GO

-- ---------------------- Sample data (for testing) ----------------------
INSERT INTO Department (Department_Name, Description, Location)
VALUES ('Cardiology', 'Heart care', 'Floor 2'),
       ('Pediatrics', 'Children care', 'Floor 1');

INSERT INTO Doctor (Doctor_Name, Phone, Email, Experience, Consultation_Fee, Department_ID)
VALUES ('Dr. Ahmed Hassan', '01000000001', 'ahmed@clinic.com', 10, 300, 1),
       ('Dr. Mona Ali',     '01000000002', 'mona@clinic.com',   7, 250, 2);

INSERT INTO Patient (Patient_Name, Gender, Date_Of_Birth, Phone, Blood_Type)
VALUES ('Sara Mohamed', 'Female', '1995-05-10', '01100000001', 'A+');

INSERT INTO Appointment (Patient_ID, Doctor_ID, Appointment_Date, Appointment_Time)
VALUES (1, 1, '2026-12-01', '10:00:00');
GO

-- quick check
SELECT * FROM Appointment;
GO
