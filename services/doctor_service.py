from database.connection import get_connection


def _get_department_id(cursor, department_name):
    cursor.execute(
        """
        SELECT Department_ID
        FROM dbo.Department
        WHERE Department_Name = ?
        """,
        department_name,
    )
    row = cursor.fetchone()

    if row is None:
        raise ValueError(f"Department '{department_name}' was not found")

    return row[0]


#==============================================================================#

def get_doctors():
    connection = get_connection()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT d.Doctor_ID, d.Doctor_Name, d.Phone, d.Email,
                   d.Experience, d.Consultation_Fee,
                   dep.Department_Name AS Department
            FROM dbo.Doctor AS d
            LEFT JOIN dbo.Department AS dep
                ON dep.Department_ID = d.Department_ID
            ORDER BY d.Doctor_ID
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_doctor(doctor):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        department_id = _get_department_id(cursor, doctor["Department"])

        cursor.execute(
            """
            INSERT INTO dbo.Doctor
                (Doctor_Name, Phone, Email, Experience,
                 Consultation_Fee, Department_ID)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            doctor["Doctor_Name"],
            doctor["Phone"],
            doctor.get("Email") or None,
            doctor.get("Experience") or None,
            doctor.get("Consultation_Fee") or 0,
            department_id,
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_doctor(doctor):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        department_id = _get_department_id(cursor, doctor["Department"])

        cursor.execute(
            """
            UPDATE dbo.Doctor
            SET Doctor_Name = ?, Phone = ?, Email = ?, Experience = ?,
                Consultation_Fee = ?, Department_ID = ?
            WHERE Doctor_ID = ?
            """,
            doctor["Doctor_Name"],
            doctor["Phone"],
            doctor.get("Email") or None,
            doctor.get("Experience") or None,
            doctor.get("Consultation_Fee") or 0,
            department_id,
            doctor["Doctor_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Doctor was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_doctor(doctor_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Doctor WHERE Doctor_ID = ?",
            doctor_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Doctor was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()