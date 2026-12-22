from mongoengine import Document, StringField, ReferenceField, DateTimeField, BooleanField
from datetime import datetime

class Notification(Document):
    clinic = ReferenceField("Clinic", required=True)
    owner = ReferenceField("Owner", required=True)
    pet = ReferenceField("Pet")
    appointment = ReferenceField("Appointment")
    invoice = ReferenceField("Invoice")

    type = StringField(
        choices=[
            "appointment_reminder",  # turno mañana
            "vaccine_due",           # vacuna/control vencido
            "payment_due",           # deuda pendiente
            "general",
        ],
        required=True
    )
    channel = StringField(
        choices=["whatsapp", "email", "internal"],
        default="whatsapp"
    )
    title = StringField(required=True)
    message = StringField(required=True)
    phone = StringField()  # copiado del Owner al crearla

    status = StringField(
        choices=["pending", "sent", "failed", "cancelled"],
        default="pending"
    )
    scheduled_for = DateTimeField(default=datetime.utcnow)
    sent_at = DateTimeField()
    is_read = BooleanField(default=False)  # para las internal, en el panel
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "notifications",
        "indexes": ["clinic", "status", "scheduled_for", "owner"]
    }