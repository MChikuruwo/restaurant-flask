from flask import Blueprint, request, jsonify
from app.services.customer_service import CustomerService
from app.schemas.customer_schema import customer_schema, customers_schema

bp = Blueprint("customers", __name__)

@bp.post("")
def add_customer():
    payload = request.get_json() or {}
    # Use schema to validate and transform
    data = customer_schema.load(payload)
    customer = CustomerService.add_customer(data)
    return customer_schema.jsonify(customer), 201

@bp.get("/<int:customer_id>")
def get_customer(customer_id: int):
    customer = CustomerService.find_by_id(customer_id)
    return customer_schema.jsonify(customer), 200