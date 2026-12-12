# file: app.py
# Local development entry point. The application factory lives in the app/ package
# (app/__init__.py); production should run `gunicorn wsgi:app`.
from app import create_app
import os


app = create_app()

if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug_mode)
