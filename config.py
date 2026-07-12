import os

class Config:

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:sqlpass$12@localhost/scholarship_db'

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    SECRET_KEY = 'secret_key_123'