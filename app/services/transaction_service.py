from decimal import Decimal, InvalidOperation
from app.extensions import db
from app.models import Transaction, Category, ScheduledTransaction
from app.data_structures.linked_list import DoublyLinkedList
from app.algorithms.searching import linear_search, binary_search
from app.algorithms.sorting import merge_sort, insertion_sort


class TransactionService:
    @staticmethod
    def get_all(user_id):
        return Transaction.query.filter_by(user_id=user_id).all()

    @staticmethod
    def build_linked_list(user_id):
        transactions = (
            Transaction.query.filter_by(user_id=user_id)
            .order_by(Transaction.transaction_date.asc(), Transaction.id.asc())
            .all()
        )
        return DoublyLinkedList.from_list(transactions)

    @staticmethod
    def create(user_id, description, type_, category_id, amount, transaction_date, note=None):
        if not description or not description.strip():
            raise ValueError('Deskripsi transaksi tidak boleh kosong.')

        category = Category.query.filter_by(id=category_id, user_id=user_id).first()
        if category is None:
            raise ValueError('Kategori tidak ditemukan.')
        if category.type != type_:
            raise ValueError('Jenis transaksi tidak sesuai dengan kategori yang dipilih.')

        try:
            amount_decimal = Decimal(str(amount))
        except (InvalidOperation, TypeError):
            raise ValueError('Nominal tidak valid.')

        if amount_decimal <= 0:
            raise ValueError('Nominal harus lebih besar dari nol.')

        transaction = Transaction(
            user_id=user_id,
            category_id=category_id,
            description=description.strip(),
            type=type_,
            amount=amount_decimal,
            transaction_date=transaction_date,
            note=(note or '').strip() or None,
        )
        db.session.add(transaction)
        db.session.commit()
        return transaction

    @staticmethod
    def update(user_id, transaction_id, description=None, category_id=None,
               amount=None, transaction_date=None, note=None):
        transaction = Transaction.query.filter_by(id=transaction_id, user_id=user_id).first()
        if transaction is None:
            raise ValueError('Transaksi tidak ditemukan.')

        new_type = transaction.type
        if category_id is not None:
            category = Category.query.filter_by(id=category_id, user_id=user_id).first()
            if category is None:
                raise ValueError('Kategori tidak ditemukan.')
            new_type = category.type

        if amount is not None:
            try:
                amount_decimal = Decimal(str(amount))
            except (InvalidOperation, TypeError):
                raise ValueError('Nominal tidak valid.')
            if amount_decimal <= 0:
                raise ValueError('Nominal harus lebih besar dari nol.')
            transaction.amount = amount_decimal

        if category_id is not None:
            transaction.category_id = category_id
            transaction.type = new_type
        if description is not None and description.strip():
            transaction.description = description.strip()
        if transaction_date is not None:
            transaction.transaction_date = transaction_date
        if note is not None:
            transaction.note = note.strip() or None

        db.session.commit()
        return transaction

    @staticmethod
    def delete(user_id, transaction_id):
        transaction = Transaction.query.filter_by(id=transaction_id, user_id=user_id).first()
        if transaction is None:
            raise ValueError('Transaksi tidak ditemukan.')

        # Riwayat transaksi terjadwal boleh tetap ada meski transaksi hasil
        # prosesnya dihapus. Lepaskan FK agar database tidak menolak DELETE.
        ScheduledTransaction.query.filter_by(
            processed_transaction_id=transaction.id
        ).update({ScheduledTransaction.processed_transaction_id: None})
        db.session.delete(transaction)
        db.session.commit()

    @staticmethod
    def search(user_id, algorithm, field, keyword):
        transactions = Transaction.query.filter_by(user_id=user_id).all()

        if algorithm == 'binary':
            # Binary search dilakukan berdasarkan ID transaksi.
            # Data WAJIB terurut ascending dahulu (menggunakan Merge Sort).
            sorted_transactions = merge_sort(transactions, key_func=lambda t: t.id)
            try:
                target_id = int(keyword)
            except (TypeError, ValueError):
                return {'results': [], 'comparisons': 0, 'found': False}

            result, comparisons, _ = binary_search(
                sorted_transactions, target_id, key_func=lambda t: t.id
            )
            return {
                'results': [result] if result else [],
                'comparisons': comparisons,
                'found': result is not None,
            }

        key_map = {
            'description': lambda t: t.description,
            'type': lambda t: t.type,
            'category': lambda t: t.category.name if t.category else '',
        }
        key_func = key_map.get(field, key_map['description'])
        if field == 'type':
            # Nilai jenis disimpan sebagai income/expense, tetapi form dan UI
            # menggunakan label Indonesia. Terima kedua istilah pencarian.
            type_keywords = {
                'pemasukan': 'income',
                'pengeluaran': 'expense',
            }
            keyword = type_keywords.get(str(keyword).strip().lower(), keyword)
        results, comparisons = linear_search(transactions, keyword, key_func)
        return {
            'results': results,
            'comparisons': comparisons,
            'found': len(results) > 0,
        }

    @staticmethod
    def sort_transactions(user_id, algorithm, column, order):
        transactions = Transaction.query.filter_by(user_id=user_id).all()
        before = list(transactions)

        key_map = {
            'date': lambda t: t.transaction_date,
            'amount': lambda t: t.amount,
        }
        key_func = key_map.get(column, key_map['date'])
        descending = order == 'desc'

        sorter = insertion_sort if algorithm == 'insertion' else merge_sort
        after = sorter(transactions, key_func, descending)

        return before, after
