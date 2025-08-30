import os

class Config:
    SECRET_KEY = "minha_chave_super_secreta"  # A vida secreta de walter Mitty
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
