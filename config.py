import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or '06215FCBhihih'
   
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False