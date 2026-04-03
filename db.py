from sqlalchemy import Column, Integer, String
from dbcon import Base

class Todo(Base):
    __tablename__ = "todo"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), index=True)
