# app/auth/__init__.py
from flask import Blueprint

# Le indicamos a Flask que las plantillas para este blueprint
# están en una carpeta llamada 'templates' DENTRO de la carpeta 'auth'.
bp = Blueprint('auth', __name__, template_folder='templates')

# Importamos las rutas y modelos
from . import routes, models

# Movemos el user_loader aquí
from app import login_manager
from .models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))