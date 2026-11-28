from services.db_helpers import fetch_all, execute_write


def get_invoices():
    return fetch_all("""
        SELECT Invoice_ID, Visit_ID, Invoice_Date, Total_Amount,
               Discount, Final_Amount, Payment_Status
        FROM dbo.Invoice ORDER BY Invoice_ID
    """)


def add_invoice(record):
    execute_write(
        """
        INSERT INTO dbo.Invoice
            (Visit_ID, Invoice_Date, Total_Amount, Discount, Payment_Status)
        VALUES (?, COALESCE(?, CAST(GETDATE() AS DATE)), ?, ?, ?)
        """,
        record["Visit_ID"], record.get("Invoice_Date") or None,
        record["Total_Amount"], record.get("Discount") or 0,
        record.get("Payment_Status") or "Unpaid",
    )


def update_invoice(record):
    count = execute_write(
        """
        UPDATE dbo.Invoice
        SET Visit_ID = ?, Invoice_Date = ?, Total_Amount = ?,
            Discount = ?, Payment_Status = ?
        WHERE Invoice_ID = ?
        """,
        record["Visit_ID"], record["Invoice_Date"],
        record["Total_Amount"], record.get("Discount") or 0,
        record["Payment_Status"], record["Invoice_ID"],
    )
    if count == 0:
        raise ValueError("Invoice was not found")


def delete_invoice(record_id):
    if execute_write(
        "DELETE FROM dbo.Invoice WHERE Invoice_ID = ?", record_id
    ) == 0:
        raise ValueError("Invoice was not found")