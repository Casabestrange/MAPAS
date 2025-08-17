# app/quiz/__init__.py
from flask import Blueprint

# Le indicamos a Flask que las plantillas para este blueprint
# están en una carpeta llamada 'templates'.
bp = Blueprint('quiz', __name__, template_folder='templates')

# Importamos las rutas y modelos
from . import routes, models