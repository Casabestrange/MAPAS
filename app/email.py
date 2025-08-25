from threading import Thread
from flask_mail import Message
from app import mail

def send_async_email(msg):
    from app import app
    with app.app_context():
        mail.send(msg)
        
def send_welcome_email(user):
    from app import app
    msg = Message("¡ Bienvenido a M A P A !", sender=app.config["MAIL_USERNAME"], recipients=[user.email])
    msg.body = f"¡Hola {user.username},\n\nGracias por registrarte en nuestra aplicacion. ¡Estamos encantados de tenerte con nosotros!\n\nSaludos,\nEl equipo de la aplicacion"
    Thread(target=send_async_email, args=(app, msg)).start()
    