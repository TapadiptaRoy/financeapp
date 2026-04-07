from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from utils.decorators import role_required
from services.user_service import UserService
from services.transaction_service import TransactionService

records_blp = Blueprint("Operations related to record management", __name__)

class RoleAccessRoute:

    @records_blp.route("/create-record", methods=["POST"])
    # @jwt_required()
    # @role_required(["admin"])
    def create_record():
        req = request.json
        user_id = req["user_id"]
        amount = req["amount"]
        transaction_type = req["transaction_type"]
        category = req["category"]
        description = req["description"]

        return TransactionService.create_record(user_id, amount, transaction_type, category, description)
    

    @records_blp.route("/view-records", methods=["GET"])
    # @jwt_required()
    # @role_required(["analyst", "admin"])
    def get_records():
        return TransactionService.view_records()
    
    #
    @records_blp.route("/update-record/<int:transaction_id>", methods=["PUT"])
    # @jwt_required()
    # @role_required(["admin"])
    def update_record(transaction_id):
        req = request.json
        user_id = req["user_id"]
        amount = req["amount"]
        transaction_type = req["transaction_type"]
        category = req["category"]

        description = req["description"]

        return TransactionService.update_record(transaction_id,user_id, amount, transaction_type, category,
                                                description)

    @records_blp.route("/delete-record/<int:transaction_id>/<int:user_id>", methods=["DELETE"])
    # @jwt_required()
    # @role_required(["analyst", "admin"])
    def delete_record(transaction_id,user_id):
        return TransactionService.delete_record(transaction_id,user_id)
