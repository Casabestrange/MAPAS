from app import db

class Question(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    text = db.Column(db.String(500), nullable = False )
    choices = db.relationship("Choice", backref = "Question", lazy=True)

class Choice(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    text = db.Column(db.String(200), nullable = False)
    points = db.Column(db.Integer, default = 0, nullable = False)
    question_id = db.Column(db.Integer, db.ForeignKey("question.id"), nullable = False)
    