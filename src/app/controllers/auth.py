"""
Controlador de Autenticación
"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from functools import wraps
from app.database import db
from app.models.admin import Admin

bp = Blueprint('auth', __name__, url_prefix='/auth')


def login_required(f):
    """
    Decorador para proteger rutas que requieren autenticación

    Args:
        f: Función a decorar

    Returns:
        Función decorada
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """Ruta de inicio de sesión"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        admin = Admin.query.filter_by(username=username).first()

        if admin and admin.check_password(password):
            session['admin_id'] = admin.id
            session['admin_username'] = admin.username
            flash('Inicio de sesión exitoso', 'success')
            return redirect(url_for('workers.list_workers'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')

    return render_template('auth/login.html')


@bp.route('/logout')
def logout():
    """Ruta de cierre de sesión"""
    session.clear()
    flash('Sesión cerrada exitosamente', 'success')
    return redirect(url_for('auth.login'))
