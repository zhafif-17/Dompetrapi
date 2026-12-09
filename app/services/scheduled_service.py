from datetime import datetime, date
from decimal import Decimal
from app.extensions import db
from app.models import ScheduledTransaction, Transaction, Category
from app.data_structures.queue import Queue


class ScheduledService:
    @staticmethod
    def build_queue(user_id):
        pending = (
            ScheduledTransaction.query.filter_by(user_id=user_id, status='pending')
            .order_by(ScheduledTransaction.created_at.asc(), ScheduledTransaction.id.asc())
            .all()
        )
        return Queue.from_list(pending)

    @staticmethod
    def create(user_id, description, category_id, amount, scheduled_date):
        if not description or not description.strip():
            raise ValueError('Deskripsi tidak boleh kosong.')

        category = Category.query.filter_by(id=category_id, user_id=user_id, type='expense').first()
        if category is None:
            raise ValueError('Kategori pengeluaran tidak ditemukan.')

        try:
            amount_decimal = Decimal(str(amount))
        except Exception:
            raise ValueError('Nominal tidak valid.')
        if amount_decimal <= 0:
            raise ValueError('Nominal harus lebih besar dari nol.')

        scheduled = ScheduledTransaction(
            user_id=user_id,
            description=description.strip(),
            category_id=category_id,
            amount=amount_decimal,
            scheduled_date=scheduled_date,
            status='pending',
        )
        db.session.add(scheduled)
        db.session.commit()
        return scheduled

    @staticmethod
    def process_next(user_id):
        queue = ScheduledService.build_queue(user_id)
        if queue.is_empty():
            return None

        front_item = queue.dequeue()  # elemen paling depan (FIFO)

        try:
            # Re-fetch dengan row lock + filter status='pending' supaya
            # permintaan proses yang terjadi berulang tidak membuat
            # transaksi pengeluaran ganda.
            scheduled = (
                ScheduledTransaction.query
                .filter_by(id=front_item.id, user_id=user_id, status='pending')
                .with_for_update()
                .first()
            )

            if scheduled is None:
                db.session.rollback()
                return None  # sudah diproses sebelumnya

            new_transaction = Transaction(
                user_id=user_id,
                category_id=scheduled.category_id,
                description=scheduled.description,
                type='expense',
                amount=scheduled.amount,
                transaction_date=date.today(),
                note='Diproses otomatis dari transaksi terjadwal (Queue - Dequeue).',
            )
            db.session.add(new_transaction)
            db.session.flush()

            scheduled.status = 'processed'
            scheduled.processed_at = datetime.utcnow()
            scheduled.processed_transaction_id = new_transaction.id

            db.session.commit()
            return scheduled
        except Exception:
            db.session.rollback()
            raise

    @staticmethod
    def cancel(user_id, scheduled_id):
        scheduled = ScheduledTransaction.query.filter_by(
            id=scheduled_id, user_id=user_id, status='pending'
        ).first()
        if scheduled is None:
            raise ValueError('Transaksi terjadwal tidak ditemukan atau sudah diproses.')
        scheduled.status = 'cancelled'
        db.session.commit()
        return scheduled

    @staticmethod
    def list_all(user_id):
        return (
            ScheduledTransaction.query.filter_by(user_id=user_id)
            .order_by(ScheduledTransaction.created_at.desc())
            .all()
        )
