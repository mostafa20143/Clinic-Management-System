from services.db_helpers import fetch_all, execute_write


def get_payments():
    return fetch_all("""
        SELECT Payment_ID, Invoice_ID, Payment_Date, Amount, Payment_Method
        FROM dbo.Payment ORDER BY Payment_ID
    """)


def add_payment(record):
    execute_write(
        """
        INSERT INTO dbo.Payment (Invoice_ID, Payment_Date, Amount, Payment_Method)
        VALUES (?, COALESCE(?, GETDATE()), ?, ?)
        """,
        record["Invoice_ID"], record.get("Payment_Date") or None,
        record["Amount"], record["Payment_Method"],
    )


def update_payment(record):
    count = execute_write(
        """
        UPDATE dbo.Payment
        SET Invoice_ID = ?, Payment_Date = ?, Amount = ?, Payment_Method = ?
        WHERE Payment_ID = ?
        """,
        record["Invoice_ID"], record["Payment_Date"],
        record["Amount"], record["Payment_Method"], record["Payment_ID"],
    )
    if count == 0:
        raise ValueError("Payment was not found")


def delete_payment(record_id):
    if execute_write(
        "DELETE FROM dbo.Payment WHERE Payment_ID = ?", record_id
    ) == 0:
        raise ValueError("Payment was not found")