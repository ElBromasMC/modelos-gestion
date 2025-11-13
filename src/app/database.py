"""
Inicialización de la base de datos
"""
from flask_sqlalchemy import SQLAlchemy

# Instancia de SQLAlchemy
db = SQLAlchemy()


def init_db(app):
    """
    Inicializa la base de datos con la aplicación Flask

    Args:
        app: Instancia de la aplicación Flask
    """
    db.init_app(app)

    with app.app_context():
        # Importar modelos para que SQLAlchemy los registre
        from app.models import admin, worker, rubro, assignment

        # Crear todas las tablas
        db.create_all()

        # Crear administrador inicial si no existe
        from app.models.admin import Admin
        from werkzeug.security import generate_password_hash

        admin_exists = Admin.query.filter_by(username=app.config['ADMIN_USERNAME']).first()

        if not admin_exists:
            initial_admin = Admin(
                username=app.config['ADMIN_USERNAME'],
                email=app.config['ADMIN_EMAIL'],
                password_hash=generate_password_hash(app.config['ADMIN_PASSWORD'])
            )
            db.session.add(initial_admin)
            db.session.commit()
            print(f"✓ Administrador inicial creado: {app.config['ADMIN_USERNAME']}")
