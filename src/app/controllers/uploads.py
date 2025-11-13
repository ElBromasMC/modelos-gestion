"""
Controlador de Cargas Masivas
"""
import os
import csv
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_file
from werkzeug.utils import secure_filename
from openpyxl import Workbook
from io import BytesIO
from app.database import db
from app.models.worker import Worker
from app.models.rubro import Rubro
from app.models.assignment import Assignment
from app.controllers.auth import login_required

bp = Blueprint('uploads', __name__, url_prefix='/uploads')


def allowed_file(filename, allowed_extensions):
    """Verifica si la extensión del archivo es permitida"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions


@bp.route('/')
@login_required
def upload_page():
    """Página de carga masiva"""
    return render_template('uploads/index.html')


@bp.route('/workers/csv', methods=['POST'])
@login_required
def upload_workers_csv():
    """Carga masiva de trabajadores desde CSV"""
    if 'file' not in request.files:
        flash('No se seleccionó ningún archivo', 'error')
        return redirect(url_for('uploads.upload_page'))

    file = request.files['file']

    if file.filename == '':
        flash('No se seleccionó ningún archivo', 'error')
        return redirect(url_for('uploads.upload_page'))

    if not allowed_file(file.filename, {'csv'}):
        flash('Solo se permiten archivos CSV', 'error')
        return redirect(url_for('uploads.upload_page'))

    try:
        # Leer CSV - utf-8-sig elimina BOM si existe
        stream = file.stream.read().decode('utf-8-sig')

        # Detectar delimitador (tabulador o coma)
        lines = stream.splitlines()
        first_line = lines[0] if lines else ''
        delimiter = '\t' if '\t' in first_line else ','

        csv_data = csv.DictReader(lines, delimiter=delimiter)

        # Convertir a lista para poder iterar múltiples veces
        rows_list = list(csv_data)

        count = 0
        errors = []
        row_num = 1

        for row in rows_list:
            row_num += 1
            try:
                # Obtener y validar ID
                worker_id = row.get('ID', '').strip()

                if not worker_id:
                    raise ValueError(f"ID vacío. Columnas: {list(row.keys())}")

                # Parsear fecha (intentar múltiples formatos)
                fecha_str = row.get('Fecha_Ingreso', '').strip()
                fecha_ingreso = None

                # Intentar formato DD/MM/YYYY
                for fmt in ['%d/%m/%Y', '%m/%d/%Y', '%Y-%m-%d', '%d-%m-%Y']:
                    try:
                        fecha_ingreso = datetime.strptime(fecha_str, fmt).date()
                        break
                    except ValueError:
                        continue

                if not fecha_ingreso:
                    raise ValueError(f"Formato de fecha inválido: {fecha_str}")

                # Verificar si el trabajador ya existe
                worker = Worker.query.get(worker_id)

                if worker:
                    # Actualizar trabajador existente
                    worker.nombre = row.get('Nombre', '').strip()
                    worker.puesto = row.get('Puesto', '').strip()
                    worker.sueldo = float(row.get('Sueldo', 0))
                    worker.fecha_ingreso = fecha_ingreso
                    worker.estatus = row.get('Estatus', 'Activo').strip()
                    worker.correo = row.get('Correo', '').strip()
                    worker.genero = row.get('Género', '').strip()
                    worker.telefono = row.get('Teléfono', '').strip()
                else:
                    # Crear nuevo trabajador
                    worker = Worker(
                        id=worker_id,
                        nombre=row.get('Nombre', '').strip(),
                        puesto=row.get('Puesto', '').strip(),
                        sueldo=float(row.get('Sueldo', 0)),
                        fecha_ingreso=fecha_ingreso,
                        estatus=row.get('Estatus', 'Activo').strip(),
                        correo=row.get('Correo', '').strip(),
                        genero=row.get('Género', '').strip(),
                        telefono=row.get('Teléfono', '').strip()
                    )
                    db.session.add(worker)

                # Hacer commit después de cada trabajador para evitar rollback total
                try:
                    db.session.commit()
                    count += 1
                except Exception as commit_error:
                    db.session.rollback()
                    if 'UNIQUE constraint failed: workers.correo' in str(commit_error):
                        errors.append(f"Fila {row_num} ({worker_id}): Correo duplicado - {row.get('Correo', '')}")
                    else:
                        errors.append(f"Fila {row_num} ({worker_id}): {str(commit_error)}")

            except Exception as e:
                db.session.rollback()
                errors.append(f"Fila {row_num}: {str(e)}")

        # Remover mensajes de debug antes del resumen final
        if errors:
            flash(f'Se cargaron {count} trabajadores. Errores en {len(errors)} filas: {"; ".join(errors[:10])}', 'warning')
        else:
            flash(f'Se cargaron {count} trabajadores exitosamente', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al procesar CSV: {str(e)}', 'error')

    return redirect(url_for('uploads.upload_page'))


@bp.route('/rubros/csv', methods=['POST'])
@login_required
def upload_rubros_csv():
    """Carga masiva de rubros desde CSV"""
    if 'file' not in request.files:
        flash('No se seleccionó ningún archivo', 'error')
        return redirect(url_for('uploads.upload_page'))

    file = request.files['file']

    if file.filename == '':
        flash('No se seleccionó ningún archivo', 'error')
        return redirect(url_for('uploads.upload_page'))

    if not allowed_file(file.filename, {'csv'}):
        flash('Solo se permiten archivos CSV', 'error')
        return redirect(url_for('uploads.upload_page'))

    try:
        # Leer CSV - utf-8-sig elimina BOM si existe
        stream = file.stream.read().decode('utf-8-sig')

        # Detectar delimitador (tabulador o coma)
        lines = stream.splitlines()
        first_line = lines[0] if lines else ''
        delimiter = '\t' if '\t' in first_line else ','

        csv_data = csv.DictReader(lines, delimiter=delimiter)

        # Convertir a lista
        rows_list = list(csv_data)

        count = 0
        errors = []
        row_num = 1

        for row in rows_list:
            row_num += 1
            try:
                rubro_id = row.get('ID', '').strip()
                rubro_name = row.get('Name', '').strip()

                # Validar ID
                if not rubro_id:
                    raise ValueError(f"ID vacío. Columnas: {list(row.keys())}")

                # Verificar si el rubro ya existe
                rubro = Rubro.query.get(rubro_id)

                if rubro:
                    # Actualizar rubro existente
                    rubro.nombre = rubro_name
                else:
                    # Crear nuevo rubro
                    rubro = Rubro(
                        id=rubro_id,
                        nombre=rubro_name
                    )
                    db.session.add(rubro)

                # Hacer commit después de cada rubro para evitar rollback total
                try:
                    db.session.commit()
                    count += 1
                except Exception as commit_error:
                    db.session.rollback()
                    if 'UNIQUE constraint failed: rubros.nombre' in str(commit_error):
                        errors.append(f"Fila {row_num} ({rubro_id}): Nombre duplicado - {rubro_name}")
                    else:
                        errors.append(f"Fila {row_num} ({rubro_id}): {str(commit_error)}")

            except Exception as e:
                db.session.rollback()
                errors.append(f"Fila {row_num}: {str(e)}")

        if errors:
            flash(f'Se cargaron {count} rubros. Errores en {len(errors)} filas: {"; ".join(errors[:10])}', 'warning')
        else:
            flash(f'Se cargaron {count} rubros exitosamente', 'success')

    except Exception as e:
        db.session.rollback()
        flash(f'Error al procesar CSV: {str(e)}', 'error')

    return redirect(url_for('uploads.upload_page'))


@bp.route('/workers/images', methods=['POST'])
@login_required
def upload_worker_images():
    """Carga masiva de imágenes de trabajadores"""
    if 'files' not in request.files:
        flash('No se seleccionaron archivos', 'error')
        return redirect(url_for('uploads.upload_page'))

    files = request.files.getlist('files')

    if not files or files[0].filename == '':
        flash('No se seleccionaron archivos', 'error')
        return redirect(url_for('uploads.upload_page'))

    count = 0
    errors = []

    for file in files:
        if file and allowed_file(file.filename, {'png', 'jpg', 'jpeg', 'gif'}):
            try:
                # Obtener ID del trabajador desde el nombre del archivo (ej: T001.jpg)
                filename = secure_filename(file.filename)
                worker_id = os.path.splitext(filename)[0]

                # Verificar si el trabajador existe
                worker = Worker.query.get(worker_id)

                if worker:
                    # Guardar archivo
                    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                    file.save(filepath)

                    # Actualizar ruta de foto en el trabajador
                    worker.foto_path = filename
                    count += 1
                else:
                    errors.append(f"Trabajador {worker_id} no encontrado")

            except Exception as e:
                errors.append(f"Error al subir {file.filename}: {str(e)}")

    db.session.commit()

    if errors:
        flash(f'Se cargaron {count} imágenes con algunos errores: {"; ".join(errors[:5])}', 'warning')
    else:
        flash(f'Se cargaron {count} imágenes exitosamente', 'success')

    return redirect(url_for('uploads.upload_page'))


@bp.route('/export/workers')
@login_required
def export_workers():
    """Exporta la lista de trabajadores a Excel"""
    try:
        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "Trabajadores"

        # Encabezados
        headers = ['ID', 'Nombre', 'Puesto', 'Sueldo', 'Fecha Ingreso', 'Estatus', 'Correo', 'Género', 'Teléfono']
        ws.append(headers)

        # Datos
        workers = Worker.query.order_by(Worker.nombre).all()
        for worker in workers:
            ws.append([
                worker.id,
                worker.nombre,
                worker.puesto,
                worker.sueldo,
                worker.fecha_ingreso.strftime('%d/%m/%Y') if worker.fecha_ingreso else '',
                worker.estatus,
                worker.correo,
                worker.genero,
                worker.telefono
            ])

        # Guardar en BytesIO
        output = BytesIO()
        wb.save(output)
        output.seek(0)

        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'trabajadores_{datetime.now().strftime("%Y%m%d")}.xlsx'
        )

    except Exception as e:
        flash(f'Error al exportar trabajadores: {str(e)}', 'error')
        return redirect(url_for('workers.list_workers'))


@bp.route('/export/assignments')
@login_required
def export_assignments():
    """Exporta la distribución de horas por rubro a Excel"""
    try:
        anio = request.args.get('anio', datetime.now().year, type=int)

        # Crear workbook
        wb = Workbook()
        ws = wb.active
        ws.title = f"Asignaciones {anio}"

        # Obtener rubros
        rubros = Rubro.query.order_by(Rubro.nombre).all()

        # Encabezados
        headers = ['ID', 'Nombre', 'Puesto'] + [rubro.nombre for rubro in rubros] + ['Total']
        ws.append(headers)

        # Datos
        workers = Worker.query.filter_by(estatus='Activo').order_by(Worker.nombre).all()

        for worker in workers:
            row = [worker.id, worker.nombre, worker.puesto]

            # Obtener asignaciones del trabajador
            assignments = Assignment.query.filter_by(trabajador_id=worker.id, anio=anio).all()
            assignment_map = {a.rubro_id: a.horas for a in assignments}

            # Agregar horas por rubro
            total_horas = 0
            for rubro in rubros:
                horas = assignment_map.get(rubro.id, 0)
                row.append(horas)
                total_horas += horas

            row.append(total_horas)
            ws.append(row)

        # Guardar en BytesIO
        output = BytesIO()
        wb.save(output)
        output.seek(0)

        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'asignaciones_{anio}_{datetime.now().strftime("%Y%m%d")}.xlsx'
        )

    except Exception as e:
        flash(f'Error al exportar asignaciones: {str(e)}', 'error')
        return redirect(url_for('assignments.list_assignments'))
