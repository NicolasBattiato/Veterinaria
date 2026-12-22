from mongoengine import Document, StringField, ReferenceField, DateTimeField
from datetime import datetime

class Appointment(Document):
    clinic = ReferenceField("Clinic", required=True)
    pet = ReferenceField("Pet", required=True)
    owner = ReferenceField("Owner", required=True)  # denormalizado, te simplifica listados
    vet = ReferenceField("User")
    start_at = DateTimeField(required=True)
    end_at = DateTimeField(required=True)
    reason = StringField()  # control, vacuna, consulta
    status = StringField(
        choices=["pending", "confirmed", "done", "cancelled", "no_show"],
        default="pending"
    )
    notes = StringField()
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "appointments",
        "indexes": ["clinic", "start_at", "vet", "status"]
    }