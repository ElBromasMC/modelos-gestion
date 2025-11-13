# GestorTurno

Sistema web de gestión de asignaciones de horario laboral desarrollado para empresas en Perú.

## Descripción

GestorTurno es una aplicación web que automatiza el control laboral enfocado en la gestión de asignaciones de horario. Permite gestionar trabajadores, rubros (áreas de trabajo) y asignar horas semanales a cada trabajador por rubro, con control de límites de horas máximas.

## Características Principales

- **Gestión de Trabajadores**: Crear, editar, eliminar y cambiar estatus de trabajadores
- **Gestión de Rubros**: Administrar áreas de trabajo o rubros
- **Asignación de Horas**: Asignar horas semanales a trabajadores por rubro con validación de límites
- **Carga Masiva**: Importar trabajadores, rubros e imágenes mediante archivos CSV
- **Exportación**: Exportar datos de trabajadores y asignaciones a Excel
- **Autenticación**: Sistema de login para administradores
- **Interfaz Moderna**: UI responsive con Tailwind CSS

## Tecnologías

- **Backend**: Python 3.13, Flask 3.1.0
- **Base de Datos**: SQLite
- **Frontend**: HTML5, Tailwind CSS 3.4.1, JavaScript
- **ORM**: SQLAlchemy
- **Servidor WSGI**: Waitress (producción)
- **Archivos Excel**: openpyxl
- **Imágenes**: Pillow
- **Build Tools**: npm, Tailwind CSS CLI

## Instalación

### Requisitos Previos

- Python 3.13 o superior
- pip (gestor de paquetes de Python)
- Node.js y npm (para Tailwind CSS)

### Pasos de Instalación

1. Clonar el repositorio:
```bash
git clone <repository-url>
cd gestorturno
```

2. Crear y activar entorno virtual:
```bash
python3 -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate     # En Windows
```

3. Instalar dependencias de Python:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Instalar dependencias de npm:
```bash
npm install
```

5. Compilar CSS inicial:
```bash
npm run build:css
```

6. Crear archivo de variables de entorno:
```bash
cp .env.example .env
```

7. Editar el archivo `.env` con tus configuraciones

## Uso

**IMPORTANTE:** Asegúrate de tener activado el entorno virtual antes de ejecutar los comandos:
```bash
source venv/bin/activate  # En Linux/Mac
venv\Scripts\activate     # En Windows
```

### Modo Desarrollo (con live-reload)

```bash
make dev
```

Este comando inicia simultáneamente:
- El watcher de Tailwind CSS (compila automáticamente al detectar cambios)
- El servidor Flask con live-reload

La aplicación estará disponible en `http://localhost:8080`

### Modo Producción

Para producción, primero compila el CSS y luego ejecuta el servidor con Waitress (servidor WSGI):

```bash
make build-css
export ENV=production
python run.py
```

El servidor usará automáticamente **Waitress** en modo producción (4 threads), proporcionando un servidor WSGI robusto y adecuado para producción.

### Otros Comandos

```bash
make help       # Ver todos los comandos disponibles
make build-css  # Compilar CSS de Tailwind para producción
make clean      # Limpiar archivos temporales
```

## Variables de Entorno

- **ENV**: Puede ser "development" o "production"
- **SESSION_SECRET**: Llave aleatoria para implementar cookies de sesión
- **ADMIN_USERNAME**: Usuario del primer super admin del sistema
- **ADMIN_EMAIL**: Email del primer super admin del sistema
- **ADMIN_PASSWORD**: Contraseña del primer super admin del sistema
- **MAX_WEEKLY_HOURS**: Horas máximas semanales permitidas (por defecto: 48)

## Estructura del Proyecto

```
gestorturno/
├── app/
│   ├── __init__.py           # Inicialización de Flask
│   ├── database.py           # Configuración de base de datos
│   ├── models/               # Modelos de datos
│   │   ├── admin.py
│   │   ├── worker.py
│   │   ├── rubro.py
│   │   └── assignment.py
│   ├── controllers/          # Controladores (Blueprint)
│   │   ├── auth.py
│   │   ├── workers.py
│   │   ├── rubros.py
│   │   ├── assignments.py
│   │   └── uploads.py
│   ├── templates/            # Templates HTML
│   │   ├── base.html
│   │   ├── auth/
│   │   ├── workers/
│   │   ├── rubros/
│   │   ├── assignments/
│   │   └── uploads/
│   ├── static/               # Archivos estáticos
│   │   ├── css/
│   │   │   ├── input.css     # CSS de entrada Tailwind
│   │   │   └── styles.css    # CSS compilado (generado)
│   │   ├── js/
│   │   └── img/
│   └── utils/                # Utilidades
├── uploads/                  # Archivos subidos (fotos)
├── instance/                 # Base de datos SQLite
├── venv/                     # Entorno virtual Python
├── node_modules/             # Dependencias npm
├── config.py                 # Configuración de la app
├── run.py                    # Punto de entrada
├── requirements.txt          # Dependencias Python
├── package.json              # Dependencias npm
├── tailwind.config.js        # Configuración Tailwind CSS
├── Makefile                  # Comandos de automatización
├── .env.example              # Ejemplo de variables de entorno
└── README.md                 # Este archivo
```

## Formato de Archivos CSV

### Trabajadores (separados por comas o tabuladores)
```
ID,Nombre,Puesto,Sueldo,Fecha_Ingreso,Estatus,Correo,Género,Teléfono
T001,Juan Pérez,Asesor Comercial,5000.00,23/01/2023,Activo,juan.perez@empresa.pe,Masculino,999888777
```

**Formatos de fecha aceptados:** DD/MM/YYYY, MM/DD/YYYY, YYYY-MM-DD

### Rubros (separados por comas o tabuladores)
```
ID,Name
R001,Administración General
R002,Ventas
```

### Imágenes de Trabajadores
- Subir archivos con el nombre del ID del trabajador
- Ejemplo: `T001.jpg`, `T002.png`
- Formatos soportados: PNG, JPG, JPEG, GIF

## Credenciales por Defecto

Al iniciar por primera vez, se crea un usuario administrador con las credenciales configuradas en las variables de entorno:

- Usuario: `admin` (configurable con ADMIN_USERNAME)
- Contraseña: `admin123` (configurable con ADMIN_PASSWORD)

**¡IMPORTANTE!** Cambiar estas credenciales en producción.

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto es de código abierto.

## Soporte

Para reportar bugs o solicitar features, por favor abre un issue en el repositorio.

