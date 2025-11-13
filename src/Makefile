.PHONY: help install install-npm build-css dev prod clean test

help:
	@echo "GestorTurno - Comandos Disponibles"
	@echo ""
	@echo "  make install     - Instalar dependencias Python y npm"
	@echo "  make install-npm - Instalar solo dependencias npm"
	@echo "  make build-css   - Compilar CSS de Tailwind para producción"
	@echo "  make dev         - Ejecutar en modo desarrollo (live-reload)"
	@echo "  make prod        - Ejecutar en modo producción"
	@echo "  make clean       - Limpiar archivos temporales"
	@echo "  make test        - Ejecutar pruebas"
	@echo ""

install:
	@echo "Instalando dependencias Python..."
	@if [ ! -d "venv" ]; then python3 -m venv venv; fi
	@venv/bin/pip install --upgrade pip
	@venv/bin/pip install -r requirements.txt
	@echo "✓ Dependencias Python instaladas"
	@echo ""
	@echo "Instalando dependencias npm..."
	@npm install
	@echo "✓ Dependencias npm instaladas"
	@echo ""
	@echo "Compilando CSS inicial..."
	@npm run build:css
	@echo "✓ CSS compilado"

install-npm:
	@echo "Instalando dependencias npm..."
	@npm install
	@echo "✓ Dependencias npm instaladas"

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
	venv/bin/flask run --host=0.0.0.0 --port=8080 --reload

prod:
	@echo "Compilando CSS para producción..."
	@npm run build:css
	@echo "✓ CSS compilado"
	@echo ""
	@echo "Iniciando servidor en modo producción..."
	@export ENV=production && \
	venv/bin/python run.py

clean:
	@echo "Limpiando archivos temporales..."
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete
	@find . -type f -name "*.pyo" -delete
	@find . -type f -name "*.pyd" -delete
	@find . -type f -name ".DS_Store" -delete
	@rm -f app/static/css/styles.css
	@echo "✓ Archivos temporales eliminados"

test:
	@echo "Ejecutando pruebas..."
	@venv/bin/python -m pytest tests/ -v

setup-env:
	@if [ ! -f ".env" ]; then \
		echo "Creando archivo .env desde .env.example..."; \
		cp .env.example .env; \
		echo "✓ Archivo .env creado. Por favor, configura tus variables de entorno."; \
	else \
		echo "El archivo .env ya existe."; \
	fi
