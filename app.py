from flask import Flask

from config import MAX_CONTENT_LENGTH, SECRET_KEY, UPLOAD_FOLDER
from controllers.storage import ensure_database
from routes.authRoutes import auth_bp
from routes.eventRoutes import event_bp
from routes.pageRoutes import page_bp
from routes.participantRoutes import participant_bp


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)
    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

    ensure_database()

    app.register_blueprint(page_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(event_bp)
    app.register_blueprint(participant_bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
