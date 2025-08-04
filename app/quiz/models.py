from app import db

class Questions(db.Model):
    id = db.Column(db.Interger, primary_key = True)
    text = db.Column(db.String(500), nullable = False )
    choices = db.relationship("Choice", backref = "question", Lazy=True)

class Choice(db.Model):
    id = db.Column(db.Interger, primary_key = True)
    text = db.Column(db.String(200), nullable = False)
    is_correct = db.Column(db.Boolean, default = False, nullable = False)
    question_id = db.Column(db.Interger, db.Foreing_Key("question.id"), nullable = False)
    