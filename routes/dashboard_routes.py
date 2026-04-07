from flask import Blueprint
from flask_jwt_extended import jwt_required
from utils.decorators import role_required
from services.dashboard_service import DashboardService

dashboard_bp = Blueprint("dashboard",__name__,url_prefix="/dashboard" )


class DashboardRoute:
    @dashboard_bp.route("/summary", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin", "analyst", "viewer"])
    def get_summary():
        return DashboardService.get_summary()

    @dashboard_bp.route("/categories", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin", "analyst"])
    def category_summary():
        return DashboardService.category_summary()

    @dashboard_bp.route("/recent-transactions", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin", "analyst", "viewer"])
    def recent_transactions():
        return DashboardService.recent_transactions()

    @dashboard_bp.route("/monthly", methods=["GET"])
    # @jwt_required()
    # @role_required(["admin", "analyst"])
    def monthly_trends():
        return DashboardService.monthly_trends()
