from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db
from app.models import User, Category

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

DEFAULT_EXPENSE_CATEGORIES = [
    'Makanan', 'Transportasi', 'Pendidikan', 'Belanja', 'Kesehatan',
    'Hiburan', 'Tagihan', 'Tempat Tinggal', 'Lainnya',
]
DEFAULT_INCOME_CATEGORIES = [
    'Gaji', 'Uang Saku', 'Bonus', 'Freelance', 'Bisnis', 'Investasi', 'Lainnya',
]


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        errors = []
        if not name:
            errors.append('Nama tidak boleh kosong.')
        if not email or '@' not in email:
            errors.append('Email tidak valid.')
        if len(password) < 6:
            errors.append('Password minimal 6 karakter.')
        if password != confirm_password:
            errors.append('Konfirmasi password tidak sesuai.')
        if email and User.query.filter_by(email=email).first():
            errors.append('Email sudah terdaftar.')

        if errors:
            for e in errors:
                flash(e, 'danger')
            return render_template('auth/register.html', name=name, email=email)

        user = User(name=name, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.flush()  # dapatkan user.id sebelum commit

        for cat_name in DEFAULT_EXPENSE_CATEGORIES:
            db.session.add(Category(user_id=user.id, name=cat_name, type='expense'))
        for cat_name in DEFAULT_INCOME_CATEGORIES:
            db.session.add(Category(user_id=user.id, name=cat_name, type='income'))

        db.session.commit()
        flash('Registrasi berhasil. Silakan login.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        remember = bool(request.form.get('remember'))

        user = User.query.filter_by(email=email).first()
        if user is None or not user.check_password(password):
            flash('Email atau password salah.', 'danger')
            return render_template('auth/login.html', email=email)

        login_user(user, remember=remember)
        next_page = request.args.get('next')
        return redirect(next_page or url_for('dashboard.index'))

    return render_template('auth/login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Anda telah logout.', 'success')
    return redirect(url_for('auth.login'))
