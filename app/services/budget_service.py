from decimal import Decimal
from sqlalchemy import func
from app.extensions import db
from app.models import Budget, Category, Transaction
from app.data_structures.hash_table import HashTable


class BudgetService:
    @staticmethod
    def build_hash_table(user_id, month, year):
        table = HashTable()
        budgets = Budget.query.filter_by(user_id=user_id, month=month, year=year).all()

        for budget in budgets:
            spent = BudgetService._get_spent(user_id, budget.category_id, month, year)
            percentage = float(spent / budget.amount * 100) if budget.amount else 0
            table.insert(budget.category_id, {
                'budget_id': budget.id,
                'category_name': budget.category.name if budget.category else '-',
                'limit': budget.amount,
                'spent': spent,
                'remaining': budget.amount - spent,
                'percentage': percentage,
            })
        return table

    @staticmethod
    def _get_spent(user_id, category_id, month, year):
        total = db.session.query(func.coalesce(func.sum(Transaction.amount), 0)).filter(
            Transaction.user_id == user_id,
            Transaction.category_id == category_id,
            Transaction.type == 'expense',
            func.extract('month', Transaction.transaction_date) == month,
            func.extract('year', Transaction.transaction_date) == year,
        ).scalar()
        return Decimal(total or 0)

    @staticmethod
    def get_status(percentage):
        if percentage >= 100:
            return 'over'
        elif percentage >= 80:
            return 'warning'
        return 'normal'

    @staticmethod
    def create_or_update(user_id, category_id, month, year, amount):
        if not category_id or not month or not year:
            raise ValueError('Kategori, bulan, dan tahun wajib dipilih.')

        try:
            amount_decimal = Decimal(str(amount))
        except Exception:
            raise ValueError('Nominal anggaran tidak valid.')
        if amount_decimal <= 0:
            raise ValueError('Anggaran harus lebih besar dari nol.')

        category = Category.query.filter_by(id=category_id, user_id=user_id, type='expense').first()
        if category is None:
            raise ValueError('Kategori pengeluaran tidak ditemukan.')

        existing = Budget.query.filter_by(
            user_id=user_id, category_id=category_id, month=month, year=year
        ).first()

        if existing:
            existing.amount = amount_decimal
            db.session.commit()
            return existing

        budget = Budget(
            user_id=user_id, category_id=category_id,
            month=month, year=year, amount=amount_decimal,
        )
        db.session.add(budget)
        db.session.commit()
        return budget

    @staticmethod
    def delete(user_id, budget_id):
        budget = Budget.query.filter_by(id=budget_id, user_id=user_id).first()
        if budget is None:
            raise ValueError('Anggaran tidak ditemukan.')
        db.session.delete(budget)
        db.session.commit()

    @staticmethod
    def list_for_month(user_id, month, year):
        table = BudgetService.build_hash_table(user_id, month, year)
        items = []
        for category_id, info in table.items():
            items.append({
                'category_id': category_id,
                **info,
                'status': BudgetService.get_status(info['percentage']),
            })
        return items
