from pydantic import BaseModel

class CreateStudent(BaseModel):
    id:int
    student_name:str
    student_class:str
    stuedent_age:int
    student_guardian:str

class StudentResponse(BaseModel):
    id:int
    student_name:str
    student_class:str
    student_age:int
    student_guardian:str

    model_config = {"from_attributes":True}