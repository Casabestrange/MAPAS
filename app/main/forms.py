from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

class NewPostForm(FlaskForm):
    title = StringField("Titulo", validators=[DataRequired()])
    content = TextAreaField("Contenido", validators=[DataRequired()])
    submit = SubmitField("Subir")