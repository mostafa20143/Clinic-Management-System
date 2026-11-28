from database.connection import get_connection




def get_appointments():
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT Appointment_ID, Patient_ID, Doctor_ID,
                   Appointment_Date, Appointment_Time,
                   Booking_Date, Status
            FROM dbo.Appointment
            ORDER BY Appointment_Date, Appointment_Time
        """)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


#==============================================================================#

def add_appointment(appointment):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO dbo.Appointment
                (Patient_ID, Doctor_ID, Appointment_Date,
                 Appointment_Time, Status)
            VALUES (?, ?, ?, ?, ?)
            """,
            appointment["Patient_ID"],
            appointment["Doctor_ID"],
            appointment["Appointment_Date"],
            appointment["Appointment_Time"],
            appointment.get("Status") or "Scheduled",
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def update_appointment(appointment):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE dbo.Appointment
            SET Patient_ID = ?, Doctor_ID = ?, Appointment_Date = ?,
                Appointment_Time = ?, Status = ?
            WHERE Appointment_ID = ?
            """,
            appointment["Patient_ID"],
            appointment["Doctor_ID"],
            appointment["Appointment_Date"],
            appointment["Appointment_Time"],
            appointment["Status"],
            appointment["Appointment_ID"],
        )

        if cursor.rowcount == 0:
            raise ValueError("Appointment was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


#==============================================================================#

def delete_appointment(appointment_id):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM dbo.Appointment WHERE Appointment_ID = ?",
            appointment_id,
        )

        if cursor.rowcount == 0:
            raise ValueError("Appointment was not found")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()