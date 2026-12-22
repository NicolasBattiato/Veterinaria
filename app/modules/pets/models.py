from mongoengine import Document, StringField, ReferenceField, DateTimeField, BooleanField, FloatField
from datetime import datetime

class Pet(Document):
    clinic = ReferenceField("Clinic", required=True)
    owner = ReferenceField("Owner", required=True)
    name = StringField(required=True)
    species = StringField(choices=["dog", "cat", "other"], required=True)
    breed = StringField()
    sex = StringField(choices=["male", "female"])
    birth_date = DateTimeField()
    weight_kg = FloatField()
    color = StringField()
    is_active = BooleanField(default=True)
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "pets",
        "indexes": ["clinic", "owner", "name"]
    }