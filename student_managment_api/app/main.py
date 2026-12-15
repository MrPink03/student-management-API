from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.models import students
from app.models.students import Students
from app.schemas.student import CreateStudent, StudentResponse


Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def root():
    return {"message": "welcome to student mangement system!"}

@app.get("/about")
def about():
    return {"message":"this application can manage your school student data.build by Dr.Pink"}

@app.get("/all?=10")
def get_all(db:Session=Depends(get_db)):
    get_students = db.query(students.Students).all()
    return get_students

@app.get("/student/{student_id}")
def get_student(student_id:int, db:Session=Depends(get_db)):
    get_student = db.query(students.Students).filter(students.Students.id==student_id).first()
    return get_student


@app.post("/students")
def register_student(student_data:CreateStudent, db:Session=Depends(get_db)):
    new_student = Students(id=student_data.id, 
                           student_name = student_data.student_name, 
                           student_class=student_data.student_class, 
                           student_age=student_data.stuedent_age,
                            student_guardian=student_data.student_guardian)


    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.put("/students/{student_id}")
def update_student(student_id:int, student_data, db:Session=Depends(get_db)):
    exisiting_student =  db.query(students.Students).filter(students.Students.id == student_id).first()
    if exisiting_student is None:
        return "fuck you bitch it doesnt exisist!"
    else:
        exisiting_student.student_guardian = student_data.student_guardian
        return exisiting_student

@app.delete("/students/{stdents_id}")
def delete_student(student_id:int, student_data:CreateStudent, db:Session=Depends(get_db)):
    exisiting_student = db.query(students.Students).filter(students.Students.id ==student_id).first()

    db.delete(exisiting_student)
    db.commit()
    return "student fuck off!"

    

    


