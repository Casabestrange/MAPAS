# seed.py

from app import db
from app.quiz.models import Question, Choice

def seed_data():
    # Borramos los datos antiguos para insertar la nueva versión
    if Question.query.count() > 0:
        print('Clearing old questions and choices...')
        db.session.query(Choice).delete()
        db.session.query(Question).delete()
        db.session.commit()

    print('Creating new English questions and choices...')

    # --- Question 1: Education Level ---
    q1 = Question(text='What is your highest level of education?')
    db.session.add(q1)
    db.session.commit()

    c1_1 = Choice(text='High School Diploma', points=5, question_id=q1.id)
    c1_2 = Choice(text="University Degree (e.g., Bachelor's, Engineering)", points=10, question_id=q1.id)
    c1_3 = Choice(text="Master's Degree or PhD", points=15, question_id=q1.id)

    # --- Question 2: Age Range ---
    q2 = Question(text='What is your age range?')
    db.session.add(q2)
    db.session.commit()

    c2_1 = Choice(text='18 to 29', points=15, question_id=q2.id)
    c2_2 = Choice(text='30 to 40', points=10, question_id=q2.id)
    c2_3 = Choice(text='Over 40', points=5, question_id=q2.id)
    
    # --- Question 3: Work Experience ---
    q3 = Question(text='How many years of skilled work experience do you have?')
    db.session.add(q3)
    db.session.commit()

    c3_1 = Choice(text='Less than 1 year', points=5, question_id=q3.id)
    c3_2 = Choice(text='Between 1 and 3 years', points=10, question_id=q3.id)
    c3_3 = Choice(text='More than 3 years', points=15, question_id=q3.id)

    db.session.add_all([
        c1_1, c1_2, c1_3,
        c2_1, c2_2, c2_3,
        c3_1, c3_2, c3_3,
    ])

    db.session.commit()
    print('English questions and choices created successfully!')