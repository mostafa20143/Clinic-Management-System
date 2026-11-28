from database.connection import get_connection



def get_medical_visits():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Visit_ID, Appointment_ID, Visit_Date, Symptoms,
                   Diagnosis, Doctor_Notes, Follow_Up_Date
            FROM dbo.Medical_Visit
            ORDER BY Visit_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_medical_visit(visit):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Medical_Visit
                (Appointment_ID, Visit_Date, Symptoms, Diagnosis,
                 Doctor_Notes, Follow_Up_Date)
            VALUES (?, COALESCE(?, GETDATE()), ?, ?, ?, ?)
            """,
            visit["Appointment_ID"],
            visit.get("Visit_Date") or None,
            visit.get("Symptoms") or None,
            visit.get("Diagnosis") or None,
            visit.get("Doctor_Notes") or None,
            visit.get("Follow_Up_Date") or None,
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_medical_visit(visit):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Medical_Visit
            SET Appointment_ID = ?, Visit_Date = ?, Symptoms = ?,
                Diagnosis = ?, Doctor_Notes = ?, Follow_Up_Date = ?
            WHERE Visit_ID = ?
            """,
            visit["Appointment_ID"],
            visit.get("Visit_Date") or None,
            visit.get("Symptoms") or None,
            visit.get("Diagnosis") or None,
            visit.get("Doctor_Notes") or None,
            visit.get("Follow_Up_Date") or None,
            visit["Visit_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical visit was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_medical_visit(visit_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Medical_Visit WHERE Visit_ID = ?",
            visit_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical visit was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()