from database.connection import get_connection



def get_medical_history():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT History_ID, Patient_ID, Medical_Condition, Allergies,
                   Previous_Surgeries, Chronic_Diseases
            FROM dbo.Medical_History
            ORDER BY History_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_medical_history(history):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Medical_History
                (Patient_ID, Medical_Condition, Allergies,
                 Previous_Surgeries, Chronic_Diseases)
            VALUES (?, ?, ?, ?, ?)
            """,
            history["Patient_ID"],
            history.get("Medical_Condition") or None,
            history.get("Allergies") or None,
            history.get("Previous_Surgeries") or None,
            history.get("Chronic_Diseases") or None,
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_medical_history(history):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Medical_History
            SET Patient_ID = ?, Medical_Condition = ?, Allergies = ?,
                Previous_Surgeries = ?, Chronic_Diseases = ?
            WHERE History_ID = ?
            """,
            history["Patient_ID"],
            history.get("Medical_Condition") or None,
            history.get("Allergies") or None,
            history.get("Previous_Surgeries") or None,
            history.get("Chronic_Diseases") or None,
            history["History_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical history record was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_medical_history(history_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Medical_History WHERE History_ID = ?",
            history_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical history record was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()