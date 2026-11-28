from services.db_helpers import fetch_all, execute_write


def get_lab_orders():
    return fetch_all("""
        SELECT Lab_Order_ID, Visit_ID, Test_ID, Order_Date, Result, Status
        FROM dbo.Lab_Order ORDER BY Lab_Order_ID
    """)


def add_lab_order(record):
    execute_write(
        """
        INSERT INTO dbo.Lab_Order
            (Visit_ID, Test_ID, Order_Date, Result, Status)
        VALUES (?, ?, COALESCE(?, CAST(GETDATE() AS DATE)), ?, ?)
        """,
        record["Visit_ID"], record["Test_ID"],
        record.get("Order_Date") or None,
        record.get("Result") or None,
        record.get("Status") or "Ordered",
    )


def update_lab_order(record):
    count = execute_write(
        """
        UPDATE dbo.Lab_Order
        SET Visit_ID = ?, Test_ID = ?, Order_Date = ?, Result = ?, Status = ?
        WHERE Lab_Order_ID = ?
        """,
        record["Visit_ID"], record["Test_ID"], record["Order_Date"],
        record.get("Result") or None, record["Status"],
        record["Lab_Order_ID"],
    )
    if count == 0:
        raise ValueError("Lab order was not found")


def delete_lab_order(record_id):
    if execute_write(
        "DELETE FROM dbo.Lab_Order WHERE Lab_Order_ID = ?", record_id
    ) == 0:
        raise ValueError("Lab order was not found")