from flask import jsonify, make_response
from extensions import db
from repositories.transaction_repository import TransactionRepo
from models.transaction_model import Transaction

class TransactionService:

    @classmethod
    def create_record(cls, user_id, amount, transaction_type, category, description):
        try:
            transaction_details = Transaction(
                user_id=user_id,
                amount=amount,
                transaction_type=transaction_type,
                category=category,
                description=description
            )
            db.session.add(transaction_details)
            db.session.commit()

            return make_response(jsonify(message="Record created successfully", status=True), 200)
        except Exception as ex:
            print(str(ex))
            db.session.rollback()
            return make_response(jsonify(message="Record not created", status=False), 500)
    
    @classmethod
    def view_records(cls):
        try:
            record_details = list()
            records = TransactionRepo.fetch_all_records()
            for record in records:
                record_dtl = {
                    "transaction_id": record.transaction_id,
                    "user_id":record.user_id,
                    "amount":record.amount,
                    "transaction_type":record.transaction_type,
                    "category":record.category,
                    "transaction_date":record.transaction_date,
                    "description":record.description
                }
                record_details.append(record_dtl)
            return make_response(jsonify(record_details=record_details,status=True),200)
        except Exception as ex:
            print(str(ex))
            return make_response(jsonify(message="Failed to fetch records", status=False), 500)

    @classmethod
    def update_record(cls,transaction_id,user_id, amount, transaction_type, category,description):
        try:
            TransactionRepo.update_record(transaction_id,user_id, amount, transaction_type, category,description)
            return make_response(jsonify(message="Updated record successfully", status=True), 200)
        except Exception as ex:
            print(str(ex))
            db.session.rollback()
            return make_response(jsonify(message="Failed to update record", status=False), 500)

    @classmethod
    def delete_record(cls, transaction_id,user_id):
        try:
            TransactionRepo.delete_record(transaction_id, user_id)
            return make_response(jsonify(message="record deleted successfully", status=True), 200)
        except Exception as ex:
            print(str(ex))
            db.session.rollback()
            return make_response(jsonify(message="Failed to delete record", status=False), 500)
