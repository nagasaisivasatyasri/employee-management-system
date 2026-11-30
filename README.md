# employee-management-system
Employee Management System using FastAPI, Python, SQLite and SQLAlchemy.
# Employee Management System

A beginner-friendly Employee Management System built using **Python, FastAPI, SQLite, and SQLAlchemy**.

## Project Overview

This project provides REST APIs to manage employee information. It supports creating, viewing, updating, deleting, searching, and validating employee records.

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Git and GitHub

## Features

- Add a new employee
- View all employees
- View employee details by ID
- Update employee information
- Delete employee records
- Search employees by name
- Search employees by department
- Pagination
- Input validation using Pydantic
- Employee count

## Project Structure

```text
employee_mngmt_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── employees.db
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/nagasaisivasatyasri/employee-management-system.git
```

2. Navigate to the project folder:

```bash
cd employee-management-system
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy
```

6. Start the application:

```bash
uvicorn main:app --reload
```

## API Documentation

Open the following URL in your browser after starting the application:

http://127.0.0.1:8000/docs

Swagger UI provides interactive API documentation and allows you to test the endpoints.

## Author

Developed as a Python backend development project to practise REST API development, database integration, and CRUD operations.