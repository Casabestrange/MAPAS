from flask import Blueprint, render_template
from flask_login import logim_required

main_bp = Blueprint("quiz",__name__, template_folder="templates")

@main_bp.route("/quiz")
@logim_required
def start_quiz():
    return render_template("quiz_start.html")

