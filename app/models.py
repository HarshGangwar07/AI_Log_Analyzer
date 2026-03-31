from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key = True, index = True)
    timestamp = Column(String)
    level = Column(String)
    message = Column(String)