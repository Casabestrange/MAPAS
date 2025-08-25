from threading import Thread
from flask_mail import Message
from app import mail, app

def send_async_email(app, msg):
    with app.app_context():
        mail.send(msg)
        
def send_welcome_email(user):
    msg = Message("¡ Bienvenido a M A P A !", sender=app.config["MAIL_USERNAME"], recipients=[user.email])
    msg.body = Message("¡Hola {user.username}, \n\Gracias por registrarte en nuestra aplicacion. Estamos encatados de tenerte con nosotros!\n\n Saludos, \El equipo de la aplicacion}")
    Thread(target=send_async_email, args=(app, msg)).start()
    