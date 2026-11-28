from database.connection import get_connection


def get_prescriptions():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Prescription_ID, Visit_ID, Prescription_Date
            FROM dbo.Prescription
            ORDER BY Prescription_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_prescription(prescription):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        if prescription.get("Prescription_Date"):
            cursor.execute(
                """
                INSERT INTO dbo.Prescription (Visit_ID, Prescription_Date)
                VALUES (?, ?)
                """,
                prescription["Visit_ID"],
                prescription["Prescription_Date"],
            )
        else:
            cursor.execute(
                "INSERT INTO dbo.Prescription (Visit_ID) VALUES (?)",
                prescription["Visit_ID"],
            )

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_prescription(prescription):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Prescription
            SET Visit_ID = ?,
                Prescription_Date = COALESCE(?, Prescription_Date)
            WHERE Prescription_ID = ?
            """,
            prescription["Visit_ID"],
            prescription.get("Prescription_Date") or None,
            prescription["Prescription_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Prescription was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_prescription(prescription_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Prescription WHERE Prescription_ID = ?",
            prescription_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Prescription was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()