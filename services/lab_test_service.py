from services.db_helpers import fetch_all, execute_write


def get_lab_tests():
    return fetch_all("""
        SELECT Test_ID, Test_Name, Test_Type, Test_Cost
        FROM dbo.Lab_Test ORDER BY Test_ID
    """)


def add_lab_test(record):
    execute_write(
        """
        INSERT INTO dbo.Lab_Test (Test_Name, Test_Type, Test_Cost)
        VALUES (?, ?, ?)
        """,
        record["Test_Name"], record.get("Test_Type") or None,
        record["Test_Cost"],
    )


def update_lab_test(record):
    count = execute_write(
        """
        UPDATE dbo.Lab_Test
        SET Test_Name = ?, Test_Type = ?, Test_Cost = ?
        WHERE Test_ID = ?
        """,
        record["Test_Name"], record.get("Test_Type") or None,
        record["Test_Cost"], record["Test_ID"],
    )
    if count == 0:
        raise ValueError("Lab test was not found")


def delete_lab_test(record_id):
    if execute_write(
        "DELETE FROM dbo.Lab_Test WHERE Test_ID = ?", record_id
    ) == 0:
        raise ValueError("Lab test was not found")