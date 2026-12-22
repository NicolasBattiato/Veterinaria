from mongoengine import Document, StringField, ReferenceField, DateTimeField, FloatField, ListField
from datetime import datetime

class MedicalRecord(Document):
    clinic = ReferenceField("Clinic", required=True)
    pet = ReferenceField("Pet", required=True)
    vet = ReferenceField("User", required=True)
    appointment = ReferenceField("Appointment")
    visit_date = DateTimeField(default=datetime.utcnow)
    reason = StringField(required=True)
    diagnosis = StringField()
    treatment = StringField()
    weight_kg = FloatField()
    next_visit_date = DateTimeField()  # para recordatorio de vacuna/control
    vaccines = ListField(StringField())  # ["rabia", "quintuple"]
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "medical_records",
        "indexes": ["clinic", "pet", "-visit_date"]
    }