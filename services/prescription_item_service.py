from database.connection import get_connection



def get_prescription_items():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Prescription_Item_ID, Prescription_ID, Medicine_ID,
                   Dosage, Frequency, Duration
            FROM dbo.Prescription_Item
            ORDER BY Prescription_Item_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_prescription_item(item):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Prescription_Item
                (Prescription_ID, Medicine_ID, Dosage, Frequency, Duration)
            VALUES (?, ?, ?, ?, ?)
            """,
            item["Prescription_ID"],
            item["Medicine_ID"],
            item.get("Dosage") or None,
            item.get("Frequency") or None,
            item.get("Duration") or None,
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_prescription_item(item):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Prescription_Item
            SET Prescription_ID = ?, Medicine_ID = ?, Dosage = ?,
                Frequency = ?, Duration = ?
            WHERE Prescription_Item_ID = ?
            """,
            item["Prescription_ID"],
            item["Medicine_ID"],
            item.get("Dosage") or None,
            item.get("Frequency") or None,
            item.get("Duration") or None,
            item["Prescription_Item_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Prescription item was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_prescription_item(item_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            DELETE FROM dbo.Prescription_Item
            WHERE Prescription_Item_ID = ?
            """,
            item_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Prescription item was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()