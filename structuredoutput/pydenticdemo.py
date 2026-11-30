from pydantic import BaseModel,EmailStr,Field
from typing import Optional
class Student(BaseModel):
    
    name:str='abhishek'
    age:Optional[int]=None
    email:EmailStr
    cgpa:float=Field(gt=0,lt=10,default=5,description='a decimal value representing the cgpa of the studemts')
    
new_student={'age':'32','email':'abhishek@gmail.com','cgpa':8.1}

student=Student(**new_student)

student_dict=dict(student)

print(student_dict['age'])

student_json=student.model_dump_json()
print(student_json)