from marshmallow import fields, pre_load
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models.customer import Customer
from app.schemas._utils import camel_to_snake

class CustomerSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        load_instance = True
        include_relationships = True
        exclude = ("reservations",)  # nested reservations are not loaded via customer creation

    id = fields.Int(dump_only=True)
    firstName = fields.String(attribute="first_name", required=True)
    lastName = fields.String(attribute="last_name", required=True)
    email = fields.Email(attribute="email", required=True)
    phoneNumber = fields.String(attribute="phone_number", required=True)
    isNewsLetterSignedUp = fields.Boolean(attribute="is_newsletter_signed_up", missing=False)

    @pre_load
    def normalize_input(self, data, **kwargs):
        # Accept either camelCase (from front end) or snake_case
        processed = {}
        for key, value in data.items():
            if '_' in key:
                processed[key] = value
            else:
                # convert possible camelCase keys to marshmallow field names
                processed_key = camel_to_snake(key)
                processed[processed_key] = value
        return processed

customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)