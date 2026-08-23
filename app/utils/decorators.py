from functools import wraps
from flask import flash, redirect, url_for, abort
from flask_login import current_user

def role_required(*roles):
    def wrapper(fn):
        @wraps(fn)
        def decorated_view(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('auth.login'))
            if current_user.role not in roles:
                flash('You do not have permission to access this page.', 'error')
                abort(403)
            return fn(*args, **kwargs)
        return decorated_view
    return wrapper

def instructor_required(fn):
    return role_required('instructor')(fn)

def student_required(fn):
    return role_required('student')(fn)
