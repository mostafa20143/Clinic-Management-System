import pyodbc

from config.database_config import CONNECTION_STRING


def get_connection():

    try:
        connection = pyodbc.connect(CONNECTION_STRING)

        return connection

    except pyodbc.Error as error:

        print("Connection Error:", error)

        return None