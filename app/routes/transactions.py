from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Category, Transaction
from app.services.transaction_service import TransactionService
from app.algorithms.sorting import merge_sort, insertion_sort

transactions_bp = Blueprint('transactions', __name__, url_prefix='/transactions')


@transactions_bp.route('/')
@login_required
def index():
    query = Transaction.query.filter_by(user_id=current_user.id)

    type_filter = request.args.get('type', '')
    category_filter = request.args.get('category_id', type=int)
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    sort_by = request.args.get('sort_by', 'date')
    order = request.args.get('order', 'desc')
    algorithm = request.args.get('algorithm', 'merge')

    if type_filter in ('income', 'expense'):
        query = query.filter(Transaction.type == type_filter)
    if category_filter:
        query = query.filter(Transaction.category_id == category_filter)
    if start_date:
        query = query.filter(Transaction.transaction_date >= start_date)
    if end_date:
        query = query.filter(Transaction.transaction_date <= end_date)

    transactions = query.all()

    key_map = {
        'date': lambda t: t.transaction_date,
        'amount': lambda t: t.amount,
    }
    key_func = key_map.get(sort_by, key_map['date'])
    descending = order == 'desc'

    sorter = insertion_sort if algorithm == 'insertion' else merge_sort
    transactions = sorter(transactions, key_func, descending)

    categories = Category.query.filter_by(user_id=current_user.id).all()

    return render_template(
        'transactions/index.html',
        transactions=transactions,
        categories=categories,
        type_filter=type_filter,
        category_filter=category_filter,
        start_date=start_date,
        end_date=end_date,
        sort_by=sort_by,
        order=order,
        algorithm=algorithm,
    )


@transactions_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    categories = Category.query.filter_by(user_id=current_user.id).all()

    if request.method == 'POST':
        try:
            transaction_date = datetime.strptime(request.form.get('transaction_date'), '%Y-%m-%d').date()
            TransactionService.create(
                user_id=current_user.id,
                description=request.form.get('description', ''),
                type_=request.form.get('type'),
                category_id=request.form.get('category_id', type=int),
                amount=request.form.get('amount'),
                transaction_date=transaction_date,
                note=request.form.get('note'),
            )
            flash('Transaksi berhasil ditambahkan.', 'success')
            return redirect(url_for('transactions.index'))
        except ValueError as e:
            flash(str(e), 'danger')
        except Exception:
            flash('Terjadi kesalahan saat menyimpan transaksi.', 'danger')

    return render_template('transactions/form.html', categories=categories, transaction=None)


@transactions_bp.route('/<int:transaction_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(transaction_id):
    transaction = Transaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    categories = Category.query.filter_by(user_id=current_user.id).all()

    if request.method == 'POST':
        try:
            transaction_date = datetime.strptime(request.form.get('transaction_date'), '%Y-%m-%d').date()
            TransactionService.update(
                user_id=current_user.id,
                transaction_id=transaction_id,
                description=request.form.get('description'),
                category_id=request.form.get('category_id', type=int),
                amount=request.form.get('amount'),
                transaction_date=transaction_date,
                note=request.form.get('note'),
            )
            flash('Transaksi berhasil diperbarui.', 'success')
            return redirect(url_for('transactions.index'))
        except ValueError as e:
            flash(str(e), 'danger')

    return render_template('transactions/form.html', categories=categories, transaction=transaction)


@transactions_bp.route('/<int:transaction_id>/delete', methods=['POST'])
@login_required
def delete(transaction_id):
    try:
        TransactionService.delete(current_user.id, transaction_id)
        flash('Transaksi berhasil dihapus.', 'success')
    except ValueError as e:
        flash(str(e), 'danger')
    return redirect(url_for('transactions.index'))
