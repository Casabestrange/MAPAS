from flask import Blueprint, render_template, redirect, url_for, flash, session
from flask_login import login_required 
from .models import Question
from .forms import QuestionForm
from .models import Question, Choice

quiz_bp = Blueprint("quiz",__name__, template_folder="templates")

@quiz_bp.route("/quiz")
@login_required
def start_quiz():
    return render_template("quiz_start.html")

@quiz_bp.route("/quiz/question/<int:question_id>", methods=["POST", "GET"])
@login_required
def show_question(question_id):
    pregunta = Question.query.get_or_404(question_id)
    form = QuestionForm()
    form.choice.choices = [(c.id, c.text) for c in pregunta.choices]

    # --- INICIO DE LAS MEJORAS ---
    total_questions = Question.query.count()
    progress_percent = int((question_id / total_questions) * 100)

    prev_question = Question.query.filter(Question.id < question_id).order_by(Question.id.desc()).first()
    prev_question_url = url_for('quiz.show_question', question_id=prev_question.id) if prev_question else None
    # --- FIN DE LAS MEJORAS ---
    
    if form.validate_on_submit():
        if "answers" not in session:
            session["answers"] = {}
        session["answers"][str(question_id)] = form.choice.data
        session.modified = True
        
        next_question = Question.query.filter(Question.id > question_id).order_by(Question.id.asc()).first()
        if next_question:
            return redirect(url_for("quiz.show_question", question_id=next_question.id))
        else:
            return redirect(url_for("quiz.results"))
            
    return render_template("question.html", 
                           pregunta=pregunta, 
                           form=form,
                           total_questions=total_questions,
                           progress_percent=progress_percent,
                           prev_question_url=prev_question_url)

@quiz_bp.route("/quiz/results")
@login_required
def results():
    respuestas = session.get("answers", {})
    if not respuestas:
        return redirect(url_for("quiz.start_quiz"))
    choice_ids = list(respuestas.values())
    opciones_elegidas = Choice.query.filter(Choice.id.in_(choice_ids)).all() 
    print(f"Objetos de opciones elegidas: {opciones_elegidas}")
    print(f"Puntos a sumar: {[choice.points for choice in opciones_elegidas]}")
    puntaje_total= sum(choice.points for choice in opciones_elegidas)
    if puntaje_total > 25:
        resultado_final = "!Felicidades! obtuviste un puntaje alto. Podrias ser seleccionado"
    else:
        resultado_final = "Gracias por completar el cuestionario."
        
    session.pop("answers", None)
        
    return render_template("results.html", score=puntaje_total, resultado=resultado_final)

