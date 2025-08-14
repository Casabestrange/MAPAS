from flask import Flask
from flask_sqlalchemy import SQLAlchemy 
from flask_login import LoginManager
from flask_mail import Mail 
from config import Config
from flask_migrate import Migrate


db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
mail = Mail() 
migrate = Migrate()

from .auth.models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    login_manager.init_app(app) 
    mail.init_app(app)
    migrate.init_app(app, db) 
    
    
    with app.app_context():
        from .main import routes as main_routes
        from .main import models
        from .auth import models as auth_models
        from .auth import routes as auth_routes
        from .quiz import routes as quiz_routes
        from .quiz import models as quiz_models
        app.register_blueprint(main_routes.main_bp)
        app.register_blueprint(auth_routes.auth_bp)
        app.register_blueprint(quiz_routes.quiz_bp)


    return app