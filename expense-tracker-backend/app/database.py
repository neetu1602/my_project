from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv
import os

load_dotenv() #loads .env from project root into enviroment variables

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL: 
  raise RuntimeError("DATABASE_URL not set. Please add it to your .env file")

#SQLALCHEMY engine
engine=create_engine(DATABASE_URL, echo=True, future= True)

#create session factory 
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

#base class for models
Base=declarative_base()

#dependency for fasAPI endpoints 
def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close()