"""Portfolio server: pages, contact form and SQLite storage."""
import os
import secrets
import time

from flask import Flask, abort, jsonify, render_template, request, session

import content
import db

MIN_SECONDS_BETWEEN_MESSAGES = 30
LIMITS = {"name": 80, "email": 120, "message": 2000}


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.environ.get("DATABASE", os.path.join(app.instance_path, "portfolio.db")),
        MAX_CONTENT_LENGTH=16 * 1024,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE") == "1",
        HIDE_PLACEHOLDERS=os.environ.get("HIDE_PLACEHOLDERS") == "1",
    )
    app.config.update(config or {})
    os.makedirs(os.path.dirname(app.config["DATABASE"]), exist_ok=True)
    db.init_app(app)

    @app.context_processor
    def shared():
        def csrf_token():
            session.setdefault("csrf", secrets.token_urlsafe(32))
            return session["csrf"]

        def visible(value):
            return not (app.config["HIDE_PLACEHOLDERS"] and value.startswith("["))

        return {"profile": content.PROFILE, "csrf_token": csrf_token, "visible": visible}

    @app.get("/")
    def home():
        return render_template("index.html", c=content)

    @app.get("/projects/<slug>")
    def project(slug):
        item = next((p for p in content.PROJECTS if p["slug"] == slug), None)
        if item is None:
            abort(404)
        return render_template("project.html", project=item)

    @app.post("/api/contact")
    def contact():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Send the form as JSON."), 400

        token = str(data.get("csrf", ""))
        if not secrets.compare_digest(token.encode(), session.get("csrf", "").encode()) or not token:
            return jsonify(error="Your session expired. Reload the page and try again."), 403

        # Honeypot: people never see this field, simple bots fill it.
        if data.get("website"):
            return jsonify(ok=True)

        fields = {key: str(data.get(key, "")).strip() for key in LIMITS}
        errors = validate(fields)
        if errors:
            return jsonify(error="Check the highlighted fields.", fields=errors), 400

        if time.time() - session.get("sent_at", 0) < MIN_SECONDS_BETWEEN_MESSAGES:
            return jsonify(error="Wait a few seconds before sending another message."), 429

        db.save_message(**fields)
        session["sent_at"] = time.time()
        return jsonify(ok=True)

    @app.errorhandler(404)
    def not_found(_):
        return render_template("404.html"), 404

    @app.after_request
    def security_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; object-src 'none'; base-uri 'self'; "
            "frame-ancestors 'none'; form-action 'self'"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        return response

    return app


def validate(fields):
    errors = {}
    for key, limit in LIMITS.items():
        if not fields[key]:
            errors[key] = "This field is required."
        elif len(fields[key]) > limit:
            errors[key] = f"Keep this under {limit} characters."
    email = fields["email"]
    local, _, domain = email.partition("@")
    if email and "email" not in errors and (not local or "." not in domain or " " in email):
        errors["email"] = "Enter an email like name@example.com."
    return errors


app = create_app()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
