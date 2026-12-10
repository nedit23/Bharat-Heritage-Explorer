from routes.cities import cities_bp
from routes.places import places_bp
from routes.iks import iks_bp
from routes.hidden_heritage import hidden_bp
from routes.itineraries import itineraries_bp
from routes.ai_assistant import ai_bp


def register_blueprints(app):
    app.register_blueprint(cities_bp, url_prefix="/api")
    app.register_blueprint(places_bp, url_prefix="/api")
    app.register_blueprint(iks_bp, url_prefix="/api")
    app.register_blueprint(hidden_bp, url_prefix="/api")
    app.register_blueprint(itineraries_bp, url_prefix="/api")
    app.register_blueprint(ai_bp, url_prefix="/api")
