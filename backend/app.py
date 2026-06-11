from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    #Where the database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    #Secret key to keep sessions secure
    app.config['SECRET_KEY'] = 'dev-secret-key'

    db.init_app(app)
    login_manager.init_app(app)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
