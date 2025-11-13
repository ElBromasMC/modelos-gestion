"""
Punto de entrada de la aplicación
"""
from app import create_app

app = create_app()

if __name__ == '__main__':
    # Obtener puerto de la variable de entorno o usar 8080 por defecto
    import os
    port = int(os.environ.get('PORT', 8080))

    app.run(
        host='0.0.0.0',
        port=port,
        debug=app.config['DEBUG']
    )
