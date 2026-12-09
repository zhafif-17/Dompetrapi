from datetime import date, timedelta
from decimal import Decimal
from calendar import monthrange
from sqlalchemy import func
from app.extensions import db
from app.models import Transaction, Category


class ReportService:
    @staticmethod
    def get_period_range(period, start=None, end=None):
        today = date.today()
        if period == 'today':
            return today, today
        if period == 'week':
            start_week = today - timedelta(days=today.weekday())
            return start_week, today
        if period == 'month':
            return today.replace(day=1), today
        if period == 'year':
            return today.replace(month=1, day=1), today
        if period == 'custom' and start and end:
            return start, end
        return today.replace(day=1), today

    @staticmethod
    def summary(user_id, start_date, end_date):
        base_query = Transaction.query.filter(
            Transaction.user_id == user_id,
            Transaction.transaction_date >= start_date,
            Transaction.transaction_date <= end_date,
        )

        income = base_query.filter(Transaction.type == 'income').with_entities(
            func.coalesce(func.sum(Transaction.amount), 0)
        ).scalar()
        expense = base_query.filter(Transaction.type == 'expense').with_entities(
            func.coalesce(func.sum(Transaction.amount), 0)
        ).scalar()

        income = Decimal(income or 0)
        expense = Decimal(expense or 0)

        return {'income': income, 'expense': expense, 'balance': income - expense}

    @staticmethod
    def category_breakdown(user_id, start_date, end_date, type_='expense'):
        rows = db.session.query(
            Category.name,
            func.coalesce(func.sum(Transaction.amount), 0).label('total')
        ).join(Transaction, Transaction.category_id == Category.id).filter(
            Transaction.user_id == user_id,
            Transaction.type == type_,
            Transaction.transaction_date >= start_date,
            Transaction.transaction_date <= end_date,
        ).group_by(Category.name).order_by(func.sum(Transaction.amount).desc()).all()

        return [{'category': name, 'total': Decimal(total)} for name, total in rows]

    @staticmethod
    def monthly_trend(user_id, year):
        result = []
        for month in range(1, 13):
            start = date(year, month, 1)
            end_day = monthrange(year, month)[1]
            end = date(year, month, end_day)
            data = ReportService.summary(user_id, start, end)
            result.append({
                'month': month,
                'income': float(data['income']),
                'expense': float(data['expense']),
            })
        return result
