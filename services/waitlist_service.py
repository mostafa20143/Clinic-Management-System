from services.db_helpers import fetch_all, execute_write


def get_waitlist():
    return fetch_all("""
        SELECT Waitlist_ID, Patient_ID, Doctor_ID,
               Preferred_Date, Status
        FROM dbo.Waitlist ORDER BY Waitlist_ID
    """)


def add_waitlist(record):
    execute_write(
        """
        INSERT INTO dbo.Waitlist (Patient_ID, Doctor_ID, Preferred_Date, Status)
        VALUES (?, ?, ?, ?)
        """,
        record["Patient_ID"], record["Doctor_ID"],
        record["Preferred_Date"], record.get("Status") or "Waiting",
    )


def update_waitlist(record):
    count = execute_write(
        """
        UPDATE dbo.Waitlist
        SET Patient_ID = ?, Doctor_ID = ?, Preferred_Date = ?, Status = ?
        WHERE Waitlist_ID = ?
        """,
        record["Patient_ID"], record["Doctor_ID"],
        record["Preferred_Date"], record["Status"], record["Waitlist_ID"],
    )
    if count == 0:
        raise ValueError("Waitlist record was not found")


def delete_waitlist(record_id):
    if execute_write(
        "DELETE FROM dbo.Waitlist WHERE Waitlist_ID = ?", record_id
    ) == 0:
        raise ValueError("Waitlist record was not found")