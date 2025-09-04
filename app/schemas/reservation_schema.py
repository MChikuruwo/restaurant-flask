from marshmallow import fields, pre_load
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models.reservation import Reservation
from app.schemas._utils import camel_to_snake

class ReservationSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Reservation
        load_instance = True
        include_fk = True

    id = fields.Int(dump_only=True)
    userId = fields.Int(attribute="customer_id", required=True)
    timeSlot = fields.DateTime(attribute="time_slot", required=True)
    tableNumber = fields.Int(attribute="table_number", dump_only=True)
    createdAt = fields.DateTime(attribute="created_at", dump_only=True)

    @pre_load
    def normalize_input(self, data, **kwargs):
        processed = {}
        for key, value in data.items():
            if '_' in key:
                processed[key] = value
            else:
                processed_key = camel_to_snake(key)
                processed[processed_key] = value
        return processed

reservation_schema = ReservationSchema()
reservations_schema = ReservationSchema(many=True)