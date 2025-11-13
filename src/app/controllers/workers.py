"""
Controlador de Trabajadores
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from datetime import datetime
from app.database import db
from app.models.worker import Worker
from app.controllers.auth import login_required

bp = Blueprint('workers', __name__, url_prefix='/workers')


@bp.route('/')
@login_required
def list_workers():
    """Lista todos los trabajadores"""
    estatus_filter = request.args.get('estatus', 'Activo')

    if estatus_filter == 'Todos':
        workers = Worker.query.order_by(Worker.nombre).all()
    else:
        workers = Worker.query.filter_by(estatus=estatus_filter).order_by(Worker.nombre).all()

    return render_template('workers/list.html', workers=workers, estatus_filter=estatus_filter)


@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_worker():
    """Crea un nuevo trabajador"""
    if request.method == 'POST':
        try:
            # Parsear fecha
            fecha_str = request.form.get('fecha_ingreso')
            fecha_ingreso = datetime.strptime(fecha_str, '%Y-%m-%d').date()

            worker = Worker(
                id=request.form.get('id'),
                nombre=request.form.get('nombre'),
                puesto=request.form.get('puesto'),
                sueldo=float(request.form.get('sueldo')),
                fecha_ingreso=fecha_ingreso,
                estatus=request.form.get('estatus', 'Activo'),
                correo=request.form.get('correo'),
                genero=request.form.get('genero'),
                telefono=request.form.get('telefono')
            )

            db.session.add(worker)
            db.session.commit()

            flash(f'Trabajador {worker.nombre} creado exitosamente', 'success')
            return redirect(url_for('workers.list_workers'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear trabajador: {str(e)}', 'error')

    return render_template('workers/form.html', worker=None)


@bp.route('/edit/<string:worker_id>', methods=['GET', 'POST'])
@login_required
def edit_worker(worker_id):
    """Edita un trabajador existente"""
    worker = Worker.query.get_or_404(worker_id)

    if request.method == 'POST':
        try:
            # Parsear fecha
            fecha_str = request.form.get('fecha_ingreso')
            fecha_ingreso = datetime.strptime(fecha_str, '%Y-%m-%d').date()

            worker.nombre = request.form.get('nombre')
            worker.puesto = request.form.get('puesto')
            worker.sueldo = float(request.form.get('sueldo'))
            worker.fecha_ingreso = fecha_ingreso
            worker.estatus = request.form.get('estatus')
            worker.correo = request.form.get('correo')
            worker.genero = request.form.get('genero')
            worker.telefono = request.form.get('telefono')

            db.session.commit()

            flash(f'Trabajador {worker.nombre} actualizado exitosamente', 'success')
            return redirect(url_for('workers.list_workers'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar trabajador: {str(e)}', 'error')

    return render_template('workers/form.html', worker=worker)


@bp.route('/delete/<string:worker_id>', methods=['POST'])
@login_required
def delete_worker(worker_id):
    """Elimina un trabajador"""
    try:
        worker = Worker.query.get_or_404(worker_id)
        nombre = worker.nombre

        db.session.delete(worker)
        db.session.commit()

        flash(f'Trabajador {nombre} eliminado exitosamente', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar trabajador: {str(e)}', 'error')

    return redirect(url_for('workers.list_workers'))


@bp.route('/change_status/<string:worker_id>/<string:new_status>', methods=['POST'])
@login_required
def change_status(worker_id, new_status):
    """Cambia el estatus de un trabajador"""
    try:
        worker = Worker.query.get_or_404(worker_id)
        worker.estatus = new_status

        db.session.commit()

        flash(f'Estatus de {worker.nombre} cambiado a {new_status}', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al cambiar estatus: {str(e)}', 'error')

    return redirect(url_for('workers.list_workers'))
