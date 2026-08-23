from flask import Blueprint, render_template, redirect, url_for, flash, abort, request
from flask_login import login_required, current_user
from app.utils.decorators import student_required
from app.extensions import db
from app.models import Course, Enrollment, Module, Progress, QuizAttempt

bp = Blueprint('student', __name__, url_prefix='/student')

@bp.route('/dashboard')
@login_required
@student_required
def dashboard():
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    courses = [e.course for e in enrollments]
    return render_template('student/dashboard.html', courses=courses)

@bp.route('/courses/browse')
@login_required
@student_required
def browse_courses():
    courses = Course.query.filter_by(is_published=True).all()
    enrolled_course_ids = [e.course_id for e in Enrollment.query.filter_by(student_id=current_user.id).all()]
    return render_template('student/browse_courses.html', courses=courses, enrolled_course_ids=enrolled_course_ids)

@bp.route('/courses/<int:course_id>/enroll', methods=['POST'])
@login_required
@student_required
def enroll(course_id):
    course = Course.query.get_or_404(course_id)
    if not course.is_published:
        abort(404)
        
    existing = Enrollment.query.filter_by(student_id=current_user.id, course_id=course.id).first()
    if existing:
        flash('You are already enrolled in this course.', 'info')
    else:
        enrollment = Enrollment(student_id=current_user.id, course_id=course.id)
        db.session.add(enrollment)
        db.session.commit()
        flash('Successfully enrolled in the course!', 'success')
        
    return redirect(url_for('student.course_view', course_id=course.id))

@bp.route('/courses/<int:course_id>')
@login_required
@student_required
def course_view(course_id):
    course = Course.query.get_or_404(course_id)
    enrollment = Enrollment.query.filter_by(student_id=current_user.id, course_id=course.id).first()
    if not enrollment:
        flash('You must enroll to view course content.', 'error')
        return redirect(url_for('student.browse_courses'))
        
    modules = Module.query.filter_by(course_id=course.id).order_by(Module.sequence_no).all()
    progress_records = Progress.query.filter_by(student_id=current_user.id).all()
    completed_module_ids = [p.module_id for p in progress_records if p.is_completed]
    
    return render_template('student/course_view.html', course=course, modules=modules, completed_module_ids=completed_module_ids)

@bp.route('/modules/<int:module_id>')
@login_required
@student_required
def module_viewer(module_id):
    module = Module.query.get_or_404(module_id)
    enrollment = Enrollment.query.filter_by(student_id=current_user.id, course_id=module.course_id).first()
    if not enrollment:
        abort(403)
        
    progress = Progress.query.filter_by(student_id=current_user.id, module_id=module.id).first()
    is_completed = progress.is_completed if progress else False
    
    return render_template('student/module_viewer.html', module=module, is_completed=is_completed)

@bp.route('/modules/<int:module_id>/complete', methods=['POST'])
@login_required
@student_required
def mark_complete(module_id):
    module = Module.query.get_or_404(module_id)
    enrollment = Enrollment.query.filter_by(student_id=current_user.id, course_id=module.course_id).first()
    if not enrollment:
        abort(403)
        
    progress = Progress.query.filter_by(student_id=current_user.id, module_id=module.id).first()
    if not progress:
        progress = Progress(student_id=current_user.id, module_id=module.id, is_completed=True)
        db.session.add(progress)
    else:
        progress.is_completed = True
        
    db.session.commit()
    flash('Module marked as complete.', 'success')
    return redirect(url_for('student.course_view', course_id=module.course_id))

@bp.route('/progress')
@login_required
@student_required
def progress():
    # Calculate overall progress
    enrollments = Enrollment.query.filter_by(student_id=current_user.id).all()
    courses = [e.course for e in enrollments]
    
    course_data = []
    for c in courses:
        total_modules = len(c.modules)
        if total_modules > 0:
            completed = Progress.query.join(Module).filter(
                Progress.student_id == current_user.id,
                Module.course_id == c.id,
                Progress.is_completed == True
            ).count()
            percentage = int((completed / total_modules) * 100)
        else:
            percentage = 0
            
        course_data.append({
            'title': c.title,
            'percentage': percentage
        })
        
    # Quiz scores
    attempts = QuizAttempt.query.filter_by(student_id=current_user.id).all()
    quiz_data = []
    for a in attempts:
        quiz_data.append({
            'title': a.quiz.title,
            'score': a.score,
            'total': a.quiz.total_marks
        })
        
    return render_template('student/progress.html', course_data=course_data, quiz_data=quiz_data)

