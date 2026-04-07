from extensions import db
from models.transaction_model import Transaction

class TransactionRepo:
    def __init__(self, user_id, amount, transaction_type, category, description):
        self.user_id = user_id
        self.amount = amount
        self.transaction_type = transaction_type
        self.category = category
        self.description = description

    @classmethod
    def fetch_all_records(cls):
        return Transaction.query.all()

    @classmethod
    def update_record(cls,transaction_id,user_id, amount, transaction_type, category,description):
        Transaction.query.filter_by(transaction_id=transaction_id,user_id=user_id).update({
            "amount": amount,
            "transaction_type": transaction_type,
            "category": category,
            "description": description
        })
        db.session.commit()

    @classmethod
    def delete_record(cls, transaction_id,user_id):
        record = Transaction.query.filter_by(
            transaction_id=transaction_id,
            user_id=user_id
        ).first()
        db.session.delete(record)
        db.session.commit()
