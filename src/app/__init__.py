"""
Inicializacion de la aplicacion Flask
"""
import os
from flask import Flask
from dotenv import load_dotenv
from config import config

# Cargar variables de entorno
load_dotenv()


def create_app():
    """
    Factory para crear la aplicacion Flask

    Returns:
        Flask: Instancia de la aplicacion Flask
    """
    app = Flask(__name__)

    # Cargar configuracion segun el ambiente
    env = os.environ.get('ENV', 'development')
    app.config.from_object(config[env])

    # Asegurar que el directorio de uploads existe
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Inicializar base de datos
    from app.database import init_db
    init_db(app)

    # Registrar blueprints (controladores)
    from app.controllers import auth, workers, rubros, assignments, uploads

    app.register_blueprint(auth.bp)
    app.register_blueprint(workers.bp)
    app.register_blueprint(rubros.bp)
    app.register_blueprint(assignments.bp)
    app.register_blueprint(uploads.bp)

    # Ruta principal
    from flask import redirect, url_for, send_from_directory

    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    # Servir archivos de uploads
    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    return app
