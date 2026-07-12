from flask import Flask, render_template, request, redirect, url_for, flash
from database import db, Student, Scholarship, ScholarshipApplication
from config import Config 
from datetime import datetime

app=Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    students_list = Student.query.all()
    scholarships_list = Scholarship.query.all()
    applications_list = ScholarshipApplication.query.all()
    
    return render_template('index.html', students=students_list, scholarships=scholarships_list, applications=applications_list) 

@app.route('/add/<type>', methods=['GET', 'POST'])
def add_record(type):
    if request.method == 'POST':
        if type == 'student':
            student_id= request.form.get('student_id')
            name = request.form.get('name')
            email = request.form.get('email')
            mobile = request.form.get('mobile')
            gender = request.form.get('gender')
            address = request.form.get('address')
            birthday_str = request.form.get('birthday')
            
            if not student_id or not name or not email or not mobile:
                flash('Please fill out all required fields!', 'error')
                return redirect(url_for('add_record', type=type))
            
            birthday = datetime.strptime(birthday_str, '%Y-%m-%d').date() if birthday_str else None
            
            try:
                new_student = Student(student_id=student_id, name=name, email=email, mobile=mobile, gender=gender, address=address, birthday=birthday)
                db.session.add(new_student)
                db.session.commit()
                flash('Student added successfully!', 'success')
            except Exception as e:
                db.session.rollback()
                flash('Student Id or Email already exists or Database Error!', 'error')
                
        elif type == 'scholarship':
            s_id= request.form.get('scholarship_id')
            s_name = request.form.get('scholarship_name')
            amount = request.form.get('amount')
            
            if not s_name or not amount:
                flash('Please fill out all required fields!', 'error')
                return redirect(url_for('add_record', type=type))
                
            try:
                new_scholarship = Scholarship(scholarship_id=s_id, scholarship_name=s_name, amount=amount)
                db.session.add(new_scholarship)
                db.session.commit()
                flash('Scholarship added successfully!', 'success')
            except Exception as e:
                db.session.rollback()
                flash('Error adding scholarship!', 'error')

        elif type == 'application':
            application_id= request.form.get('application_id')
            student_id = request.form.get('student_id')
            scholarship_id = request.form.get('scholarship_id')
            
            if not application_id or not student_id or not scholarship_id:
                flash('Please fill out all required fields!', 'error')
                return redirect(url_for('add_record', type=type))
                
            try:
                new_app = ScholarshipApplication( application_id=application_id, student_id=student_id, scholarship_id=scholarship_id)
                db.session.add(new_app)
                db.session.commit()
                flash('Scholarship Application submitted successfully!', 'success')
            except Exception as e:
                db.session.rollback()
                flash('Error submitting application!', 'error')
                
        return redirect(url_for('index'))
        
    students_list = Student.query.all()
    scholarships_list = Scholarship.query.all()
    return render_template('add.html', type=type, students=students_list, scholarships=scholarships_list)


@app.route('/edit/<type>/<int:id>', methods=['GET', 'POST'])
def edit_record(type, id):
    if type == 'student':
        record = Student.query.get_or_404(id)
    elif type == 'scholarship':
        record = Scholarship.query.get_or_404(id)
        
    if request.method == 'POST':
        if type == 'student':
            record.name = request.form.get('name')
            record.email = request.form.get('email')
            record.mobile = request.form.get('mobile')
            record.gender = request.form.get('gender')
            record.address = request.form.get('address')
            b_day = request.form.get('birthday')
            record.birthday = datetime.strptime(b_day, '%Y-%m-%d').date() if b_day else None
            
        elif type == 'scholarship':
            record.scholarship_name = request.form.get('scholarship_name')
            record.amount = request.form.get('amount')
            
        try:
            db.session.commit()
            flash(f'{type.capitalize()} updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating record!', 'error')
            
        return redirect(url_for('index'))
        
    return render_template('edit.html', type=type, data=record)


@app.route('/delete/<type>/<int:id>')
def delete_record(type, id):
    if type == 'student':
        record = Student.query.get_or_404(id)
    elif type == 'scholarship':
        record = Scholarship.query.get_or_404(id)
        
    try:
        db.session.delete(record)
        db.session.commit()
        flash(f'{type.capitalize()} record deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting record!', 'error')
        
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)