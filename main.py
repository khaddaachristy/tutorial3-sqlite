import sqlite3

db = sqlite3.connect("students.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    studentID INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS registered_courses (
    studentID INTEGER,
    courseID TEXT,
    PRIMARY KEY (studentID, courseID),
    FOREIGN KEY (studentID) REFERENCES student(studentID)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    studentID INTEGER,
    courseID TEXT,
    grade REAL,
    PRIMARY KEY (studentID, courseID),
    FOREIGN KEY (studentID) REFERENCES student(studentID)
)
""")

cursor.execute("DELETE FROM grades")
cursor.execute("DELETE FROM registered_courses")
cursor.execute("DELETE FROM student")

cursor.execute("INSERT INTO student VALUES (195487, 'Dany Solh', 20)")
cursor.execute("INSERT INTO student VALUES (200111, 'Mira Khalil', 21)")
cursor.execute("INSERT INTO student VALUES (201222, 'Ali Hajj', 22)")

cursor.execute("INSERT INTO registered_courses VALUES (195487, 'EECE350')")
cursor.execute("INSERT INTO registered_courses VALUES (195487, 'MATH201')")
cursor.execute("INSERT INTO registered_courses VALUES (200111, 'EECE350')")
cursor.execute("INSERT INTO registered_courses VALUES (201222, 'EECE321')")

cursor.execute("INSERT INTO grades VALUES (195487, 'EECE350', 85.5)")
cursor.execute("INSERT INTO grades VALUES (195487, 'MATH201', 91.0)")
cursor.execute("INSERT INTO grades VALUES (200111, 'EECE350', 77.0)")
cursor.execute("INSERT INTO grades VALUES (201222, 'EECE321', 88.0)")

db.commit()

student_id = 195487

cursor.execute("""
SELECT studentID, courseID, grade
FROM grades
WHERE studentID = ?
ORDER BY grade DESC
LIMIT 1
""", (student_id,))
row = cursor.fetchone()
print("Max grade result:", row)

cursor.execute("""
SELECT studentID, AVG(grade)
FROM grades
WHERE studentID = ?
""", (student_id,))
row = cursor.fetchone()
print("Average grade result:", row)

db.close()
