from .customers import bp as customers_bp
from .reservations import bp as reservations_bp

def register_blueprints(app):
    app.register_blueprint(customers_bp, url_prefix="/api/v1/customers")
    app.register_blueprint(reservations_bp, url_prefix="/api/v1/reservations")