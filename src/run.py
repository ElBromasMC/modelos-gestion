"""
Punto de entrada de la aplicación
"""
import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    # Obtener puerto de la variable de entorno o usar 8080 por defecto
    port = int(os.environ.get('PORT', 8080))
    env = os.environ.get('ENV', 'development')

    if env == 'production':
        # Usar Waitress para producción
        from waitress import serve
        print(f'Iniciando servidor de producción en http://0.0.0.0:{port}')
        serve(app, host='0.0.0.0', port=port, threads=4)
    else:
        # Usar servidor de desarrollo de Flask
        app.run(
            host='0.0.0.0',
            port=port,
            debug=app.config['DEBUG']
        )
