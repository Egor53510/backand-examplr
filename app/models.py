from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_pass = Column(String)
    is_admin = Column(Boolean, default=False)

class Item(Base):
    __tablename__ = 'item'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), index=True)
    descr = Column(String(300))