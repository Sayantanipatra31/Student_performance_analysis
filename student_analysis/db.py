import mysql.connector
from analysis import calculate_average

def insert_students_into_db(students):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sayantani@2003",
        database="student_db"
    )

    cursor = conn.cursor()

    for student in students:
        avg = calculate_average(student)

        query = """
        INSERT INTO student_marks (name, math, science, english, average)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (
            student["name"],
            student["Math"],
            student["Science"],
            student["English"],
            avg
        )

        cursor.execute(query, values)

    conn.commit()
    cursor.close()
    conn.close()

    print("\nData inserted successfully into MySQL")
