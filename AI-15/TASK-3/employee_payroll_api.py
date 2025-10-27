# Lab 15 – Task 3: Employee Payroll API
# ---------------------------------------------------------------
# Objective:
# • Build a RESTful API for employee and salary management
# • Implement CRUD operations for employees with salary updates
# • Include AI-assisted comments and docstrings for documentation
# ---------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

# Initialize FastAPI application
app = FastAPI(
    title="Employee Payroll API",
    description="A RESTful API for managing employees and their salary details.",
    version="1.0"
)

# ---------------------------------------------------------------
# Data Model
# ---------------------------------------------------------------
class Employee(BaseModel):
    """
    Represents an Employee record.
    Attributes:
        id (int): Unique identifier for each employee.
        name (str): Employee's full name.
        position (str): Job title or role of the employee.
        salary (float): Current salary of the employee.
    """
    id: int
    name: str
    position: str
    salary: float

# In-memory "database" to store employee records
employees_db: Dict[int, dict] = {}

# ---------------------------------------------------------------
# GET /employees → List all employees
# ---------------------------------------------------------------
@app.get("/employees", summary="List all employees", response_model=Dict[int, dict])
def get_employees():
    """
    Retrieve all employee records from the in-memory database.
    Returns:
        dict: Dictionary containing all employee data.
    """
    return employees_db

# ---------------------------------------------------------------
# POST /employees → Add a new employee
# ---------------------------------------------------------------
@app.post("/employees", summary="Add a new employee with salary details")
def add_employee(employee: Employee):
    """
    Add a new employee record to the database.
    Args:
        employee (Employee): Employee object containing ID, name, position, and salary.
    Raises:
        HTTPException: If the employee ID already exists.
    Returns:
        dict: Confirmation message and added employee data.
    """
    if employee.id in employees_db:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    employees_db[employee.id] = employee.dict()
    return {"message": "Employee added successfully", "employee": employee}

# ---------------------------------------------------------------
# PUT /employees/{id}/salary → Update employee salary
# ---------------------------------------------------------------
@app.put("/employees/{id}/salary", summary="Update salary of an employee")
def update_salary(id: int, new_salary: float):
    """
    Update the salary of a specific employee.
    Args:
        id (int): Employee ID.
        new_salary (float): Updated salary value.
    Raises:
        HTTPException: If employee ID is not found.
    Returns:
        dict: Updated employee record with new salary.
    """
    if id not in employees_db:
        raise HTTPException(status_code=404, detail="Employee not found")
    employees_db[id]["salary"] = new_salary
    return {"message": "Salary updated successfully", "employee": employees_db[id]}

# ---------------------------------------------------------------
# DELETE /employees/{id} → Remove employee
# ---------------------------------------------------------------
@app.delete("/employees/{id}", summary="Remove employee from system")
def delete_employee(id: int):
    """
    Delete an employee record from the database.
    Args:
        id (int): Employee ID.
    Raises:
        HTTPException: If employee ID does not exist.
    Returns:
        dict: Confirmation message.
    """
    if id not in employees_db:
        raise HTTPException(status_code=404, detail="Employee not found")
    del employees_db[id]
    return {"message": f"Employee with ID {id} removed successfully"}
