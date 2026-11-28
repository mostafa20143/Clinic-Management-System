from database.connection import get_connection


def get_patients():
    connection = get_connection()
    if connection is None:
        return []

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Patient_ID, Patient_Name, Date_Of_Birth, Gender,
                   Phone, Email, Address, Blood_Type, Emergency_Phone
            FROM dbo.Patient
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()

#===================================================#
def add_patient(patient):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("تعذر الاتصال بقاعدة البيانات")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Patient
                (Patient_Name, Date_Of_Birth, Gender, Phone, Email,
                 Address, Blood_Type, Emergency_Phone)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            patient["Patient_Name"],
            patient["Date_Of_Birth"],
            patient["Gender"],
            patient["Phone"],
            patient["Email"],
            patient["Address"],
            patient["Blood_Type"],
            patient["Emergency_Phone"],
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
#===================================================#
def update_patient(patient):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Patient
            SET Patient_Name = ?, Date_Of_Birth = ?, Gender = ?,
                Phone = ?, Email = ?, Address = ?, Blood_Type = ?,
                Emergency_Phone = ?
            WHERE Patient_ID = ?
            """,
            patient["Patient_Name"],
            patient["Date_Of_Birth"],
            patient["Gender"],
            patient["Phone"],
            patient["Email"],
            patient["Address"],
            patient["Blood_Type"],
            patient["Emergency_Phone"],
            patient["Patient_ID"],
        )
        if cursor.rowcount == 0:
            raise ValueError("Patient was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
#===================================================#
def delete_patient(patient_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Patient WHERE Patient_ID = ?",
            patient_id,
        )
        if cursor.rowcount == 0:
            raise ValueError("Patient was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
#===================================================#