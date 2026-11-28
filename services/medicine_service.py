from database.connection import get_connection



def get_medicines():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Medicine_ID, Medicine_Name, Manufacturer, Description
            FROM dbo.Medicine
            ORDER BY Medicine_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_medicine(medicine):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Medicine (Medicine_Name, Manufacturer, Description)
            VALUES (?, ?, ?)
            """,
            medicine["Medicine_Name"],
            medicine.get("Manufacturer") or None,
            medicine.get("Description") or None,
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_medicine(medicine):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Medicine
            SET Medicine_Name = ?, Manufacturer = ?, Description = ?
            WHERE Medicine_ID = ?
            """,
            medicine["Medicine_Name"],
            medicine.get("Manufacturer") or None,
            medicine.get("Description") or None,
            medicine["Medicine_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Medicine was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_medicine(medicine_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Medicine WHERE Medicine_ID = ?",
            medicine_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Medicine was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()