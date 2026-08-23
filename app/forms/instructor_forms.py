from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileSize
from wtforms import StringField, TextAreaField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, Optional

class CourseForm(FlaskForm):
    title = StringField('Course Title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[Optional()])
    category = StringField('Category', validators=[Optional(), Length(max=100)])
    is_published = BooleanField('Publish Immediately')
    # Thumbnail URL or path (simplified as text for now, could be FileField)
    thumbnail = StringField('Thumbnail URL', validators=[Optional(), Length(max=255)])
    submit = SubmitField('Save Course')

class ModuleForm(FlaskForm):
    title = StringField('Module Title', validators=[DataRequired(), Length(max=200)])
    content_type = SelectField('Content Type', choices=[('video', 'Video'), ('pdf', 'PDF'), ('notes', 'Notes')], validators=[DataRequired()])
    # File upload handling
    file_upload = FileField('Upload Content File', validators=[
        Optional(), 
        FileAllowed(['pdf', 'mp4', 'docx', 'txt'], 'Only PDFs, Videos (mp4), and documents are allowed.'),
        # 50MB limit validation handled globally but good to add if custom validators are built
    ])
    sequence_no = StringField('Sequence Number (Optional)', validators=[Optional()])
    submit = SubmitField('Save Module')
