from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'app_users'

    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    role = db.Column(db.String(50), nullable=False)

#relationship
    forms = db.relationship('Form', backref='user', lazy=True)#fk
    responses = db.relationship('Responses', backref='user', lazy=True)#fk  


class Form(db.Model):
    __tablename__ = 'form'

    form_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('app_users.user_id'), nullable=False)

#relationship
    sections = db.relationship('Section', backref='form', lazy=True)#fk


class Section(db.Model):
    __tablename__ = 'section'

    section_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    form_id = db.Column(db.Integer, db.ForeignKey('form.form_id'), nullable=False)

#relationship
    questions = db.relationship('Question', backref='section', lazy=True)#fk
    


class Question(db.Model):
    __tablename__ = 'question'

    question_id = db.Column(db.Integer, primary_key=True)
    question_text = db.Column(db.Text, nullable=False)
    section_id = db.Column(db.Integer, db.ForeignKey('section.section_id'), nullable=False)

#relationship
    responses = db.relationship('Responses', backref='question', lazy=True)#fk  


class Responses(db.Model):
    __tablename__ = 'responses'

    response_id = db.Column(db.Integer, primary_key=True)
    response_value = db.Column(db.Text)
    user_id = db.Column(db.Integer, db.ForeignKey('app_users.user_id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.question_id'), nullable=False)
    
   