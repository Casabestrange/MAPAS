from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError
from .models import User

# ===================================================================
# FORMULARIO DE LOGIN
# ===================================================================
class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

# ===================================================================
# FORMULARIO DE REGISTRO
# ===================================================================
class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match.')])
    submit = SubmitField('Register')

    # Funciones para validar que el username y email no estén ya en uso
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Please use a different username.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Please use a different email address.')

# ===================================================================
# FORMULARIO PARA NUEVO POST (EL QUE YA TENÍAS)
# ===================================================================
class NewPostForm(FlaskForm):
    title = StringField("Titulo", validators=[DataRequired()])
    content = TextAreaField("Contenido", validators=[DataRequired()])
    submit = SubmitField("Subir")
    
# ===================================================================
# FORMULARIO DE CONTACTO (EL QUE YA TENÍAS)
# ===================================================================
class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()], render_kw={'placeholder': 'Enter Your Name*'})
    email = StringField('Email', validators=[DataRequired(), Email()], render_kw={'placeholder': 'Enter Your Email*'})
    subject = SelectField('Your Question About..', validators=[DataRequired()], choices=[
        ('', 'Your Question About..'),
        ('study', 'Student Visa'),
        ('travel', 'Travel Visa'),
        ('work', 'Working Visa'),
        ('business', 'Business Visa'),
        ('visitor', 'Visitor Visa'),
        ('other', 'Other...')
    ])
    message = TextAreaField('Message', validators=[DataRequired()], render_kw={'placeholder': 'Your Message...'})
    submit = SubmitField('Send Message')