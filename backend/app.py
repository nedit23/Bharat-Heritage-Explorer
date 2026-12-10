import os
from flask import Flask, g, jsonify
from flask_cors import CORS
from sqlalchemy import text

from config import Config
from extensions import Base, get_session, init_db_engine, remove_session
import models  # noqa: F401
from routes import register_blueprints
from seed_data import seed_database


def create_app(database_url: str | None = None, auto_seed: bool = True) -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = Config.SECRET_KEY

    db_uri = database_url or Config.SQLALCHEMY_DATABASE_URI
    engine = init_db_engine(db_uri)
    Base.metadata.create_all(bind=engine)

    if auto_seed:
        seed_session = get_session()
        try:
            seed_database(seed_session)
        finally:
            remove_session()

    CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGINS}})

    @app.before_request
    def open_db_session():
        g.db = get_session()

    @app.teardown_request
    def close_db_session(exception=None):
        db = getattr(g, "db", None)
        if db is not None:
            if exception is not None:
                db.rollback()
            remove_session()

    register_blueprints(app)

    @app.route("/api/health", methods=["GET"])
    def health_check():
        try:
            g.db.execute(text("SELECT 1"))
            db_status = "connected"
        except Exception as exc:
            return jsonify({"status": "degraded", "database": "error", "detail": str(exc)}), 500

        ai_mode = (
            "gemini_rag"
            if Config.GEMINI_API_KEY
            else ("openai_rag" if Config.OPENAI_API_KEY else "grounded_fallback_rag")
        )
        return jsonify(
            {
                "status": "ok",
                "service": "Bharat Heritage Explorer API",
                "database": db_status,
                "database_engine": "sqlite" if db_uri.startswith("sqlite") else "sql",
                "ai_mode": ai_mode,
            }
        )

    @app.errorhandler(404)
    def not_found(_err):
        return jsonify({"error": "Requested resource not found."}), 404

    @app.errorhandler(500)
    def server_error(_err):
        return jsonify({"error": "Internal server error."}), 500

    return app


if __name__ == "__main__":
    application = create_app()
    port = int(os.getenv("PORT", str(Config.PORT)))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    application.run(host="127.0.0.1", port=port, debug=debug)
