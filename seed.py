# seed.py

from app import db
from app.quiz.models import Question, Choice

def seed_data():
     # verificamos si ya existen preguntas para no duplicarlas
    if Question.query.count() > 0:
        print('La base de datos ya tiene preguntas. No se añadirán nuevas.')
        return

    print('Creando preguntas y opciones...')

    #Pregunta 1: Nivel de Estudios
    q1 = Question(text='Cuál es tu nivel de estudios?')
    db.session.add(q1)
    db.session.commit() # Hacemos commit para que q1 obtenga un ID

    c1_1 = Choice(text='Título de bachiller', points=5, question_id=q1.id)
    c1_2 = Choice(text='Título Universitario (Ingeniería, Licenciatura)', points=10, question_id=q1.id)
    c1_3 = Choice(text='Maestría o Doctorado', points=15, question_id=q1.id)

    
    q2 = Question(text='Cuál es tu rango de edad?')
    db.session.add(q2)
    db.session.commit()

    c2_1 = Choice(text='18 a 29', points=15, question_id=q2.id)
    c2_2 = Choice(text='29 a 40', points=10, question_id=q2.id)
    c2_3 = Choice(text='40 o mas', points=5, question_id=q2.id)
    
    
    q3 = Question(text='Cuántos años de experiencia laboral calificada tienes?')
    db.session.add(q3)
    db.session.commit()

    c3_1 = Choice(text='Menos de 1 año', points=5, question_id=q3.id)
    c3_2 = Choice(text='Entre 1 y 3 años', points=10, question_id=q3.id)
    c3_3 = Choice(text='Más de 3 años', points=15, question_id=q3.id)

    # Añadimos todas las opciones a la sesión de la base de datos
    db.session.add_all([
        c1_1, c1_2, c1_3,
        c2_1, c2_2, c2_3,
        c3_1, c3_2, c3_3,
    ])

    # Finalmente, hacemos commit de todos los cambios
    db.session.commit()
    print('¡Preguntas y opciones creadas exitosamente!')