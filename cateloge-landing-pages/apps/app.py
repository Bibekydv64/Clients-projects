from flask import Flask
from routes.landing_routes import landing_bp 


def CreateApp():

    app = Flask(__name__)

    app.register_blueprint(landing_bp)

    return app

