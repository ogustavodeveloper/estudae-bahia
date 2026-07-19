from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///estudae.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from app.routes.geral import bp as geral_bp
    from app.routes.usuarios import bp as usuarios_bp
   

    app.register_blueprint(geral_bp)
    app.register_blueprint(usuarios_bp)
 

    with app.app_context():
        db.create_all()

    return app
