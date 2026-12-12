from flask import Flask
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix
from .config import Config
from .extensions import limiter
from .routes.panel_routes import panel_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)  

    # Trust X-Forwarded-For from the hosting proxy (e.g. Render) so rate limits apply per real client IP
    if Config.TRUSTED_PROXY_COUNT > 0:
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=Config.TRUSTED_PROXY_COUNT, x_proto=Config.TRUSTED_PROXY_COUNT)

    CORS(app, origins=Config.ALLOWED_ORIGINS)  # Only allow requests from the configured frontend origin(s)

    limiter.init_app(app)

    app.register_blueprint(panel_bp, url_prefix='/api') # Blueprint used to split the app into different modules and stay organized

    return app
