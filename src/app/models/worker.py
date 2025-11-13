"""
Modelo de Trabajador
"""
from datetime import datetime
from app.database import db


class Worker(db.Model):
    """Modelo para los trabajadores"""

    __tablename__ = 'workers'

    id = db.Column(db.String(10), primary_key=True)  # ID tipo T001
    nombre = db.Column(db.String(200), nullable=False)
    puesto = db.Column(db.String(100), nullable=False)
    sueldo = db.Column(db.Float, nullable=False)
    fecha_ingreso = db.Column(db.Date, nullable=False)
    estatus = db.Column(db.String(20), nullable=False, default='Activo')  # Activo, Despedido
    correo = db.Column(db.String(120), unique=True, nullable=False)
    genero = db.Column(db.String(20))
    telefono = db.Column(db.String(20))
    foto_path = db.Column(db.String(255))  # Ruta a la foto en uploads/
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relación con asignaciones
    asignaciones = db.relationship('Assignment', back_populates='trabajador', cascade='all, delete-orphan')

    def get_total_hours(self):
        """
        Calcula el total de horas asignadas al trabajador

        Returns:
            float: Total de horas asignadas
        """
        return sum(asignacion.horas for asignacion in self.asignaciones)

    def to_dict(self):
        """
        Convierte el trabajador a un diccionario

        Returns:
            dict: Diccionario con los datos del trabajador
        """
        return {
            'id': self.id,
            'nombre': self.nombre,
            'puesto': self.puesto,
            'sueldo': self.sueldo,
            'fecha_ingreso': self.fecha_ingreso.strftime('%d/%m/%Y') if self.fecha_ingreso else None,
            'estatus': self.estatus,
            'correo': self.correo,
            'genero': self.genero,
            'telefono': self.telefono,
            'foto_path': self.foto_path,
            'total_horas': self.get_total_hours()
        }

    def __repr__(self):
        return f'<Worker {self.id} - {self.nombre}>'
