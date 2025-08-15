# 🎓 Student Course Analysis (SQLite + Python)

## 📌 Overview
This project demonstrates how to create and analyze a student-course enrollment system using **SQLite** and **Python**.  
It covers:
- Creating and managing relational database tables
- Inserting sample student, course, and enrollment data
- Running analytical SQL queries
- Displaying results in a clean tabular format using `tabulate`

## 🛠️ Technologies Used
- **Python 3.x**
- **SQLite3**
- **Tabulate** (for clean console tables)

## 📂 Project Structure
student_course_analysis/
│-- main.py # Main Python script
|-- student_course.db
│-- README.md # Project documentation


### 1️⃣ Clone the Repository

git clone https://github.com/priyamurugesancoder/student-course-analysis
cd student_course_analysis
2️⃣ Install Dependencies


pip install -r requirements.txt
3️⃣ Run the Script

python main.py
📊 Example Output

-------Students Per Courses-------
+----------------------------+----------------+
| course_name                | Total_Students |
+----------------------------+----------------+
| Advanced SQL for Analytics | 3              |
| Full Stack Web Development | 2              |
| Python for Data Science    | 2              |
| Machine Learning ...       | 2              |
| Cloud Computing with AWS   | 1              |
+----------------------------+----------------+

-------Revenue Per Courses-------
+----------------------------+----------------+
| course_name                | Total_Revenue  |
+----------------------------+----------------+
| Full Stack Web Development | 40000          |
| Machine Learning ...       | 30000          |
| Advanced SQL for Analytics | 28500          |
| Cloud Computing with AWS   | 18000          |
| Python for Data Science    | 16000          |
+----------------------------+----------------+
📧 Contact
If you find this project useful or have suggestions, feel free to reach out:
Email: priyamurugesan3299@gmail.com
GitHub: priyamurugesancoder