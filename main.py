from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="SmartAttend")

# Temporary storage using Python lists
students = []
attendance = []
users = []

# Find a student using their ID
def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


# Find an attendance record using its ID
def find_attendance(attendance_id):
    for record in attendance:
        if record["id"] == attendance_id:
            return record
    return None


# Check whether a value is a positive integer
def is_positive_integer(value):
    return type(value) is int and value > 0


# Check whether a date is valid
def valid_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


# Welcome page
@app.get("/")
def welcome():
    return {
        "message": "Welcome to SmartAttend Student Attendance Management System"
    }


# 1. TEACHER ACCOUNT FEATURES

# Teacher signup
@app.post("/signup")
def signup(user: dict):
    username = user.get("username")
    password = user.get("password")
    secret_word = user.get("secret_word")

    if not isinstance(username, str) or not username.strip():
        return {"error": "Username is required"}

    if not isinstance(password, str) or len(password) < 6:
        return {"error": "Password must contain at least 6 characters"}

    if not isinstance(secret_word, str) or not secret_word.strip():
        return {"error": "Secret word is required"}

    for existing_user in users:
        if existing_user["username"].lower() == username.lower():
            return {"error": "Username already exists"}

    users.append({
        "username": username.strip(),
        "password": password,
        "secret_word": secret_word.strip()
    })

    return {"message": "Teacher account created successfully"}


# Teacher login
@app.post("/login")
def login(credentials: dict):
    username = credentials.get("username")
    password = credentials.get("password")

    if not isinstance(username, str) or not isinstance(password, str):
        return {"error": "Username and password are required"}

    for user in users:
        if user["username"].lower() == username.lower():
            if user["password"] == password:
                return {"message": "Login successful"}
            else:
                return {"error": "Incorrect password"}

    return {"error": "Username not found"}


# Verify secret word before password reset
@app.post("/forgot_password")
def forgot_password(details: dict):
    username = details.get("username")
    secret_word = details.get("secret_word")

    if not isinstance(username, str) or not isinstance(secret_word, str):
        return {"error": "Username and secret word are required"}

    for user in users:
        if user["username"].lower() == username.lower():
            if user["secret_word"] == secret_word:
                return {"message": "Secret word verified. You can reset your password."}
            return {"error": "Incorrect secret word"}

    return {"error": "Username not found"}


# Reset password
@app.put("/reset_password")
def reset_password(details: dict):
    username = details.get("username")
    secret_word = details.get("secret_word")
    new_password = details.get("new_password")

    if not isinstance(username, str) or not isinstance(secret_word, str):
        return {"error": "Username and secret word are required"}

    if not isinstance(new_password, str) or len(new_password) < 6:
        return {"error": "New password must contain at least 6 characters"}

    for user in users:
        if user["username"].lower() == username.lower():
            if user["secret_word"] == secret_word:
                user["password"] = new_password
                return {"message": "Password reset successfully"}
            return {"error": "Incorrect secret word"}

    return {"error": "Username not found"}


# 2. STUDENT MANAGEMENT FEATURES

# Register a student
@app.post("/add_student")
def add_student(student: dict):
    student_id = student.get("id")
    name = student.get("name")
    age = student.get("age")
    class_name = student.get("class_name")

    if not is_positive_integer(student_id):
        return {"error": "Student ID must be a positive integer"}

    if find_student(student_id):
        return {"error": "Student ID already exists"}

    if not isinstance(name, str) or not name.strip():
        return {"error": "Student name is required"}

    if not is_positive_integer(age):
        return {"error": "Age must be a positive integer"}

    if not isinstance(class_name, str) or not class_name.strip():
        return {"error": "Class name is required"}

    students.append({
        "id": student_id,
        "name": name.strip(),
        "age": age,
        "class_name": class_name.strip()
    })

    return {"message": "Student registered successfully"}


# View all students
@app.get("/all_students")
def get_all_students():
    return students


# Search for one student by ID
@app.get("/student")
def get_student(id: int):
    if not is_positive_integer(id):
        return {"error": "Student ID must be positive"}

    student = find_student(id)

    if student:
        return student

    return {"error": "Student not found"}


# Search students by name or class
@app.get("/search_students")
def search_students(name: str = "", class_name: str = ""):
    if not name.strip() and not class_name.strip():
        return {"error": "Enter a name or class to search"}

    results = []

    for student in students:
        name_matches = (
            not name.strip()
            or name.lower() in student["name"].lower()
        )

        class_matches = (
            not class_name.strip()
            or class_name.lower() == student["class_name"].lower()
        )

        if name_matches and class_matches:
            results.append(student)

    return results


# Replace all student details
@app.put("/update_student")
def update_student(student: dict):
    student_id = student.get("id")
    name = student.get("name")
    age = student.get("age")
    class_name = student.get("class_name")

    if not is_positive_integer(student_id):
        return {"error": "Student ID must be a positive integer"}

    existing_student = find_student(student_id)

    if not existing_student:
        return {"error": "Student not found"}

    if not isinstance(name, str) or not name.strip():
        return {"error": "Student name is required"}

    if not is_positive_integer(age):
        return {"error": "Age must be a positive integer"}

    if not isinstance(class_name, str) or not class_name.strip():
        return {"error": "Class name is required"}

    existing_student["name"] = name.strip()
    existing_student["age"] = age
    existing_student["class_name"] = class_name.strip()

    return {"message": "Student details updated successfully"}


# Delete a student and their attendance records
@app.delete("/delete_student")
def delete_student(id: int):
    if not is_positive_integer(id):
        return {"error": "Student ID must be positive"}

    student = find_student(id)

    if not student:
        return {"error": "Student not found"}

    students.remove(student)

    for record in attendance[:]:
        if record["student_id"] == id:
            attendance.remove(record)

    return {"message": "Student and attendance records deleted successfully"}


# 3. ATTENDANCE MANAGEMENT FEATURES

# Record attendance
@app.post("/record_attendance")
def record_attendance(record: dict):
    student_id = record.get("student_id")
    date = record.get("date")
    status = record.get("status")

    if not is_positive_integer(student_id):
        return {"error": "Student ID must be a positive integer"}

    if not find_student(student_id):
        return {"error": "Student not found"}

    if not isinstance(date, str) or not valid_date(date):
        return {"error": "Date must use YYYY-MM-DD format"}

    if not isinstance(status, str):
        return {"error": "Status must be Present or Absent"}

    status = status.strip().capitalize()

    if status not in ["Present", "Absent"]:
        return {"error": "Status must be Present or Absent"}

    for existing_record in attendance:
        if (
            existing_record["student_id"] == student_id
            and existing_record["date"] == date
        ):
            return {"error": "Attendance already recorded for this student on this date"}

    new_id = max([item["id"] for item in attendance], default=0) + 1

    attendance.append({
        "id": new_id,
        "student_id": student_id,
        "date": date,
        "status": status
    })

    return {"message": "Attendance recorded successfully"}


# View all attendance records
@app.get("/all_attendance")
def get_all_attendance():
    return attendance


# Change an attendance status
@app.patch("/update_attendance")
def update_attendance(record: dict):
    attendance_id = record.get("id")
    new_status = record.get("status")

    if not is_positive_integer(attendance_id):
        return {"error": "Attendance ID must be a positive integer"}

    if not isinstance(new_status, str):
        return {"error": "Status must be Present or Absent"}

    new_status = new_status.strip().capitalize()

    if new_status not in ["Present", "Absent"]:
        return {"error": "Status must be Present or Absent"}

    existing_record = find_attendance(attendance_id)

    if not existing_record:
        return {"error": "Attendance record not found"}

    existing_record["status"] = new_status

    return {"message": "Attendance status updated successfully"}


# 4. ATTENDANCE REPORT

# View attendance report for all students or one student
@app.get("/attendance_report")
def attendance_report(student_id: int = 0):
    if student_id != 0 and not is_positive_integer(student_id):
        return {"error": "Student ID must be positive"}

    if student_id != 0 and not find_student(student_id):
        return {"error": "Student not found"}

    report = []

    for student in students:
        if student_id == 0 or student["id"] == student_id:
            present = 0
            absent = 0

            for record in attendance:
                if record["student_id"] == student["id"]:
                    if record["status"] == "Present":
                        present += 1
                    elif record["status"] == "Absent":
                        absent += 1

            total = present + absent

            if total > 0:
                percentage = round((present / total) * 100, 2)
            else:
                percentage = 0

            report.append({
                "student_id": student["id"],
                "student_name": student["name"],
                "present_days": present,
                "absent_days": absent,
                "total_recorded_days": total,
                "attendance_percentage": percentage
            })

    return report
