# Lab 15 – Backend API Development: Creating RESTful services with AI
# ---------------------------------------------------------------
# Objectives:
# • Understand RESTful API design
# • Implement CRUD operations for Student Records
# • Return responses in JSON format
# • Use in-memory data structure (list/dictionary)
# ---------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI(title="Student Records API", description="RESTful API for managing student data", version="1.0")

# Pydantic model for student data
class Student(BaseModel):
    id: int
    name: str
    age: int
    grade: str

# In-memory "database"
students_db = {}

# ---------------------------------------------------------------
# GET /students → List all students
# ---------------------------------------------------------------
@app.get("/students", summary="List all students")
def get_students():
    return {"students": list(students_db.values())}

# ---------------------------------------------------------------
# POST /students → Add a new student
# ---------------------------------------------------------------
@app.post("/students", summary="Add a new student")
def add_student(student: Student):
    if student.id in students_db:
        raise HTTPException(status_code=400, detail="Student ID already exists")
    students_db[student.id] = student.dict()
    return {"message": "Student added successfully", "student": student}

# ---------------------------------------------------------------
# PUT /students/{id} → Update student details
# ---------------------------------------------------------------
@app.put("/students/{id}", summary="Update a student by ID")
def update_student(id: int, student: Student):
    if id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    students_db[id] = student.dict()
    return {"message": "Student updated successfully", "student": student}

# ---------------------------------------------------------------
# DELETE /students/{id} → Delete a student record
# ---------------------------------------------------------------
@app.delete("/students/{id}", summary="Delete a student by ID")
def delete_student(id: int):
    if id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    del students_db[id]
    return {"message": f"Student with ID {id} deleted successfully"}
