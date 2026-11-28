from database.connection import get_connection



def get_departments():
    connection = get_connection()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Department_ID, Department_Name
            FROM dbo.Department
            ORDER BY Department_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_department(department):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Department (Department_Name)
            VALUES (?)
            """,
            department["Department_Name"],
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_department(department):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Department
            SET Department_Name = ?
            WHERE Department_ID = ?
            """,
            department["Department_Name"],
            department["Department_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Department was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_department(department_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Department WHERE Department_ID = ?",
            department_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Department was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()