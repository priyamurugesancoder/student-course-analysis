import sqlite3
from tabulate import tabulate

conn = sqlite3.connect('student_course.db')
cursor = conn.cursor()

#create table
cursor.executescript("""
DROP TABLE IF EXISTS Enrollments;
DROP TABLE IF EXISTS Students;
DROP TABLE IF EXISTS Courses;

CREATE TABLE Students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    join_date DATE DEFAULT CURRENT_DATE
);

CREATE TABLE Courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL,
    course_duration INTEGER NOT NULL,
    course_fee REAL NOT NULL
);

CREATE TABLE Enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    enroll_date DATE DEFAULT CURRENT_DATE,
    status TEXT CHECK(status IN ('Active', 'Completed', 'Dropped')) DEFAULT 'Active',
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);
""")


#inset data in to table

students = [
    ('Aarav', 'Sharma', 'aarav.sharma@gmail.com', '2024-01-15'),
    ('Priya', 'Iyer', 'priya.iyer@yahoo.com', '2024-02-20'),
    ('Michael', 'Johnson', 'michael.johnson@outlook.com', '2024-03-05'),
    ('Sneha', 'Patel', 'sneha.patel@gmail.com', '2024-05-10'),
    ('Raj', 'Verma', 'raj.verma@hotmail.com', '2024-06-25')
]


cursor.executemany(
    "INSERT INTO Students (first_name, last_name, email, join_date) VALUES (?, ?, ?, ?)", 
    students
)
courses = [
    ('Python for Data Science', 6, 8000),
    ('Advanced SQL for Analytics', 8, 9500),
    ('Full Stack Web Development', 12, 20000),
    ('Machine Learning Fundamentals', 10, 15000),
    ('Cloud Computing with AWS', 8, 18000)
]

cursor.executemany(
    "INSERT INTO Courses (course_name, course_duration, course_fee) VALUES (?, ?, ?)",
    courses
)

enrollments = [
    (1, 1, '2024-01-20', 'Completed'),
    (1, 2, '2024-03-10', 'Active'),
    (2, 3, '2024-04-15', 'Active'),
    (3, 4, '2024-03-12', 'Dropped'),
    (4, 5, '2024-05-20', 'Completed'),
    (5, 2, '2024-07-05', 'Active'),
    (2, 4, '2024-06-18', 'Completed'),
    (3, 1, '2024-02-01', 'Active'),
    (5, 3, '2024-07-10', 'Active'),
    (4, 2, '2024-05-25', 'Completed')
]

cursor.executemany(
    "INSERT INTO Enrollments (student_id, course_id, enroll_date, status) VALUES (?, ?, ?, ?)",
    enrollments
)

conn.commit()

#querry function

def run_query(title, query):
    cursor.execute(query)
    rows = cursor.fetchall()
    headers = [desc[0] for desc in cursor.description]
    print(f'\n-------{title}-------')
    print(tabulate(rows, headers=headers, tablefmt="grid"))

run_query('Students Per Courses', """
SELECT c.course_name, COUNT(e.student_id) AS Total_Students 
FROM Enrollments e
JOIN Courses c 
ON e.course_id = c.course_id 
GROUP BY c.course_name
ORDER BY Total_Students DESC;
""")


run_query('Revenue Per Courses',"""
SELECT c.course_name, sum(c.course_fee) AS Total_Revenue
FROM courses c
JOIN Enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_name
ORDER BY Total_Revenue DESC;
""")

run_query("Most Popular Course", """
WITH CoursePopularity AS (
    SELECT c.course_name, COUNT(e.student_id) AS total_students
    FROM Enrollments e
    JOIN Courses c ON e.course_id = c.course_id
    GROUP BY c.course_name
)
SELECT course_name, total_students
FROM CoursePopularity
WHERE total_students = (SELECT MAX(total_students) FROM CoursePopularity);
""")

run_query("Top 3 Spending Students", """
WITH StudentSpending AS (
    SELECT s.first_name, s.last_name, SUM(c.course_fee) AS total_spent
    FROM Enrollments e
    JOIN Students s ON e.student_id = s.student_id
    JOIN Courses c ON e.course_id = c.course_id
    GROUP BY s.student_id
)
SELECT * FROM StudentSpending
ORDER BY total_spent DESC
LIMIT 3;
""")

# Close connection
conn.close()



