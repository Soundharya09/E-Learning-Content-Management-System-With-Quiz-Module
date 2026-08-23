from app import create_app
from app.extensions import db
from app.models import User, Course, Module, Quiz, Question
from werkzeug.security import generate_password_hash

app = create_app()

def seed_db():
    with app.app_context():
        # Clear existing
        db.drop_all()
        db.create_all()

        # Users
        instructor = User(name='Demo Instructor', email='instructor@demo.com', password_hash=generate_password_hash('password'), role='instructor')
        student = User(name='Demo Student', email='student@demo.com', password_hash=generate_password_hash('password'), role='student')
        db.session.add_all([instructor, student])
        db.session.commit()

        # Course
        course = Course(title='Introduction to Python', description='A basic python course for beginners.', instructor_id=instructor.id, category='Programming', is_published=True)
        db.session.add(course)
        db.session.commit()

        # Module
        module = Module(course_id=course.id, title='Python Basics', content_type='notes', content_path='demo_path', sequence_no=1)
        db.session.add(module)
        db.session.commit()

        # Quiz
        quiz = Quiz(module_id=module.id, title='Python Basics Quiz', time_limit=10, total_marks=3)
        db.session.add(quiz)
        db.session.commit()

        # Questions
        q1 = Question(quiz_id=quiz.id, question_text='What is a list in python?', option_a='A sequence', option_b='A number', option_c='A boolean', option_d='A string', correct_option='A', marks=1)
        q2 = Question(quiz_id=quiz.id, question_text='What is PEP 8?', option_a='A snake', option_b='A style guide', option_c='A module', option_d='A framework', correct_option='B', marks=1)
        q3 = Question(quiz_id=quiz.id, question_text='How to declare a variable in Python?', option_a='var x = 5', option_b='int x = 5', option_c='x = 5', option_d='declare x = 5', correct_option='C', marks=1)
        db.session.add_all([q1, q2, q3])
        db.session.commit()

        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_db()
