from pydantic import BaseModel,EmailStr,Field
class Employee(BaseModel):
    name:str
    email:EmailStr
    department:str
    salary:float=Field(ge=0)
    experience:int=Field(ge=0)