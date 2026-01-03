import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or 'app/static/files'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Model Configuration
    MODEL_PATH = os.environ.get('MODEL_PATH') or 'saved_model'
    TRANSLATION_MODEL_NAME = 'Helsinki-NLP/opus-mt-en-hi'
