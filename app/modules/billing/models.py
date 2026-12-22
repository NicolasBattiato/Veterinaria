from mongoengine import (
    Document, EmbeddedDocument, StringField, ReferenceField,
    DateTimeField, FloatField, ListField, EmbeddedDocumentField, BooleanField
)
from datetime import datetime

class BillingItem(EmbeddedDocument):
    description = StringField(required=True)  # "Consulta", "Vacuna antirrábica"
    quantity = FloatField(default=1)
    unit_price = FloatField(required=True)
    subtotal = FloatField(required=True)

class Invoice(Document):
    clinic = ReferenceField("Clinic", required=True)
    owner = ReferenceField("Owner", required=True)
    pet = ReferenceField("Pet")
    appointment = ReferenceField("Appointment")
    medical_record = ReferenceField("MedicalRecord")
    created_by = ReferenceField("User", required=True)

    items = ListField(EmbeddedDocumentField(BillingItem))
    total = FloatField(required=True)
    paid_amount = FloatField(default=0)

    status = StringField(
        choices=["pending", "partial", "paid", "cancelled"],
        default="pending"
    )
    issued_at = DateTimeField(default=datetime.utcnow)
    due_date = DateTimeField()
    notes = StringField()
    is_active = BooleanField(default=True)
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "invoices",
        "indexes": ["clinic", "owner", "status", "-issued_at"]
    }

    @property
    def balance(self):
        return round(self.total - self.paid_amount, 2)

class Payment(Document):
    clinic = ReferenceField("Clinic", required=True)
    invoice = ReferenceField("Invoice", required=True)
    owner = ReferenceField("Owner", required=True)
    created_by = ReferenceField("User", required=True)

    amount = FloatField(required=True)
    method = StringField(
        choices=["cash", "transfer", "card", "mercadopago", "other"],
        required=True
    )
    paid_at = DateTimeField(default=datetime.utcnow)
    notes = StringField()
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "payments",
        "indexes": ["clinic", "invoice", "-paid_at"]
    }