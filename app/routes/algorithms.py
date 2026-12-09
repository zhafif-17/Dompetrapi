from datetime import date
from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from app.services.transaction_service import TransactionService
from app.services.scheduled_service import ScheduledService
from app.services.budget_service import BudgetService

algorithms_bp = Blueprint('algorithms', __name__, url_prefix='/demo')


@algorithms_bp.route('/')
@login_required
def index():
    # --- Demonstrasi Doubly Linked List ---
    dll = TransactionService.build_linked_list(current_user.id)
    forward = dll.traverse_forward()
    backward = dll.traverse_backward()

    # --- Demonstrasi Hash Table ---
    today = date.today()
    hash_table = BudgetService.build_hash_table(current_user.id, today.month, today.year)
    bucket_snapshot = hash_table.bucket_snapshot()

    # --- Demonstrasi Queue ---
    queue = ScheduledService.build_queue(current_user.id)
    queue_list = queue.to_list()

    return render_template(
        'algorithms/index.html',
        forward=forward,
        backward=backward,
        dll_size=dll.size(),
        bucket_snapshot=bucket_snapshot,
        hash_table_size=hash_table.size(),
        queue_list=queue_list,
        queue_size=queue.size(),
    )


@algorithms_bp.route('/search', methods=['GET', 'POST'])
@login_required
def search():
    result = None
    if request.method == 'POST':
        algorithm = request.form.get('algorithm', 'linear')
        field = request.form.get('field', 'description')
        keyword = request.form.get('keyword', '')
        result = TransactionService.search(current_user.id, algorithm, field, keyword)
        result['algorithm'] = algorithm
        result['field'] = field
        result['keyword'] = keyword

    return render_template('algorithms/search.html', result=result)


@algorithms_bp.route('/sort', methods=['GET', 'POST'])
@login_required
def sort():
    before = after = None
    config = {'algorithm': 'merge', 'column': 'date', 'order': 'asc'}

    if request.method == 'POST':
        config['algorithm'] = request.form.get('algorithm', 'merge')
        config['column'] = request.form.get('column', 'date')
        config['order'] = request.form.get('order', 'asc')
        before, after = TransactionService.sort_transactions(
            current_user.id, config['algorithm'], config['column'], config['order']
        )

    return render_template('algorithms/sort.html', before=before, after=after, config=config)
