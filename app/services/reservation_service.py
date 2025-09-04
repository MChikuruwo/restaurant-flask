import random
from datetime import datetime

from flask import abort
from extensions import db
from app.models.reservation import Reservation
from app.services.customer_service import CustomerService

MIN_TABLE = 1
MAX_TABLE = 30

class ReservationService:

    @staticmethod
    def assign_table_number(time_slot: datetime) -> int:

        taken_rows = (
            Reservation.query.with_entities(Reservation.table_number)
            .filter_by(time_slot=time_slot)
            .all()
        )
        taken = {r.table_number for r in taken_rows}

        # find available tables
        available = [t for t in range(MIN_TABLE, MAX_TABLE + 1) if t not in taken]

        if not available:
            abort(409, description="All tables are occupied for this time slot")

        return random.choice(available)

    @staticmethod
    def add_reservation(dto: dict) -> Reservation:

        customer = CustomerService.find_by_id(dto.get("customer_id"))
        if not customer:
            abort(404, description="Customer not found")

        # ensure time_slot is a datetime object
        time_slot = dto.get("time_slot")
        if isinstance(time_slot, str):
            try:
                time_slot = datetime.fromisoformat(time_slot)
            except ValueError:
                abort(400, description="Invalid time_slot format, must be ISO 8601")

        table_number = ReservationService.assign_table_number(time_slot)

        reservation = Reservation(
            time_slot=time_slot,
            customer=customer,
            table_number=table_number
        )
        db.session.add(reservation)
        db.session.commit()
        return reservation

    @staticmethod
    def find_by_id(reservation_id: int) -> Reservation:

        reservation = Reservation.query.get(reservation_id)
        if not reservation:
            abort(404, description="Reservation not found")
        return reservation

    @staticmethod
    def free_table(reservation_id: int):
   
        reservation = Reservation.query.get(reservation_id)
        if not reservation:
            abort(404, description="Reservation not found")

        db.session.delete(reservation)
        db.session.commit()