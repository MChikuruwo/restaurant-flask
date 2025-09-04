from flask import Blueprint, request
from app.services.reservation_service import ReservationService
from app.schemas.reservation_schema import reservation_schema

bp = Blueprint("reservations", __name__)

@bp.post("")
def add_reservation():
    payload = request.get_json() or {}
    data = reservation_schema.load(payload)
    # reservation_schema maps userId -> customer_id, timeSlot -> time_slot (datetime)
    reservation = ReservationService.add_reservation(data)
    return reservation_schema.jsonify(reservation), 201

@bp.get("/<int:reservation_id>")
def get_reservation(reservation_id: int):
    reservation = ReservationService.find_by_id(reservation_id)
    return reservation_schema.jsonify(reservation), 200

@bp.delete("/<int:reservation_id>")
def delete_reservation(reservation_id: int):
    ReservationService.free_table(reservation_id)
    return {"message": "Reservation deleted and table freed"}, 200