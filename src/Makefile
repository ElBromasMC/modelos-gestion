.PHONY: help build-css dev clean

help:
	@echo "GestorTurno - Comandos Disponibles"
	@echo ""
	@echo "  make build-css   - Compilar CSS de Tailwind para producción"
	@echo "  make dev         - Ejecutar en modo desarrollo (live-reload)"
	@echo "  make clean       - Limpiar archivos temporales"
	@echo ""

build-css:
	@echo "Compilando CSS de Tailwind..."
	@npm run build:css
	@echo "✓ CSS compilado y minificado"

dev:
	@echo "Iniciando servidor en modo desarrollo..."
	@echo "Ejecutando Tailwind CSS watcher y Flask server..."
	@trap 'kill 0' EXIT; \
	npm run watch:css & \
	export ENV=development && \
	export FLASK_APP=run.py && \
	export FLASK_ENV=development && \
	flask run --host=0.0.0.0 --port=8080 --reload

clean:
	@echo "Limpiando archivos temporales..."
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete
	@find . -type f -name "*.pyo" -delete
	@find . -type f -name "*.pyd" -delete
	@find . -type f -name ".DS_Store" -delete
	@rm -f app/static/css/styles.css
	@echo "✓ Archivos temporales eliminados"

