from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.utils.decorators import instructor_required
from app.extensions import db
from app.models import Course, Module, User, Enrollment
from app.forms.instructor_forms import CourseForm, ModuleForm
from app.utils.file_handling import save_upload

bp = Blueprint('instructor', __name__, url_prefix='/instructor')

@bp.route('/dashboard')
@login_required
@instructor_required
def dashboard():
    courses = Course.query.filter_by(instructor_id=current_user.id).all()
    total_students = Enrollment.query.join(Course).filter(Course.instructor_id == current_user.id).count()
    return render_template('instructor/dashboard.html', courses=courses, total_students=total_students)

@bp.route('/courses/create', methods=['GET', 'POST'])
@login_required
@instructor_required
def create_course():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(
            title=form.title.data,
            description=form.description.data,
            category=form.category.data,
            thumbnail=form.thumbnail.data,
            is_published=form.is_published.data,
            instructor_id=current_user.id
        )
        db.session.add(course)
        db.session.commit()
        flash('Course created successfully!', 'success')
        return redirect(url_for('instructor.course_detail', course_id=course.id))
    return render_template('instructor/course_form.html', form=form, title='Create Course')

@bp.route('/courses/<int:course_id>')
@login_required
@instructor_required
def course_detail(course_id):
    course = Course.query.get_or_404(course_id)
    if course.instructor_id != current_user.id:
        abort(403)
    modules = Module.query.filter_by(course_id=course.id).order_by(Module.sequence_no).all()
    return render_template('instructor/course_detail.html', course=course, modules=modules)

@bp.route('/courses/<int:course_id>/edit', methods=['GET', 'POST'])
@login_required
@instructor_required
def edit_course(course_id):
    course = Course.query.get_or_404(course_id)
    if course.instructor_id != current_user.id:
        abort(403)
    
    form = CourseForm(obj=course)
    if form.validate_on_submit():
        course.title = form.title.data
        course.description = form.description.data
        course.category = form.category.data
        course.thumbnail = form.thumbnail.data
        course.is_published = form.is_published.data
        db.session.commit()
        flash('Course updated successfully!', 'success')
        return redirect(url_for('instructor.course_detail', course_id=course.id))
    
    return render_template('instructor/course_form.html', form=form, title='Edit Course')

@bp.route('/courses/<int:course_id>/modules/create', methods=['GET', 'POST'])
@login_required
@instructor_required
def create_module(course_id):
    course = Course.query.get_or_404(course_id)
    if course.instructor_id != current_user.id:
        abort(403)
        
    form = ModuleForm()
    if form.validate_on_submit():
        # Handle file upload
        file = form.file_upload.data
        content_path = save_upload(file) if file else None
        
        if not content_path and not request.form.get('video_url'):
             # If it's a video and no file was uploaded, maybe they provided a URL? We can just store None for now, but usually they must upload.
             if form.content_type.data in ['pdf', 'notes', 'video'] and not file:
                 flash('A file upload is required.', 'error')
                 return render_template('instructor/module_form.html', form=form, course=course)

        # Calculate next sequence number
        last_mod = Module.query.filter_by(course_id=course.id).order_by(Module.sequence_no.desc()).first()
        seq_no = (last_mod.sequence_no + 1) if last_mod else 1
        
        module = Module(
            course_id=course.id,
            title=form.title.data,
            content_type=form.content_type.data,
            content_path=content_path,
            sequence_no=seq_no
        )
        db.session.add(module)
        db.session.commit()
        flash('Module created successfully!', 'success')
        return redirect(url_for('instructor.course_detail', course_id=course.id))
        
    return render_template('instructor/module_form.html', form=form, course=course)

@bp.route('/modules/<int:module_id>/edit', methods=['GET', 'POST'])
@login_required
@instructor_required
def edit_module(module_id):
    module = Module.query.get_or_404(module_id)
    course = Course.query.get_or_404(module.course_id)
    if course.instructor_id != current_user.id:
        abort(403)
        
    form = ModuleForm(obj=module)
    if form.validate_on_submit():
        module.title = form.title.data
        module.content_type = form.content_type.data
        
        file = form.file_upload.data
        if file:
            module.content_path = save_upload(file)
            
        db.session.commit()
        flash('Module updated successfully!', 'success')
        return redirect(url_for('instructor.course_detail', course_id=course.id))
        
    return render_template('instructor/module_form.html', form=form, course=course, is_edit=True)

@bp.route('/modules/<int:module_id>/delete', methods=['POST'])
@login_required
@instructor_required
def delete_module(module_id):
    module = Module.query.get_or_404(module_id)
    course = Course.query.get_or_404(module.course_id)
    if course.instructor_id != current_user.id:
        abort(403)
        
    db.session.delete(module)
    db.session.commit()
    flash('Module deleted successfully!', 'success')
    return redirect(url_for('instructor.course_detail', course_id=course.id))

@bp.route('/analytics')
@login_required
@instructor_required
def analytics():
    # Fetch instructor courses
    courses = Course.query.filter_by(instructor_id=current_user.id).all()
    
    # Chart 1: Enrollments per course
    enrollment_data = []
    for c in courses:
        count = Enrollment.query.filter_by(course_id=c.id).count()
        enrollment_data.append({
            'title': c.title,
            'count': count
        })
        
    # Chart 2: Average Quiz Scores
    from app.models import Quiz, QuizAttempt
    quiz_data = []
    quizzes = Quiz.query.join(Module).join(Course).filter(Course.instructor_id == current_user.id).all()
    for q in quizzes:
        attempts = QuizAttempt.query.filter_by(quiz_id=q.id).all()
        if attempts:
            avg_score = sum(a.score for a in attempts) / len(attempts)
            # Normalize to percentage
            percentage = int((avg_score / q.total_marks) * 100) if q.total_marks > 0 else 0
        else:
            percentage = 0
            
        quiz_data.append({
            'title': q.title,
            'avg_percentage': percentage
        })

    return render_template('instructor/analytics.html', enrollment_data=enrollment_data, quiz_data=quiz_data)

@bp.route('/quizzes')
@login_required
@instructor_required
def quizzes():
    from app.models import Quiz
    quizzes = Quiz.query.join(Module).join(Course).filter(Course.instructor_id == current_user.id).all()
    return render_template('instructor/quizzes.html', quizzes=quizzes)

@bp.route('/students')
@login_required
@instructor_required
def students():
    enrollments = Enrollment.query.join(Course).filter(Course.instructor_id == current_user.id).all()
    
    student_dict = {}
    for e in enrollments:
        if e.student.id not in student_dict:
            student_dict[e.student.id] = {
                'student': e.student,
                'enrolled_at': e.enrolled_at,
                'courses': []
            }
        student_dict[e.student.id]['courses'].append(e.course)
        
    return render_template('instructor/students.html', students=student_dict.values())

