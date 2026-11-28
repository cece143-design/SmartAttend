
# SmartAttend - Student Attendance Management System

## Project Description

SmartAttend is a Student Attendance Management System developed using Python and FastAPI.

The system helps teachers register students, manage student information, record daily attendance, update attendance records, search for students and generate attendance reports.

## Features

1. Teacher signup and login.
2. Password recovery and reset.
3. Register students.
4. View all registered students.
5. Search students by ID, name or class.
6. Update student information.
7. Delete students.
8. Record student attendance.
9. View attendance records.
10. Update attendance status.
11. Generate attendance reports and percentages.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Postman
- GitHub

## Installation

Install the required packages:

pip install -r requirements.txt

## Run the Application

Start the server using:

uvicorn main:app --reload

Open the following address in your browser:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## Data Storage

The application uses Python lists and dictionaries for temporary data storage. Data is reset when the application restarts.

## Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /signup | Create teacher account |
| POST | /login | Login |
| POST | /forgot_password | Verify secret word |
| PUT | /reset_password | Reset password |
| POST | /add_student | Register student |
| GET | /all_students | View all students |
| GET | /student?id=1 | Search by student ID |
| GET | /search_students | Search by name or class |
| PUT | /update_student | Update student details |
| DELETE | /delete_student?id=1 | Delete student |
| POST | /record_attendance | Record attendance |
| GET | /all_attendance | View attendance records |
| PATCH | /update_attendance | Update attendance status |
| GET | /attendance_report | Generate attendance report |

## Developer

Student Individual Python FastAPI Project.
