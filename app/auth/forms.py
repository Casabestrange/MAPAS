from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from .models import User
from wtforms import BooleanField

class RegistrationForm(FlaskForm):
    username = StringField("Nombre de usuario", validators=[DataRequired()])
    email = StringField("Correo", validators=[DataRequired(), Email()])
    password = PasswordField("Clave", validators=[DataRequired()])
    password2 = PasswordField(
        "Repetir clave", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Registrarse")

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError("Ingresa otro nombre de usuario")
        
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError("Ingresa otra correo electronico")
class LoginForm(FlaskForm):
    email = StringField("Correo", validators=[DataRequired(), Email()])
    password = PasswordField("Clave", validators=[DataRequired()])
    remember_me = BooleanField("Recuerdame")
    submit = SubmitField("Iniciar Sesion")
    