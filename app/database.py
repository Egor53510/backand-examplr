from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = 'postgresql://Egor:3412@localhost/example'

engine = create_engine(SQLALCHEMY_DATABASE_URL)
sessin_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()

class DBUser(base):
    __tablename__='users'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)