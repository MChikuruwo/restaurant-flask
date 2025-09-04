from flask import abort
from extensions import db
from app.models.customer import Customer

class CustomerService:
    @staticmethod
    def add_customer(dto: dict) -> Customer:
        # expected keys: first_name, last_name, email, phone_number, is_newsletter_signed_up
        email_exists = Customer.query.filter_by(email=dto["email"]).first()
        phone_exists = Customer.query.filter_by(phone_number=dto["phone_number"]).first()

        if email_exists or phone_exists:
            abort(409, description="email or phone number already exists")

        customer = Customer(
            first_name=dto["first_name"],
            last_name=dto["last_name"],
            email=dto["email"],
            phone_number=dto["phone_number"],
            is_newsletter_signed_up=dto.get("is_newsletter_signed_up", False)
        )
        db.session.add(customer)
        db.session.commit()
        return customer

    @staticmethod
    def find_by_id(customer_id: int) -> Customer:
        customer = Customer.query.get(customer_id)
        if not customer:
            abort(404, description="Customer not found")
        return customer