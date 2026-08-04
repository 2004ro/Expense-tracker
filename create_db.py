from app import db
from datetime import datetime

with db.app_context():
    db.create_all()