from app import create_app, db
# from extensions import db

app = create_app()

with app.app_context():
    from models.user_model import User
    from models.transaction_model import Transaction
    db.create_all()
    print("Database and tables created!")