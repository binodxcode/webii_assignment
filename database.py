from flask_sqlalchemy import SQLAlchemy

db= SQLAlchemy()

class Student(db.Model):
    __tablename__= "Students"
    student_id= db.Column (db.Integer, primary_key=True)
    name=db.Column (db.String(100), nullable=False)
    email=db.Column (db.String(100), unique=True, nullable=False)
    mobile=db.Column (db.String(100), nullable=False)
    gender=db.Column (db.String(100), nullable=False)
    address=db.Column (db.String(100), nullable=False)
    birthday=db.Column(db.Date)

class Scholarship(db.Model):
    __tablename__ = 'Scholarships'
    scholarship_id = db.Column(db.Integer, primary_key=True)
    scholarship_name = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)

class ScholarshipApplication(db.Model):
    __tablename__ = 'Scholarship_Applications'
    application_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('Students.student_id', ondelete='CASCADE'))
    scholarship_id = db.Column(db.Integer, db.ForeignKey('Scholarships.scholarship_id', ondelete='CASCADE'))