from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email

class NewPostForm(FlaskForm):
    title = StringField("Titulo", validators=[DataRequired()])
    content = TextAreaField("Contenido", validators=[DataRequired()])
    submit = SubmitField("Subir")
    
class ContactForm(FlaskForm):
    # Usamos render_kw para añadir el atributo 'placeholder' a los campos de texto
    name = StringField('Name', validators=[DataRequired()], render_kw={'placeholder': 'Enter Your Name*'})
    email = StringField('Email', validators=[DataRequired(), Email()], render_kw={'placeholder': 'Enter Your Email*'})
    
    # Añadimos el nuevo campo de selección (SelectField)
    subject = SelectField('Your Question About..', validators=[DataRequired()], choices=[
        ('', 'Your Question About..'), # Este es el placeholder
        ('study', 'Student Visa'),
        ('travel', 'Travel Visa'),
        ('work', 'Working Visa'),
        ('business', 'Business Visa'),
        ('visitor', 'Visitor Visa'),
        ('other', 'Other...')
    ])
    
    # El campo de mensaje no necesita placeholder, es un área de texto
    message = TextAreaField('Message', validators=[DataRequired()], render_kw={'placeholder': 'Your Message...'})
    
    submit = SubmitField('Send Message')