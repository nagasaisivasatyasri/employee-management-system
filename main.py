from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import Base,engine,get_db
from models import Employee
from schemas import  EmployeeCreate,EmployeeResponse
Base.metadata.create_all(bind=engine)

app = FastAPI()

emp=[]

@app.get("/")
def home():
    return {"message": "Welcome to Employee Management System"}

@app.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):

    existing_employee = db.query(Employee).filter(
        Employee.id == employee.id
    ).first()

    if existing_employee:
        raise HTTPException(
            status_code=409,
            detail="Employee already exists"
        )

    new_employee = Employee(
        id=employee.id,
        name=employee.name,
        age=employee.age,
        dept=employee.dept,
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee

@app.get("/employees", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):

    employees = db.query(Employee).all()

    return employees

@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee

@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.name = employee_data.name
    employee.age = employee_data.age
    employee.dept = employee_data.dept
    

    db.commit()
    db.refresh(employee)

    return employee

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted successfully"}

@app.get("/employees/dept/{dept}")
def get_employees_by_department(
    dept: str,
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.dept == dept
    ).all()

    if not employees:
        raise HTTPException(
            status_code=404,
            detail="No employees found in this department"
        )

    return employees
@app.get("/employees/search/{employee_name}")
def search_employee(
    employee_name: str,
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).filter(
        Employee.name.ilike(f"%{employee_name}%")
    ).all()

    if not employees:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employees

@app.get("/employees/page")
def get_employees_paginated(
    page: int = 1,
    limit: int = 5,
    db: Session = Depends(get_db)
):

    if page < 1 or limit < 1:
        raise HTTPException(
            status_code=400,
            detail="Page and limit must be greater than zero"
        )

    employees = db.query(Employee).offset(
        (page - 1) * limit
    ).limit(limit).all()

    return employees