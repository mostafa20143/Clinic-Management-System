from services.db_helpers import fetch_all, execute_write


def get_queue_tickets():
    return fetch_all("""
        SELECT Ticket_ID, Appointment_ID, Queue_Number,
               Estimated_Wait_Time, Queue_Status
        FROM dbo.Queue_Ticket ORDER BY Queue_Number
    """)


def add_queue_ticket(record):
    execute_write(
        """
        INSERT INTO dbo.Queue_Ticket
            (Appointment_ID, Queue_Number, Estimated_Wait_Time, Queue_Status)
        VALUES (?, ?, ?, ?)
        """,
        record["Appointment_ID"], record["Queue_Number"],
        record.get("Estimated_Wait_Time") or None,
        record.get("Queue_Status") or "Waiting",
    )


def update_queue_ticket(record):
    count = execute_write(
        """
        UPDATE dbo.Queue_Ticket
        SET Appointment_ID = ?, Queue_Number = ?,
            Estimated_Wait_Time = ?, Queue_Status = ?
        WHERE Ticket_ID = ?
        """,
        record["Appointment_ID"], record["Queue_Number"],
        record.get("Estimated_Wait_Time") or None,
        record["Queue_Status"], record["Ticket_ID"],
    )
    if count == 0:
        raise ValueError("Queue ticket was not found")


def delete_queue_ticket(record_id):
    if execute_write(
        "DELETE FROM dbo.Queue_Ticket WHERE Ticket_ID = ?", record_id
    ) == 0:
        raise ValueError("Queue ticket was not found")