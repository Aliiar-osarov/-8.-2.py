import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    grade TEXT
)
""")

students_data = [
    ("Alice", 17, "A"),
    ("Bob", 19, "B"),
    ("Charlie", 20, "A"),
    ("David", 18, "C"),
    ("Eve", 21, "B")
]

cursor.executemany("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", students_data)
conn.commit()

print("Все студенты:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

print("\nСтуденты старше 18:")
cursor.execute("SELECT * FROM students WHERE age > 18")
for row in cursor.fetchall():
    print(row)

print("\nИмя и оценка:")
cursor.execute("SELECT name, grade FROM students")
for row in cursor.fetchall():
    print(row)

cursor.execute("UPDATE students SET grade = 'A' WHERE name = 'Bob'")
conn.commit()

print("\nПосле изменения оценки Bob:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

cursor.execute("DELETE FROM students WHERE id = 1")
conn.commit()

print("\nПосле удаления студента с id=1:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)

conn.close()