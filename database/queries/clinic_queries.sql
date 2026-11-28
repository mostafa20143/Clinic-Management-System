-- =====================================================
-- Clinic DB - Demo Queries
-- Run AFTER clinic_db_sqlserver.sql and clinic_db_extras.sql
-- Highlight one query at a time and press Execute (F5)
-- =====================================================
USE clinic_db;
GO

-- 1) All appointments with patient, doctor and department names
SELECT * FROM vw_Appointment_Details ORDER BY Appointment_Date, Appointment_Time;

-- 2) Number of doctors and average consultation fee per department
SELECT dep.Department_Name,
       COUNT(d.Doctor_ID)          AS Doctors_Count,
       AVG(d.Consultation_Fee)     AS Avg_Fee
FROM Department dep
LEFT JOIN Doctor d ON d.Department_ID = dep.Department_ID
GROUP BY dep.Department_Name;

-- 3) Full prescription details for each patient
SELECT * FROM vw_Prescription_Details ORDER BY Patient_Name;

-- 4) Invoices that still have a balance (Unpaid / Partially Paid)
SELECT Invoice_ID, Patient_Name, Final_Amount, Paid_Amount, Remaining_Amount, Payment_Status
FROM vw_Invoice_Summary
WHERE Remaining_Amount > 0;

-- 5) Revenue per doctor (from paid amounts)
SELECT d.Doctor_Name, SUM(pay.Amount) AS Total_Collected
FROM Payment pay
JOIN Invoice i       ON i.Invoice_ID      = pay.Invoice_ID
JOIN Medical_Visit v ON v.Visit_ID        = i.Visit_ID
JOIN Appointment a   ON a.Appointment_ID  = v.Appointment_ID
JOIN Doctor d        ON d.Doctor_ID       = a.Doctor_ID
GROUP BY d.Doctor_Name
ORDER BY Total_Collected DESC;

-- 6) Most prescribed medicines
SELECT m.Medicine_Name, COUNT(*) AS Times_Prescribed
FROM Prescription_Item pi
JOIN Medicine m ON m.Medicine_ID = pi.Medicine_ID
GROUP BY m.Medicine_Name
ORDER BY Times_Prescribed DESC;

-- 7) Patients who never had a medical visit
SELECT p.Patient_ID, p.Patient_Name
FROM Patient p
WHERE NOT EXISTS (
    SELECT 1
    FROM Appointment a
    JOIN Medical_Visit v ON v.Appointment_ID = a.Appointment_ID
    WHERE a.Patient_ID = p.Patient_ID
);

-- 8) Lab orders that are not completed yet
SELECT lo.Lab_Order_ID, p.Patient_Name, t.Test_Name, lo.Order_Date, lo.Status
FROM Lab_Order lo
JOIN Lab_Test t      ON t.Test_ID        = lo.Test_ID
JOIN Medical_Visit v ON v.Visit_ID       = lo.Visit_ID
JOIN Appointment a   ON a.Appointment_ID = v.Appointment_ID
JOIN Patient p       ON p.Patient_ID     = a.Patient_ID
WHERE lo.Status <> 'Completed';

-- 9) Upcoming appointments and the waiting list
SELECT * FROM vw_Appointment_Details WHERE Status = 'Scheduled';

SELECT w.Waitlist_ID, p.Patient_Name, d.Doctor_Name, w.Preferred_Date, w.Status
FROM Waitlist w
JOIN Patient p ON p.Patient_ID = w.Patient_ID
JOIN Doctor  d ON d.Doctor_ID  = w.Doctor_ID;

-- 10) Patient age and number of visits
SELECT p.Patient_Name,
       DATEDIFF(YEAR, p.Date_Of_Birth, GETDATE()) AS Age,
       COUNT(v.Visit_ID)                          AS Visits_Count
FROM Patient p
LEFT JOIN Appointment a   ON a.Patient_ID     = p.Patient_ID
LEFT JOIN Medical_Visit v ON v.Appointment_ID = a.Appointment_ID
GROUP BY p.Patient_Name, p.Date_Of_Birth;

-- =====================================================
-- Test the stored procedures (examples)
-- =====================================================

-- Book a new appointment
EXEC sp_BookAppointment @Patient_ID = 3, @Doctor_ID = 2, @Date = '2026-12-10', @Time = '11:00';

-- Check the patient in (use the Appointment_ID returned above, or an existing Scheduled one)
EXEC sp_CheckIn @Appointment_ID = 7;

-- Pay the remaining amount of invoice 3 (Final 450, paid 200 => remaining 250)
EXEC sp_AddPayment @Invoice_ID = 3, @Amount = 250, @Payment_Method = 'Cash';

-- Cancel an appointment
EXEC sp_CancelAppointment @Appointment_ID = 1;
