"""Flask app factory for the task manager."""
import hmac
import os
import secrets

from flask import Flask, abort, jsonify, request, session


def _csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)
    return session["csrf_token"]


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=os.path.join(app.instance_path, "tasks.sqlite"),
        SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_HTTPONLY=True,
    )
    if test_config is not None:
        app.config.update(test_config)

    if not os.environ.get("FLASK_SECRET_KEY") and not app.config.get("TESTING"):
        print("warning: FLASK_SECRET_KEY not set; using an ephemeral key "
              "(sessions reset on restart). Set it in production.")

    @app.before_request
    def _csrf_protect():
        # Skip in tests (test_client has no browser session flow).
        if app.config.get("TESTING"):
            return None
        if request.method not in ("POST", "PUT", "PATCH", "DELETE"):
            return None
        token = request.form.get("csrf_token") or request.headers.get(
            "X-CSRF-Token", "")
        expected = session.get("csrf_token", "")
        if not expected or not hmac.compare_digest(token, expected):
            abort(403)

    @app.context_processor
    def _inject_csrf():
        return {"csrf_token": _csrf_token()}

    os.makedirs(app.instance_path, exist_ok=True)

    from . import db
    db.init_app(app)

    from .routes import bp
    app.register_blueprint(bp)

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    return app
