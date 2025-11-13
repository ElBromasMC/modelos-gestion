"""
Modelo de Rubro (Área de trabajo)
"""
from datetime import datetime
from app.database import db


class Rubro(db.Model):
    """Modelo para los rubros o áreas de trabajo"""

    __tablename__ = 'rubros'

    id = db.Column(db.String(10), primary_key=True)  # ID tipo R001
    nombre = db.Column(db.String(200), nullable=False, unique=True)
    descripcion = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relación con asignaciones
    asignaciones = db.relationship('Assignment', back_populates='rubro', cascade='all, delete-orphan')

    def to_dict(self):
        """
        Convierte el rubro a un diccionario

        Returns:
            dict: Diccionario con los datos del rubro
        """
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion
        }

    def __repr__(self):
        return f'<Rubro {self.id} - {self.nombre}>'
