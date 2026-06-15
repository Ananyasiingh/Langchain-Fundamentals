from pydantic import BaseModel, EmailStr, Field #inherit the baseModel Class here
from typing import Optional
 
class Student(BaseModel):
    name: str = "Ananya"
    age: Optional[int]=None #age is an optional field, it can be None or an integer
    email: EmailStr
    cgpa: float = Field(gt=0, lt=11, default=0)

new_student = {'age': 32, "email": "example@example.com", "cgpa": 10, "description": "A decimal value representing the cumulative grade point average"} #will return the error if the input is not the specified data structure
student  = Student(**new_student)  #unpacking the dictionary to create an instance of Student
print(student)
#print(type(student))
#print(student.name)  #accessing the name attribute of the student instance

student_dict = dict(student)
print(f"age: {student_dict['age']}")

student_json = student.model_dump_json()
print(f"Json format: {student_json}")





'''
# Setting up the default value

class Student1(BaseModel):
    name: str = "Ananya"

new_student1 = {}
student1 = Student1(**new_student1)
print(student1)
print(type(student1))
print(student1.name)  #accessing the name attribute of the student1 instance
'''