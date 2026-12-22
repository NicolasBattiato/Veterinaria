from mongoengine import Document, StringField, ReferenceField, DateTimeField, BooleanField
from datetime import datetime

class Owner(Document):
    clinic = ReferenceField("Clinic", required=True)
    name = StringField(required=True)
    dni = StringField()
    phone = StringField(required=True)  # clave para WhatsApp/recordatorios
    email = StringField()
    address = StringField()
    is_active = BooleanField(default=True)
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "owners",
        "indexes": ["clinic", "phone", "dni"]
    }