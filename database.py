
import mysql.connector
from mysql.connector import Error


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="inventory_management"
        )

        if connection.is_connected():
            print("Successfully connected to MySQL database!")
            return connection

    except Error as e:
        print("Error connecting to MySQL:", e)

    return None


if __name__ == "__main__":
    connection = create_connection()

    if connection:
        connection.close()
        print("Database connection closed.")
