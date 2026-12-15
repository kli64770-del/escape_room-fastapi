from fastapi import FastAPI,HTTPException
import mysql.connector
import data


app = FastAPI()


def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        port = "3306",
        password = "123456",
        database = "escape_room"
    )


def create_table():
    connection = get_connection()
    cursor = connection.cursor()
    try:

        for i in data.TABLES:
            cursor.execute(i)
            connection.commit()
    except Exception as e:
        print(e)
    finally:
        cursor.close
        connection.close()

create_table()