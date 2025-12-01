import os
from urllib.parse import quote_plus
from dotenv import load_dotenv


load_dotenv()
class Config:
    DB_USER = os.getenv("DB_USER")         
    DB_PASSWORD = os.getenv("DB_PASSWORD")  
    DB_SERVER = os.getenv("DB_SERVER")     
    DB_NAME = os.getenv("DB_NAME")        


    DB_PASSWORD_ENC = quote_plus(DB_PASSWORD)

    # SQLAlchemy connection string
    SQLALCHEMY_DATABASE_URI = f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD_ENC}@{DB_SERVER}/{DB_NAME}?driver=ODBC+Driver+18+for+SQL+Server"

    SQLALCHEMY_TRACK_MODIFICATIONS = False


