from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.utils.decorators import instructor_required, student_required
from app.extensions import db
from app.models import Module, Quiz, Question, QuizAttempt, Enrollment
from app.forms.quiz_forms import QuizForm, QuestionForm
from app.utils.grading import grade_quiz

bp = Blueprint('quiz', __name__, url_prefix='/quiz')

@bp.route('/instructor/module/<int:module_id>/build', methods=['GET', 'POST'])
@login_required
@instructor_required
def build_quiz(module_id):
    module = Module.query.get_or_404(module_id)
    if module.course.instructor_id != current_user.id:
        abort(403)
        
    quiz = module.quiz
    form = QuizForm(obj=quiz)
    
    if form.validate_on_submit():
        if not quiz:
            quiz = Quiz(module_id=module.id)
            db.session.add(quiz)
        quiz.title = form.title.data
        quiz.time_limit = form.time_limit.data
        db.session.commit()
        flash('Quiz metadata saved.', 'success')
        return redirect(url_for('quiz.build_quiz', module_id=module.id))
        
    question_form = QuestionForm()
    return render_template('instructor/quiz_builder.html', module=module, quiz=quiz, form=form, q_form=question_form)

@bp.route('/instructor/quiz/<int:quiz_id>/add_question', methods=['POST'])
@login_required
@instructor_required
def add_question(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    if quiz.module.course.instructor_id != current_user.id:
        abort(403)
        
    form = QuestionForm()
    if form.validate_on_submit():
        question = Question(
            quiz_id=quiz.id,
            question_text=form.question_text.data,
            option_a=form.option_a.data,
            option_b=form.option_b.data,
            option_c=form.option_c.data or 'N/A',
            option_d=form.option_d.data or 'N/A',
            correct_option=form.correct_option.data,
            marks=form.marks.data
        )
        db.session.add(question)
        quiz.total_marks += form.marks.data
        db.session.commit()
        flash('Question added!', 'success')
    else:
        flash('Failed to add question. Please check inputs.', 'error')
        
    return redirect(url_for('quiz.build_quiz', module_id=quiz.module_id))

@bp.route('/instructor/question/<int:question_id>/delete', methods=['POST'])
@login_required
@instructor_required
def delete_question(question_id):
    question = Question.query.get_or_404(question_id)
    quiz = question.quiz
    if quiz.module.course.instructor_id != current_user.id:
        abort(403)
        
    quiz.total_marks -= question.marks
    db.session.delete(question)
    db.session.commit()
    flash('Question deleted.', 'success')
    return redirect(url_for('quiz.build_quiz', module_id=quiz.module_id))

@bp.route('/student/module/<int:module_id>/take', methods=['GET', 'POST'])
@login_required
@student_required
def take_quiz(module_id):
    module = Module.query.get_or_404(module_id)
    quiz = module.quiz
    if not quiz:
        abort(404)
        
    enrollment = Enrollment.query.filter_by(student_id=current_user.id, course_id=module.course_id).first()
    if not enrollment:
        abort(403)
        
    if request.method == 'POST':
        # Extract submitted answers
        submitted_answers = {}
        for key, val in request.form.items():
            if key.startswith('q_'):
                q_id = key.split('_')[1]
                submitted_answers[q_id] = val
                
        result = grade_quiz(quiz, submitted_answers)
        
        attempt = QuizAttempt(
            student_id=current_user.id,
            quiz_id=quiz.id,
            score=result['score']
        )
        db.session.add(attempt)
        db.session.commit()
        
        # Store result breakdown in session (or recreate it on the result page by passing attempt id)
        # Passing via flash is risky if it's too large, but for a small quiz we can just pass the attempt ID and let the view compute it again, 
        # but the prompt requires a breakdown. We can render it directly.
        return render_template('student/quiz_result.html', quiz=quiz, result=result, attempt=attempt)
        
    return render_template('student/quiz_take.html', module=module, quiz=quiz)
