from models.transaction_model import Transaction
from sqlalchemy import func
from extensions import db
from flask import jsonify


class DashboardService:
    @classmethod
    def get_summary(cls):
        total_income = db.session.query(func.sum(Transaction.amount)) \
                           .filter(Transaction.transaction_type == "income").scalar() or 0

        total_expense = db.session.query(func.sum(Transaction.amount)) \
                            .filter(Transaction.transaction_type == "expense").scalar() or 0

        return jsonify({
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": total_income - total_expense
        })

    @classmethod
    def category_summary(cls):
        results = db.session.query(
            Transaction.category,
            func.sum(Transaction.amount)
        ).group_by(Transaction.category).all()

        return jsonify([
            {"category": result[0], "total": result[1]}
            for result in results
        ])

    @classmethod
    def recent_transactions(cls):
        transactions = Transaction.query.order_by(Transaction.transaction_date.desc()).limit(5).all()

        return jsonify([
            {
                "amount": transaction.amount,
                "transaction_type": transaction.transaction_type,
                "category": transaction.category,
                "transaction_date": transaction.transaction_date
            }
            for transaction in transactions
        ])

    @classmethod
    def monthly_trends(cls):
        results = db.session.query(
            func.strftime("%Y-%m", Transaction.transaction_date),
            func.sum(Transaction.amount)
        ).group_by(func.strftime("%Y-%m", Transaction.transaction_date)).all()

        return jsonify([
            {"month": result[0], "total": result[1]}
            for result in results
        ])