from services.db_helpers import fetch_all


def get_appointment_details():
    return fetch_all("SELECT * FROM dbo.vw_Appointment_Details")


def get_visit_details():
    return fetch_all("SELECT * FROM dbo.vw_Visit_Details")


def get_prescription_details():
    return fetch_all("SELECT * FROM dbo.vw_Prescription_Details")


def get_invoice_summary():
    return fetch_all("SELECT * FROM dbo.vw_Invoice_Summary")


def get_queue_today():
    return fetch_all("SELECT * FROM dbo.vw_Queue_Today")