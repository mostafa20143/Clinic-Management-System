'''
from database.connection import get_connection

connection = get_connection()

if connection:

    print("Connected Successfully!")

    connection.close()

else:

    print("Connection Failed!")
    '''
from database.connection import get_connection

connection = get_connection()

if connection:
    cursor = connection.cursor()
    cursor.execute(
        "SELECT Patient_ID, Patient_Name, Phone FROM dbo.Patient"
    )

    for patient in cursor.fetchall():
        print(patient)

    cursor.close()
    connection.close()
else:
    print("Connection Failed!")