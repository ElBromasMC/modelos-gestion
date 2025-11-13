"""
Modelo de Asignación de Horas por Rubro
"""
from datetime import datetime
from app.database import db


class Assignment(db.Model):
    """Modelo para las asignaciones de horas a trabajadores por rubro"""

    __tablename__ = 'assignments'

    id = db.Column(db.Integer, primary_key=True)
    trabajador_id = db.Column(db.String(10), db.ForeignKey('workers.id'), nullable=False)
    rubro_id = db.Column(db.String(10), db.ForeignKey('rubros.id'), nullable=False)
    horas = db.Column(db.Float, nullable=False, default=0.0)
    anio = db.Column(db.Integer, nullable=False)  # Año para el que se asignan las horas
    notas = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relaciones
    trabajador = db.relationship('Worker', back_populates='asignaciones')
    rubro = db.relationship('Rubro', back_populates='asignaciones')

    # Constraint único: un trabajador no puede tener dos asignaciones al mismo rubro en el mismo año
    __table_args__ = (
        db.UniqueConstraint('trabajador_id', 'rubro_id', 'anio', name='unique_assignment'),
    )

    def to_dict(self):
        """
        Convierte la asignación a un diccionario

        Returns:
            dict: Diccionario con los datos de la asignación
        """
        return {
            'id': self.id,
            'trabajador_id': self.trabajador_id,
            'trabajador_nombre': self.trabajador.nombre if self.trabajador else None,
            'rubro_id': self.rubro_id,
            'rubro_nombre': self.rubro.nombre if self.rubro else None,
            'horas': self.horas,
            'anio': self.anio,
            'notas': self.notas
        }

    def __repr__(self):
        return f'<Assignment {self.trabajador_id} - {self.rubro_id} ({self.horas}h)>'
