"""
Controlador de Asignaciones de Horas
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app
from datetime import datetime
from app.database import db
from app.models.worker import Worker
from app.models.rubro import Rubro
from app.models.assignment import Assignment
from app.controllers.auth import login_required

bp = Blueprint('assignments', __name__, url_prefix='/assignments')


@bp.route('/')
@login_required
def list_assignments():
    """Lista las asignaciones de horas"""
    # Obtener año actual o del query param
    anio = request.args.get('anio', datetime.now().year, type=int)

    # Obtener todos los trabajadores activos
    workers = Worker.query.filter_by(estatus='Activo').order_by(Worker.nombre).all()

    # Obtener todos los rubros
    rubros = Rubro.query.order_by(Rubro.nombre).all()

    # Obtener todas las asignaciones del año
    assignments = Assignment.query.filter_by(anio=anio).all()

    # Crear un diccionario para acceso rápido a asignaciones
    assignment_map = {}
    for assignment in assignments:
        key = f"{assignment.trabajador_id}_{assignment.rubro_id}"
        assignment_map[key] = assignment

    # Calcular horas máximas
    max_hours = current_app.config.get('MAX_WEEKLY_HOURS', 48)

    return render_template(
        'assignments/list.html',
        workers=workers,
        rubros=rubros,
        assignment_map=assignment_map,
        anio=anio,
        max_hours=max_hours
    )


@bp.route('/save', methods=['POST'])
@login_required
def save_assignments():
    """Guarda las asignaciones de horas"""
    try:
        anio = request.form.get('anio', type=int)
        data = request.form.to_dict()

        # Procesar cada asignación
        for key, value in data.items():
            if key.startswith('hours_'):
                # Extraer worker_id y rubro_id del key
                parts = key.replace('hours_', '').split('_')
                if len(parts) != 2:
                    continue

                trabajador_id, rubro_id = parts
                horas = float(value) if value else 0.0

                # Buscar o crear asignación
                assignment = Assignment.query.filter_by(
                    trabajador_id=trabajador_id,
                    rubro_id=rubro_id,
                    anio=anio
                ).first()

                if assignment:
                    # Actualizar horas existentes
                    if horas > 0:
                        assignment.horas = horas
                    else:
                        # Si las horas son 0, eliminar la asignación
                        db.session.delete(assignment)
                else:
                    # Crear nueva asignación solo si hay horas
                    if horas > 0:
                        assignment = Assignment(
                            trabajador_id=trabajador_id,
                            rubro_id=rubro_id,
                            horas=horas,
                            anio=anio
                        )
                        db.session.add(assignment)

        db.session.commit()
        flash('Asignaciones guardadas exitosamente', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al guardar asignaciones: {str(e)}', 'error')

    return redirect(url_for('assignments.list_assignments', anio=anio))


@bp.route('/worker/<string:worker_id>/total')
@login_required
def worker_total_hours(worker_id):
    """API para obtener el total de horas de un trabajador"""
    anio = request.args.get('anio', datetime.now().year, type=int)

    assignments = Assignment.query.filter_by(
        trabajador_id=worker_id,
        anio=anio
    ).all()

    total = sum(a.horas for a in assignments)

    return jsonify({
        'worker_id': worker_id,
        'total_hours': total,
        'max_hours': current_app.config.get('MAX_WEEKLY_HOURS', 48)
    })
