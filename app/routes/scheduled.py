from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Category
from app.services.scheduled_service import ScheduledService

scheduled_bp = Blueprint('scheduled', __name__, url_prefix='/scheduled')


@scheduled_bp.route('/')
@login_required
def index():
    queue = ScheduledService.build_queue(current_user.id)
    pending_queue = queue.to_list()
    all_scheduled = ScheduledService.list_all(current_user.id)
    expense_categories = Category.query.filter_by(user_id=current_user.id, type='expense').all()

    return render_template(
        'scheduled/index.html',
        pending_queue=pending_queue,
        all_scheduled=all_scheduled,
        expense_categories=expense_categories,
        queue_size=queue.size(),
        front=queue.peek(),
    )


@scheduled_bp.route('/create', methods=['POST'])
@login_required
def create():
    try:
        scheduled_date = datetime.strptime(request.form.get('scheduled_date'), '%Y-%m-%d').date()
        ScheduledService.create(
            user_id=current_user.id,
            description=request.form.get('description', ''),
            category_id=request.form.get('category_id', type=int),
            amount=request.form.get('amount'),
            scheduled_date=scheduled_date,
        )
        flash('Transaksi terjadwal berhasil ditambahkan ke antrean (Enqueue).', 'success')
    except ValueError as e:
        flash(str(e), 'danger')
    return redirect(url_for('scheduled.index'))


@scheduled_bp.route('/process-next', methods=['POST'])
@login_required
def process_next():
    try:
        result = ScheduledService.process_next(current_user.id)
        if result is None:
            flash('Tidak ada transaksi terjadwal yang menunggu diproses.', 'warning')
        else:
            flash(f'Transaksi "{result.description}" berhasil diproses (Dequeue).', 'success')
    except Exception:
        flash('Terjadi kesalahan saat memproses transaksi.', 'danger')
    return redirect(url_for('scheduled.index'))


@scheduled_bp.route('/<int:scheduled_id>/cancel', methods=['POST'])
@login_required
def cancel(scheduled_id):
    try:
        ScheduledService.cancel(current_user.id, scheduled_id)
        flash('Transaksi terjadwal berhasil dibatalkan.', 'success')
    except ValueError as e:
        flash(str(e), 'danger')
    return redirect(url_for('scheduled.index'))
