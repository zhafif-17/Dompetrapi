from datetime import date
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.services.report_service import ReportService
from app.services.budget_service import BudgetService
from app.models import Transaction

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@login_required
def index():
    today = date.today()
    start, end = today.replace(day=1), today

    summary = ReportService.summary(current_user.id, start, end)
    category_breakdown = ReportService.category_breakdown(current_user.id, start, end, 'expense')
    monthly_trend = ReportService.monthly_trend(current_user.id, today.year)

    budgets = BudgetService.list_for_month(current_user.id, today.month, today.year)
    total_budget = sum((b['limit'] for b in budgets), start=0) if budgets else 0
    total_spent_on_budget = sum((b['spent'] for b in budgets), start=0) if budgets else 0
    remaining_budget = total_budget - total_spent_on_budget
    budget_usage_pct = float(total_spent_on_budget / total_budget * 100) if total_budget else 0

    recent_transactions = (
        Transaction.query.filter_by(user_id=current_user.id)
        .order_by(Transaction.transaction_date.desc(), Transaction.id.desc())
        .limit(8).all()
    )

    has_transactions = Transaction.query.filter_by(user_id=current_user.id).first() is not None

    return render_template(
        'dashboard/index.html',
        summary=summary,
        category_breakdown=category_breakdown,
        monthly_trend=monthly_trend,
        total_budget=total_budget,
        remaining_budget=remaining_budget,
        budget_usage_pct=budget_usage_pct,
        recent_transactions=recent_transactions,
        has_transactions=has_transactions,
        current_month_name=today.strftime('%B %Y'),
    )
