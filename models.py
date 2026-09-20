from sqlalchemy import Column,Integer,String,Float
from database import Base
class Employees(Base):
    __tablename__="employees"
    id=Column(Integer,primary_key=True)
    name=Column(String(30))
    email=Column(String(100),unique=True)
    department=Column(String(20))
    salary=Column(Float)
    experience=Column(Float)