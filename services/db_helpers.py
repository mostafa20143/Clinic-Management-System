from database.connection import get_connection


def fetch_all(sql, *parameters):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(sql, *parameters)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


def execute_write(sql, *parameters):
    connection = get_connection()
    if connection is None:
        raise ConnectionError("Could not connect to the database")

    try:
        cursor = connection.cursor()
        cursor.execute(sql, *parameters)
        row_count = cursor.rowcount
        connection.commit()
        return row_count
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()