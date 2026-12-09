from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Category
from app.services.budget_service import BudgetService

budgets_bp = Blueprint('budgets', __name__, url_prefix='/budgets')


@budgets_bp.route('/')
@login_required
def index():
    month = request.args.get('month', date.today().month, type=int)
    year = request.args.get('year', date.today().year, type=int)

    budgets = BudgetService.list_for_month(current_user.id, month, year)
    expense_categories = Category.query.filter_by(user_id=current_user.id, type='expense').all()

    return render_template(
        'budgets/index.html',
        budgets=budgets,
        expense_categories=expense_categories,
        month=month,
        year=year,
    )


@budgets_bp.route('/create', methods=['POST'])
@login_required
def create():
    month = request.form.get('month', type=int)
    year = request.form.get('year', type=int)
    try:
        BudgetService.create_or_update(
            user_id=current_user.id,
            category_id=request.form.get('category_id', type=int),
            month=month,
            year=year,
            amount=request.form.get('amount'),
        )
        flash('Anggaran berhasil disimpan.', 'success')
    except ValueError as e:
        flash(str(e), 'danger')
    return redirect(url_for('budgets.index', month=month, year=year))


@budgets_bp.route('/<int:budget_id>/delete', methods=['POST'])
@login_required
def delete(budget_id):
    try:
        BudgetService.delete(current_user.id, budget_id)
        flash('Anggaran berhasil dihapus.', 'success')
    except ValueError as e:
        flash(str(e), 'danger')
    return redirect(url_for('budgets.index'))
