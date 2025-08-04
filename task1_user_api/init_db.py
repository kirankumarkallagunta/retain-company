from user_api import create_app, db
from user_api.models import User

app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()
    print("Database initialized.")
