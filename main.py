from fastapi import FastAPI,HTTPException
from database import Base,engine,sessionLocker
import models
import schemas


app=FastAPI()
Base.metadata.create_all(bind=engine)


# GET all employees
@app.get("/employees")
def get_all_employees():
    db=sessionLocker()
    employees=db.query(models.Employees).all()
    db.close()
    return employees


# GET employee by ID
@app.get("/employee/{emp_id}")
def get_employee(emp_id:int):
    db=sessionLocker()
    employee=db.query(models.Employees).filter(models.Employees.id==emp_id).first()
    db.close()
    if employee is None:
        raise HTTPException(status_code=404,detail=f"Employee_ID {emp_id} not found...")
    return {
        "ID":employee.id,
        "Name":employee.name,
        "Email":employee.email,
        "Department":employee.department,
        "Salary":employee.salary,
        "Experiance":employee.experience
    }
 
    
# POST - Add employee
@app.post("/employee")
def create_employee(emp_data:schemas.Employee):
    db=sessionLocker()
    # Check whether email belongs to another employee
    existing=db.query(models.Employees).filter(models.Employees.email==emp_data.email).first()
    if existing:
        db.close()
        raise HTTPException(status_code=400,detail=f"Eamil {emp_data.email} already exists...")
    employee=models.Employees(
        name=emp_data.name,
        email=emp_data.email,
        department=emp_data.department,
        salary=emp_data.salary,
        experience=emp_data.experience
    )
    db.add(employee)
    db.commit()
    db.refresh(employee)
    db.close()
    return{
        "Message":"Added Successfully...!!!",
        "Record" : {
            "ID":employee.id,
            "Name":employee.name,
            "Email":employee.email,
            "Department":employee.department,
            "Salary":employee.salary,
            "Experiance":employee.experience
        }
    }


# PUT - Update employee
@app.put("/employee/{emp_id}")
def update_employee(emp_id:int,emp_data:schemas.Employee):
    db=sessionLocker()
    employee=db.query(models.Employees).filter(models.Employees.id==emp_id).first()
    if employee is None:
        db.close()
        raise HTTPException(status_code=404,detail=f"Employee ID {emp_id} doesn't Exists...")
    existing=db.query(models.Employees).filter(models.Employees.email==emp_data.email,models.Employees.id != emp_id).first()
    if existing :
        db.close()
        raise HTTPException(status_code=400,detail=f"Email {emp_data.email} is already Exists...")
    employee.id=emp_id
    employee.name=emp_data.name
    employee.email=emp_data.email
    employee.department=emp_data.department
    employee.salary=emp_data.salary
    employee.experience=emp_data.experience
    db.commit()
    db.refresh(employee)
    db.close()
    return{
        "Message":"Employee details Updated Successfully...",
        "Updated Employee":{
            "ID":employee.id,
                    "Name":employee.name,
                    "Email":employee.email,
                    "Department":employee.department,
                    "Salary":employee.salary,
                    "Experiance":employee.experience 
                }
        }


# DELETE - Delete employee
@app.delete("/employee/{emp_id}")
def remove_emp(emp_id:int):
    db=sessionLocker()
    employee=db.query(models.Employees).filter(models.Employees.id==emp_id).first()
    if employee is None:
        db.close()
        raise HTTPException(status_code=404,detail=f"Employee ID {emp_id} not found...")
    deleted_employee={
        "ID":employee.id,
        "Name":employee.name,
        "Email":employee.email,
        "Department":employee.department,
        "Salary":employee.salary,
        "Experiance":employee.experience 
    }
    db.delete(employee)
    db.commit()
    db.close()
    return{
        "Message":"Employee deleted Successfully...!!!",
        "Deleted Employee" : deleted_employee
    }
    
