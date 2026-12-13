import os

class Config:
    DEBUG = False

class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///dev.db')
    APP_NAME = os.environ.get('APP_NAME', 'My Dev App')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'my-secret-key-that-is-long-enough-for-security')
    JWT_LIFETIME_SECONDS = int(os.environ.get('JWT_LIFETIME_SECONDS', 900))  #

class TestingConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test.db'

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'sqlite:///prod.db'