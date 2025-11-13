"""
Controlador de Rubros
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.database import db
from app.models.rubro import Rubro
from app.controllers.auth import login_required

bp = Blueprint('rubros', __name__, url_prefix='/rubros')


@bp.route('/')
@login_required
def list_rubros():
    """Lista todos los rubros"""
    rubros = Rubro.query.order_by(Rubro.nombre).all()
    return render_template('rubros/list.html', rubros=rubros)


@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_rubro():
    """Crea un nuevo rubro"""
    if request.method == 'POST':
        try:
            rubro = Rubro(
                id=request.form.get('id'),
                nombre=request.form.get('nombre'),
                descripcion=request.form.get('descripcion')
            )

            db.session.add(rubro)
            db.session.commit()

            flash(f'Rubro {rubro.nombre} creado exitosamente', 'success')
            return redirect(url_for('rubros.list_rubros'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear rubro: {str(e)}', 'error')

    return render_template('rubros/form.html', rubro=None)


@bp.route('/edit/<string:rubro_id>', methods=['GET', 'POST'])
@login_required
def edit_rubro(rubro_id):
    """Edita un rubro existente"""
    rubro = Rubro.query.get_or_404(rubro_id)

    if request.method == 'POST':
        try:
            rubro.nombre = request.form.get('nombre')
            rubro.descripcion = request.form.get('descripcion')

            db.session.commit()

            flash(f'Rubro {rubro.nombre} actualizado exitosamente', 'success')
            return redirect(url_for('rubros.list_rubros'))

        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar rubro: {str(e)}', 'error')

    return render_template('rubros/form.html', rubro=rubro)


@bp.route('/delete/<string:rubro_id>', methods=['POST'])
@login_required
def delete_rubro(rubro_id):
    """Elimina un rubro"""
    try:
        rubro = Rubro.query.get_or_404(rubro_id)
        nombre = rubro.nombre

        db.session.delete(rubro)
        db.session.commit()

        flash(f'Rubro {nombre} eliminado exitosamente', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar rubro: {str(e)}', 'error')

    return redirect(url_for('rubros.list_rubros'))


@bp.route('/api/list')
@login_required
def api_list_rubros():
    """API para obtener lista de rubros (usado en asignaciones)"""
    rubros = Rubro.query.order_by(Rubro.nombre).all()
    return jsonify([rubro.to_dict() for rubro in rubros])
