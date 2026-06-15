from flask import Flask
from extensions import db, login_manager
from flask_cors import CORS
from routes.profile import profile_layout

def create_app():
    app = Flask(__name__)
    #Where the database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    #Secret key to keep sessions secure
    app.config['SECRET_KEY'] = 'dev-secret-key'

    db.init_app(app)
    CORS(app, origins="*", supports_credentials=True)
    login_manager.init_app(app)

    from models import User, GameResult, Feedback
    from routes.results import results_bp
    app.register_blueprint(results_bp)
    app.register_blueprint(profile_layout)

    with app.app_context():
        db.create_all()

    @app.route("/test")
    def test():
        return "Flask is working!"

    @app.route("/debug")
    def debug():
        return "DEBUG WORKS"
    
    print(app.url_map)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
