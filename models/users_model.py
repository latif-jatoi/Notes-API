from sqlalchemy import Column , String , Integer
from db.db import Base

class User(Base):
    __tablename__ = "users"

    id= Column(Integer , primary_key=True)
    email = Column(String , unique=True , nullable=False)
    hashed_password = Column(String , nullable=False)
    

