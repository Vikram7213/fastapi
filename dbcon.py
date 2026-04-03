from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus

pwd = quote_plus("use your password")
db_url = f'mysql+pymysql://root:{pwd}@localhost:3306/todo_db'

eng = create_engine(db_url)

local = sessionmaker(autoflush=False, bind=eng)

Base = declarative_base()

