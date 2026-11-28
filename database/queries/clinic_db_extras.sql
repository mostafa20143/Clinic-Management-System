-- =====================================================
-- Clinic DB - Extras (run AFTER clinic_db_sqlserver.sql)
--   1) More sample data
--   2) Views        (for the GUI to read from)
--   3) Procedures   (for the GUI to call)
-- =====================================================
USE clinic_db;
GO

-- =====================================================
-- 1) SAMPLE DATA
-- (the main script already inserted: 2 departments,
--  2 doctors, 1 patient, 1 appointment)
-- =====================================================

INSERT INTO Department (Department_Name, Description, Location) VALUES
('Dermatology', 'Skin care',            'Floor 3'),
('Orthopedics', 'Bones and joints',     'Floor 3'),
('Dentistry',   'Teeth and gums',       'Ground Floor');

INSERT INTO Doctor (Doctor_Name, Phone, Email, Experience, Consultation_Fee, Department_ID) VALUES
('Dr. Khaled Samir', '01000000003', 'khaled@clinic.com', 12, 350, 3),
('Dr. Heba Nabil',   '01000000004', 'heba@clinic.com',    9, 400, 4),
('Dr. Omar Fathy',   '01000000005', 'omar@clinic.com',    5, 200, 5);

INSERT INTO Staff (Staff_Name, Job_Title, Phone, Salary, Department_ID) VALUES
('Mariam Adel',   'Receptionist',   '01200000001', 6000,  1),
('Hossam Mostafa','Nurse',          '01200000002', 8000,  2),
('Dina Fouad',    'Lab Technician', '01200000003', 9000,  1),
('Tarek Zaki',    'Accountant',     '01200000004', 10000, 3),
('Salma Gamal',   'Pharmacist',     '01200000005', 9500,  4);

INSERT INTO Patient (Patient_Name, Gender, Date_Of_Birth, Phone, Email, Address, Blood_Type, Emergency_Phone) VALUES
('Omar Khaled',    'Male',   '1980-03-15', '01100000002', 'omar.k@mail.com',  'Giza',        'A-',  '01500000002'),
('Youssef Ali',    'Male',   '2018-07-22', '01100000003', NULL,               'Dokki',       'O+',  '01500000003'),
('Nour Ibrahim',   'Female', '2001-11-02', '01100000004', 'nour.i@mail.com',  'Haram',       'B+',  '01500000004'),
('Mahmoud Saeed',  'Male',   '1972-09-30', '01100000005', NULL,               '6th October', 'AB+', '01500000005'),
('Laila Hassan',   'Female', '1988-01-18', '01100000006', 'laila.h@mail.com', 'Maadi',       'O-',  '01500000006');

INSERT INTO Medical_History (Patient_ID, Medical_Condition, Allergies, Previous_Surgeries, Chronic_Diseases) VALUES
(1, 'Healthy',               'None',       'None',         'None'),
(2, 'Hypertension',          'Penicillin', 'Appendectomy', 'High blood pressure'),
(3, 'Frequent colds',        'Dust',       'None',         'Asthma'),
(4, 'Eczema',                'Pollen',     'None',         'None'),
(5, 'Diabetes type 2',       'None',       'Knee surgery', 'Diabetes');

INSERT INTO Medicine (Medicine_Name, Manufacturer, Description) VALUES
('Paracetamol 500mg',      'PharmaCo',  'Pain and fever relief'),
('Amoxicillin 500mg',      'MediLife',  'Antibiotic'),
('Bisoprolol 5mg',         'CardioPharm','Blood pressure control'),
('Ibuprofen 400mg',        'PharmaCo',  'Anti-inflammatory'),
('Cetirizine 10mg',        'AllerCare', 'Antihistamine'),
('Omeprazole 20mg',        'GastroMed', 'Stomach acid reducer');

INSERT INTO Medical_Service (Service_Name, Description, Service_Cost) VALUES
('ECG',             'Heart electrical activity test', 150),
('Ultrasound',      'Ultrasound imaging',             300),
('X-Ray',           'Radiography',                    200),
('Dental Cleaning', 'Scaling and polishing',          250),
('Wound Dressing',  'Cleaning and dressing a wound',   80);

INSERT INTO Lab_Test (Test_Name, Test_Type, Test_Cost) VALUES
('CBC',             'Blood', 100),
('Fasting Sugar',   'Blood',  60),
('Lipid Profile',   'Blood', 180),
('Urine Analysis',  'Urine',  50),
('Vitamin D',       'Blood', 250);

-- Appointments (ID 1 already exists)
INSERT INTO Appointment (Patient_ID, Doctor_ID, Appointment_Date, Appointment_Time, Status) VALUES
(2, 1, '2026-11-20', '09:00', 'Completed'),   -- 2
(3, 2, '2026-11-20', '10:00', 'Completed'),   -- 3
(4, 3, '2026-11-21', '11:00', 'Completed'),   -- 4
(5, 4, '2026-11-22', '12:00', 'Completed'),   -- 5
(1, 5, '2026-11-23', '13:00', 'Completed'),   -- 6
(6, 1, '2026-11-25', '09:30', 'Scheduled'),   -- 7
(2, 2, '2026-11-26', '10:30', 'Cancelled');   -- 8

-- Visits (one per completed appointment 2..6  =>  Visit_ID 1..5)
INSERT INTO Medical_Visit (Appointment_ID, Visit_Date, Symptoms, Diagnosis, Doctor_Notes, Follow_Up_Date) VALUES
(2, '2026-11-20 09:10', 'Chest pain, headache',   'Hypertension',        'Reduce salt, monitor pressure daily', '2026-12-20'),
(3, '2026-11-20 10:10', 'Fever and cough',        'Viral infection',     'Rest and fluids',                     NULL),
(4, '2026-11-21 11:10', 'Skin rash and itching',  'Allergic dermatitis', 'Avoid known allergens',               '2026-12-05'),
(5, '2026-11-22 12:10', 'Knee pain',              'Mild sprain',         'Rest and cold compress',              '2026-12-06'),
(6, '2026-11-23 13:10', 'Toothache',              'Dental cavity',       'Filling done, avoid sweets',          NULL);

INSERT INTO Prescription (Visit_ID, Prescription_Date) VALUES
(1,'2026-11-20'),(2,'2026-11-20'),(3,'2026-11-21'),(4,'2026-11-22'),(5,'2026-11-23');

INSERT INTO Prescription_Item (Prescription_ID, Medicine_ID, Dosage, Frequency, Duration) VALUES
(1, 3, '5 mg',   'Once daily',       '30 days'),
(2, 1, '500 mg', 'Every 8 hours',    '3 days'),
(3, 5, '10 mg',  'Once daily',       '7 days'),
(4, 4, '400 mg', 'Twice daily',      '5 days'),
(4, 6, '20 mg',  'Once daily',       '5 days'),
(5, 1, '500 mg', 'When needed',      '3 days');

INSERT INTO Visit_Service (Visit_ID, Service_ID, Quantity) VALUES
(1, 1, 1),   -- ECG
(4, 3, 1),   -- X-Ray
(5, 4, 1);   -- Dental cleaning

INSERT INTO Lab_Order (Visit_ID, Test_ID, Order_Date, Result, Status) VALUES
(1, 1, '2026-11-20', 'Normal',           'Completed'),
(2, 1, '2026-11-20', 'High WBC count',   'Completed'),
(2, 4, '2026-11-20', 'Normal',           'Completed'),
(3, 1, '2026-11-21', NULL,               'In Progress');

INSERT INTO Invoice (Visit_ID, Invoice_Date, Total_Amount, Discount, Payment_Status) VALUES
(1, '2026-11-20', 550,  0,   'Paid'),
(2, '2026-11-20', 400,  50,  'Paid'),
(3, '2026-11-21', 450,  0,   'Partially Paid'),
(4, '2026-11-22', 600,  100, 'Unpaid'),
(5, '2026-11-23', 450,  0,   'Paid');

INSERT INTO Payment (Invoice_ID, Payment_Date, Amount, Payment_Method) VALUES
(1, '2026-11-20 09:45', 550, 'Cash'),
(2, '2026-11-20 10:40', 350, 'Credit Card'),
(3, '2026-11-21 11:45', 200, 'Cash'),
(5, '2026-11-23 13:50', 450, 'Online');

INSERT INTO Queue_Ticket (Appointment_ID, Queue_Number, Check_In_Time, Estimated_Wait_Time, Queue_Status) VALUES
(2, 1, '2026-11-20 08:50', 0,  'Done'),
(3, 1, '2026-11-20 09:45', 0,  'Done'),
(4, 1, '2026-11-21 10:40', 0,  'Done'),
(5, 1, '2026-11-22 11:50', 0,  'Done'),
(6, 1, '2026-11-23 12:55', 0,  'Done');

INSERT INTO Waitlist (Patient_ID, Doctor_ID, Preferred_Date, Status) VALUES
(6, 2, '2026-11-27', 'Waiting'),
(4, 1, '2026-11-28', 'Waiting'),
(5, 5, '2026-11-29', 'Notified');
GO

-- =====================================================
-- 2) VIEWS  (the GUI can SELECT from these directly)
-- =====================================================

CREATE VIEW vw_Appointment_Details AS
SELECT  a.Appointment_ID,
        p.Patient_ID,   p.Patient_Name,
        d.Doctor_ID,    d.Doctor_Name,
        dep.Department_Name,
        a.Appointment_Date, a.Appointment_Time, a.Status
FROM Appointment a
JOIN Patient     p   ON p.Patient_ID    = a.Patient_ID
JOIN Doctor      d   ON d.Doctor_ID     = a.Doctor_ID
JOIN Department dep  ON dep.Department_ID = d.Department_ID;
GO

CREATE VIEW vw_Visit_Details AS
SELECT  v.Visit_ID, v.Visit_Date,
        p.Patient_Name, d.Doctor_Name,
        v.Symptoms, v.Diagnosis, v.Doctor_Notes, v.Follow_Up_Date
FROM Medical_Visit v
JOIN Appointment a ON a.Appointment_ID = v.Appointment_ID
JOIN Patient     p ON p.Patient_ID     = a.Patient_ID
JOIN Doctor      d ON d.Doctor_ID      = a.Doctor_ID;
GO

CREATE VIEW vw_Prescription_Details AS
SELECT  pr.Prescription_ID, pr.Prescription_Date,
        p.Patient_Name, d.Doctor_Name,
        m.Medicine_Name, pi.Dosage, pi.Frequency, pi.Duration
FROM Prescription pr
JOIN Medical_Visit v         ON v.Visit_ID        = pr.Visit_ID
JOIN Appointment   a         ON a.Appointment_ID  = v.Appointment_ID
JOIN Patient       p         ON p.Patient_ID      = a.Patient_ID
JOIN Doctor        d         ON d.Doctor_ID       = a.Doctor_ID
JOIN Prescription_Item pi    ON pi.Prescription_ID = pr.Prescription_ID
JOIN Medicine      m         ON m.Medicine_ID     = pi.Medicine_ID;
GO

CREATE VIEW vw_Invoice_Summary AS
SELECT  i.Invoice_ID, i.Invoice_Date,
        p.Patient_Name, d.Doctor_Name,
        i.Total_Amount, i.Discount, i.Final_Amount,
        ISNULL(SUM(pay.Amount), 0)                 AS Paid_Amount,
        i.Final_Amount - ISNULL(SUM(pay.Amount),0) AS Remaining_Amount,
        i.Payment_Status
FROM Invoice i
JOIN Medical_Visit v ON v.Visit_ID       = i.Visit_ID
JOIN Appointment   a ON a.Appointment_ID = v.Appointment_ID
JOIN Patient       p ON p.Patient_ID     = a.Patient_ID
JOIN Doctor        d ON d.Doctor_ID      = a.Doctor_ID
LEFT JOIN Payment pay ON pay.Invoice_ID  = i.Invoice_ID
GROUP BY i.Invoice_ID, i.Invoice_Date, p.Patient_Name, d.Doctor_Name,
         i.Total_Amount, i.Discount, i.Final_Amount, i.Payment_Status;
GO

CREATE VIEW vw_Queue_Today AS
SELECT  q.Ticket_ID, q.Queue_Number, q.Queue_Status,
        q.Check_In_Time, q.Estimated_Wait_Time,
        p.Patient_Name, d.Doctor_Name
FROM Queue_Ticket q
JOIN Appointment a ON a.Appointment_ID = q.Appointment_ID
JOIN Patient     p ON p.Patient_ID     = a.Patient_ID
JOIN Doctor      d ON d.Doctor_ID      = a.Doctor_ID
WHERE a.Appointment_Date = CAST(GETDATE() AS DATE);
GO

-- =====================================================
-- 3) STORED PROCEDURES  (the GUI calls these)
-- =====================================================

-- Book a new appointment
CREATE PROCEDURE sp_BookAppointment
    @Patient_ID INT,
    @Doctor_ID  INT,
    @Date       DATE,
    @Time       TIME
AS
BEGIN
    SET NOCOUNT ON;

    IF @Date < CAST(GETDATE() AS DATE)
    BEGIN
        RAISERROR('Appointment date cannot be in the past.', 16, 1);
        RETURN;
    END

    IF EXISTS (SELECT 1 FROM Appointment
               WHERE Doctor_ID = @Doctor_ID
                 AND Appointment_Date = @Date
                 AND Appointment_Time = @Time)
    BEGIN
        RAISERROR('This doctor already has an appointment at this time.', 16, 1);
        RETURN;
    END

    INSERT INTO Appointment (Patient_ID, Doctor_ID, Appointment_Date, Appointment_Time)
    VALUES (@Patient_ID, @Doctor_ID, @Date, @Time);

    SELECT SCOPE_IDENTITY() AS New_Appointment_ID;
END
GO

-- Cancel a scheduled appointment
CREATE PROCEDURE sp_CancelAppointment
    @Appointment_ID INT
AS
BEGIN
    SET NOCOUNT ON;

    UPDATE Appointment
    SET Status = 'Cancelled'
    WHERE Appointment_ID = @Appointment_ID
      AND Status = 'Scheduled';

    IF @@ROWCOUNT = 0
        RAISERROR('Appointment not found or it is not in Scheduled status.', 16, 1);
END
GO

-- Patient arrives: create a queue ticket
CREATE PROCEDURE sp_CheckIn
    @Appointment_ID INT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @Doctor_ID INT, @Date DATE, @Number INT;

    SELECT @Doctor_ID = Doctor_ID, @Date = Appointment_Date
    FROM Appointment
    WHERE Appointment_ID = @Appointment_ID AND Status = 'Scheduled';

    IF @Doctor_ID IS NULL
    BEGIN
        RAISERROR('Appointment not found or it is not in Scheduled status.', 16, 1);
        RETURN;
    END

    IF EXISTS (SELECT 1 FROM Queue_Ticket WHERE Appointment_ID = @Appointment_ID)
    BEGIN
        RAISERROR('Patient already checked in.', 16, 1);
        RETURN;
    END

    -- next number for this doctor on this day
    SELECT @Number = ISNULL(MAX(q.Queue_Number), 0) + 1
    FROM Queue_Ticket q
    JOIN Appointment a ON a.Appointment_ID = q.Appointment_ID
    WHERE a.Doctor_ID = @Doctor_ID AND a.Appointment_Date = @Date;

    INSERT INTO Queue_Ticket (Appointment_ID, Queue_Number, Estimated_Wait_Time)
    VALUES (@Appointment_ID, @Number, (@Number - 1) * 15);   -- 15 min per patient

    SELECT @Number AS Queue_Number, (@Number - 1) * 15 AS Estimated_Wait_Minutes;
END
GO

-- Record a payment and update the invoice status automatically
CREATE PROCEDURE sp_AddPayment
    @Invoice_ID     INT,
    @Amount         DECIMAL(10,2),
    @Payment_Method VARCHAR(20)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @Final DECIMAL(10,2), @Paid DECIMAL(10,2);

    SELECT @Final = Final_Amount FROM Invoice WHERE Invoice_ID = @Invoice_ID;

    IF @Final IS NULL
    BEGIN
        RAISERROR('Invoice not found.', 16, 1);
        RETURN;
    END

    SELECT @Paid = ISNULL(SUM(Amount), 0) FROM Payment WHERE Invoice_ID = @Invoice_ID;

    IF @Paid + @Amount > @Final
    BEGIN
        RAISERROR('Payment exceeds the remaining invoice amount.', 16, 1);
        RETURN;
    END

    INSERT INTO Payment (Invoice_ID, Amount, Payment_Method)
    VALUES (@Invoice_ID, @Amount, @Payment_Method);

    UPDATE Invoice
    SET Payment_Status = CASE WHEN @Paid + @Amount = @Final THEN 'Paid'
                              ELSE 'Partially Paid' END
    WHERE Invoice_ID = @Invoice_ID;

    SELECT @Final - (@Paid + @Amount) AS Remaining_Amount;
END
GO

-- Quick check
SELECT 'Patients' AS TableName, COUNT(*) AS Rows_Count FROM Patient
UNION ALL SELECT 'Doctors',      COUNT(*) FROM Doctor
UNION ALL SELECT 'Appointments', COUNT(*) FROM Appointment
UNION ALL SELECT 'Invoices',     COUNT(*) FROM Invoice
UNION ALL SELECT 'Payments',     COUNT(*) FROM Payment;
GO
