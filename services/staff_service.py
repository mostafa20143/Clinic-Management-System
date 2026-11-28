from database.connection import get_connection




def get_staff():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Staff_ID, Staff_Name, Job_Title, Phone, Salary, Department_ID
            FROM dbo.Staff
            ORDER BY Staff_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_staff(staff):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Staff
                (Staff_Name, Job_Title, Phone, Salary, Department_ID)
            VALUES (?, ?, ?, ?, ?)
            """,
            staff["Staff_Name"],
            staff.get("Job_Title") or None,
            staff.get("Phone") or None,
            staff.get("Salary") or None,
            staff["Department_ID"],
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_staff(staff):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Staff
            SET Staff_Name = ?, Job_Title = ?, Phone = ?,
                Salary = ?, Department_ID = ?
            WHERE Staff_ID = ?
            """,
            staff["Staff_Name"],
            staff.get("Job_Title") or None,
            staff.get("Phone") or None,
            staff.get("Salary") or None,
            staff["Department_ID"],
            staff["Staff_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Staff member was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_staff(staff_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Staff WHERE Staff_ID = ?",
            staff_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Staff member was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()