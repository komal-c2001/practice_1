from db import get_connection

try:
    connection = get_connection()

    print("Database connected!")

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM student")

    print(cursor.fetchall())

    cursor.close()
    connection.close()

except Exception as e:
    print("Error:", e)