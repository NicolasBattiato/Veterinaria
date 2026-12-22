from mongoengine import Document, StringField, DateTimeField
from datetime import datetime

class Clinic(Document):
    meta = {"collection": "clinics"}
    name = StringField(required=True)
    address = StringField()
    phone = StringField()
    created_at = DateTimeField(default=datetime.utcnow)