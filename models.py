from database import db

class Resume(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    email = db.Column(db.String(120))

    phone = db.Column(db.String(20))

    skills = db.Column(db.String(300))

    experience = db.Column(db.String(100))

    score = db.Column(db.Integer)

    resume = db.Column(db.String(300))