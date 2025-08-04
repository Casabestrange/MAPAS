from flask import Blueprint, render_template
from flask_login import login_required

quiz_bp = Blueprint("quiz",__name__, template_folder="templates")

@quiz_bp.route("/quiz")
@login_required
def start_quiz():
    return render_template("quiz_start.html")

