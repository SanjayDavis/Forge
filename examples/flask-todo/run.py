"""Entry point: python run.py"""
import os

from app import create_app

app = create_app()

if __name__ == "__main__":
    # Debugger defaults OFF (Werkzeug console = RCE if exposed).
    # Opt in explicitly for local debugging only.
    app.run(debug=os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true", "yes"))
