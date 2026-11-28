from database.connection import get_connection



def get_medical_services():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Service_ID, Service_Name, Description, Service_Cost
            FROM dbo.Medical_Service
            ORDER BY Service_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_medical_service(service):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Medical_Service
                (Service_Name, Description, Service_Cost)
            VALUES (?, ?, ?)
            """,
            service["Service_Name"],
            service.get("Description") or None,
            service["Service_Cost"],
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_medical_service(service):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Medical_Service
            SET Service_Name = ?, Description = ?, Service_Cost = ?
            WHERE Service_ID = ?
            """,
            service["Service_Name"],
            service.get("Description") or None,
            service["Service_Cost"],
            service["Service_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical service was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_medical_service(service_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Medical_Service WHERE Service_ID = ?",
            service_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Medical service was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()