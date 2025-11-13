**GestorTurno**

# Dependencias

- Python: Lenguaje de programación principal
- SQLite: Base de Datos del Proyecto
- Flask: Framework Backend
- Tailwind CSS: framework CSS
- Javascript: Lenguaje de programación de frontend

# Objetivos

- Realizar un aplicativo web de modelo de automatización de control laboral,
  enfocado en la gestión de asignaciones de horario.
- Por el momento, usamos una tabla Excel para llenar la información sobre las
  horas que se le asigna a cada trabajador para el proximo año dependiendo el
  área en el que esta, donde se presenta el total de horas y este tiene un
  limite de H, además un trabajador puede tener varios rubros o solo uno.
- Definir las horas maximas (H) ya que serán de manera semanal.
- Permitir cambiar y añadir nuevos rubos de manera dinámica y las horas del
  proximo año.
- Botones para Eliminar y Confirmar los cambios.
- Añadir botones para agregar nuevos trabajadores, así como también cambiarle
  el estatus de un trabajador (despedido).
- Permitir la carga masiva de datos de trabajadores mediante csv (ID	Nombre
  Puesto	Sueldo	Fecha_Ingreso	Estatus	Correo	Género	Teléfono), por
  ejemplo: T001	Rubén Palomino Cruz	Asesor Comercial	6612.96	23/01/2023
  Activo	rubén.palomino@unmsm.edu.pe	Masculino	954982116
- Permitir la carga masiva de rubros mediante csv (ID	Name), por ejemplo:
  R001 Administración General.
- Permitir la carga masiva de imágenes de los trabajadores, permitiendo la
  subida de una carpeta cuyos elementos son imagenes que tiene de nombre el ID
  del trabajador, por ejemplo `T001.jpg`
- Los puestos de los trabajadores son diferentes de los rubros que se les puede
  asignar.
- Permitir exportar la información de los trabajadores en una tabla Excel
- Permitir exportar una tabla Excel con la distribución de horas por rubro de
  los trabajadores.
- Para los archivos estáticos como fotos de los trabajadores, almacenar
  referencias en la base de datos y los binarios en la carpeta "./uploads".
- Por el momento solo hay rol de usuario de sistema administrador.

# Información importante

- El sistema va a ser usado en Perú, el lenguaje debe ser Español.

# Plan

- Proponer otras tecnologías y dependencias que podemos usar para facilitar
  la construcción del proyecto.
- Documentar el proyecto en README.md, en ese documento ya tengo algunas
  variables de entorno definidas.

    - ENV: Puede ser "development" o "production"
    - SESSION_SECRET: Llave aleatoria para implementar cookies de sesión
    - ADMIN_USERNAME: Usado para popular el primer super admin del sistema
    - ADMIN_EMAIL: Usado para popular el primer super admin del sistema 
    - ADMIN_PASSWORD: Usado para popular el primer super admin del sistema

- Crear un entorno virtual en ./venv
- Usar el puerto 8080
- Armar un Makefile para poder ejecutar el proyecto en modo producción y
  desarrollo (live-reload).
- Documentar el proyecto también en PRESENTACION.md usaremos ese documento para
  armar una presentación no técnica sobre el sistema.

# Estructura del proyecto

- Dividir el proyecto en varios archivos y usar la arquitectura Model, View,
  Controller.

