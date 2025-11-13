import os
from pathlib import Path

# Directorio base del proyecto
BASE_DIR = Path(__file__).parent

class Config:
    """Configuración base de la aplicación"""

    # Configuración de Flask
    SECRET_KEY = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')

    # Configuración de base de datos
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', f'sqlite:///{BASE_DIR}/instance/gestorturno.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Configuración de archivos
    UPLOAD_FOLDER = BASE_DIR / 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'csv'}

    # Configuración de ambiente
    ENV = os.environ.get('ENV', 'development')
    DEBUG = ENV == 'development'

    # Configuración del administrador inicial
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin')
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'admin@gestorturno.pe')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'admin123')

    # Configuración de horas semanales (H)
    MAX_WEEKLY_HOURS = int(os.environ.get('MAX_WEEKLY_HOURS', 48))


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False


# Diccionario de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
