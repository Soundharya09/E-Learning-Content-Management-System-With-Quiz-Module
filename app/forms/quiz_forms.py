from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional

class QuizForm(FlaskForm):
    title = StringField('Quiz Title', validators=[DataRequired()])
    time_limit = IntegerField('Time Limit (minutes)', validators=[Optional()])
    submit = SubmitField('Save Quiz Metadata')

class QuestionForm(FlaskForm):
    question_text = TextAreaField('Question Text', validators=[DataRequired()])
    option_a = StringField('Option A', validators=[DataRequired()])
    option_b = StringField('Option B', validators=[DataRequired()])
    option_c = StringField('Option C', validators=[Optional()])
    option_d = StringField('Option D', validators=[Optional()])
    correct_option = SelectField('Correct Option', choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')], validators=[DataRequired()])
    marks = IntegerField('Marks', validators=[DataRequired()], default=1)
    submit = SubmitField('Save Question')
