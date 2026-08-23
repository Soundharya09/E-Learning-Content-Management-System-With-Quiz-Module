import os
from werkzeug.utils import secure_filename
from flask import current_app
import uuid

ALLOWED_EXTENSIONS = {'pdf', 'mp4', 'docx', 'txt'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_upload(file):
    if not file or not allowed_file(file.filename):
        return None
    
    # Generate unique filename to avoid collisions
    ext = file.filename.rsplit('.', 1)[1].lower()
    unique_filename = f"{uuid.uuid4().hex}.{ext}"
    
    upload_dir = current_app.config['UPLOAD_FOLDER']
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir, exist_ok=True)
        
    save_path = os.path.join(upload_dir, unique_filename)
    file.save(save_path)
    
    # Return relative path for database storage (e.g. 'uuid.pdf')
    return unique_filename
