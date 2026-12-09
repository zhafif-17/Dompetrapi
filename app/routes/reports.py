from datetime import datetime, date
from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.services.report_service import ReportService
from app.models import Transaction

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')


@reports_bp.route('/')
@login_required
def index():
    period = request.args.get('period', 'month')
    start_str = request.args.get('start_date')
    end_str = request.args.get('end_date')

    start_custom = datetime.strptime(start_str, '%Y-%m-%d').date() if start_str else None
    end_custom = datetime.strptime(end_str, '%Y-%m-%d').date() if end_str else None

    start, end = ReportService.get_period_range(period, start_custom, end_custom)

    summary = ReportService.summary(current_user.id, start, end)
    expense_breakdown = ReportService.category_breakdown(current_user.id, start, end, 'expense')
    income_breakdown = ReportService.category_breakdown(current_user.id, start, end, 'income')
    monthly_trend = ReportService.monthly_trend(current_user.id, date.today().year)

    transactions = Transaction.query.filter(
        Transaction.user_id == current_user.id,
        Transaction.transaction_date >= start,
        Transaction.transaction_date <= end,
    ).order_by(Transaction.transaction_date.desc()).all()

    return render_template(
        'reports/index.html',
        summary=summary,
        expense_breakdown=expense_breakdown,
        income_breakdown=income_breakdown,
        monthly_trend=monthly_trend,
        transactions=transactions,
        period=period,
        start=start,
        end=end,
    )
