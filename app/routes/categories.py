from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Category, Transaction

categories_bp = Blueprint('categories', __name__, url_prefix='/categories')


@categories_bp.route('/')
@login_required
def index():
    categories = Category.query.filter_by(user_id=current_user.id).order_by(Category.type, Category.name).all()
    counts = {}
    for cat in categories:
        counts[cat.id] = Transaction.query.filter_by(user_id=current_user.id, category_id=cat.id).count()
    return render_template('categories/index.html', categories=categories, counts=counts)


@categories_bp.route('/create', methods=['POST'])
@login_required
def create():
    name = request.form.get('name', '').strip()
    type_ = request.form.get('type')

    if not name or type_ not in ('income', 'expense'):
        flash('Nama dan jenis kategori wajib diisi dengan benar.', 'danger')
        return redirect(url_for('categories.index'))

    existing = Category.query.filter_by(user_id=current_user.id, name=name, type=type_).first()
    if existing:
        flash('Kategori dengan nama dan jenis yang sama sudah ada.', 'danger')
        return redirect(url_for('categories.index'))

    category = Category(user_id=current_user.id, name=name, type=type_)
    db.session.add(category)
    db.session.commit()
    flash('Kategori berhasil ditambahkan.', 'success')
    return redirect(url_for('categories.index'))


@categories_bp.route('/<int:category_id>/update', methods=['POST'])
@login_required
def update(category_id):
    category = Category.query.filter_by(id=category_id, user_id=current_user.id).first_or_404()
    name = request.form.get('name', '').strip()
    if not name:
        flash('Nama kategori tidak boleh kosong.', 'danger')
        return redirect(url_for('categories.index'))

    category.name = name
    db.session.commit()
    flash('Kategori berhasil diperbarui.', 'success')
    return redirect(url_for('categories.index'))


@categories_bp.route('/<int:category_id>/delete', methods=['POST'])
@login_required
def delete(category_id):
    category = Category.query.filter_by(id=category_id, user_id=current_user.id).first_or_404()

    in_use = Transaction.query.filter_by(category_id=category.id).first() is not None
    if in_use:
        flash('Kategori tidak dapat dihapus karena masih digunakan oleh transaksi.', 'danger')
        return redirect(url_for('categories.index'))

    db.session.delete(category)
    db.session.commit()
    flash('Kategori berhasil dihapus.', 'success')
    return redirect(url_for('categories.index'))
