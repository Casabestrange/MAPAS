from flask_wtf import FlaskForm
from wtforms import RadioField, SubmitField
from wtforms.validators import DataRequired

class QuestionForm(FlaskForm):
    choice = RadioField("Opciones", validators=[DataRequired()], coerce=int)
    submit = SubmitField("Siguiente")