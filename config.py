import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'shopping_project_secret_key'

    SQLALCHEMY_DATABASE_URI = 'sqlite:///shopping.db'

    SQLALCHEMY_TRACK_MODIFICATIONS = False