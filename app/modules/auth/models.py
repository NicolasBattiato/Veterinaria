from mongoengine import Document, StringField, ReferenceField, DateTimeField, BooleanField
from datetime import datetime

class User(Document):
    meta = {"collection": "users"}
    clinic = ReferenceField("Clinic", required=True)
    name = StringField(required=True)
    email = StringField(required=True, unique=True)
    password_hash = StringField(required=True)
    role = StringField(choices=["admin", "vet", "reception"], default="vet")
    is_active = BooleanField(default=True)
    created_at = DateTimeField(default=datetime.utcnow)