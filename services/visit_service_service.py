from services.db_helpers import fetch_all, execute_write


def get_visit_services():
    return fetch_all("""
        SELECT Visit_Service_ID, Visit_ID, Service_ID, Quantity
        FROM dbo.Visit_Service ORDER BY Visit_Service_ID
    """)


def add_visit_service(record):
    execute_write(
        """
        INSERT INTO dbo.Visit_Service (Visit_ID, Service_ID, Quantity)
        VALUES (?, ?, ?)
        """,
        record["Visit_ID"], record["Service_ID"],
        record.get("Quantity") or 1,
    )


def update_visit_service(record):
    count = execute_write(
        """
        UPDATE dbo.Visit_Service
        SET Visit_ID = ?, Service_ID = ?, Quantity = ?
        WHERE Visit_Service_ID = ?
        """,
        record["Visit_ID"], record["Service_ID"],
        record["Quantity"], record["Visit_Service_ID"],
    )
    if count == 0:
        raise ValueError("Visit service was not found")


def delete_visit_service(record_id):
    if execute_write(
        "DELETE FROM dbo.Visit_Service WHERE Visit_Service_ID = ?",
        record_id,
    ) == 0:
        raise ValueError("Visit service was not found")