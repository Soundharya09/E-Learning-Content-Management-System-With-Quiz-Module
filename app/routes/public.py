from flask import Blueprint, render_template, current_app, send_from_directory

bp = Blueprint('public', __name__)

@bp.route('/')
def index():
    return render_template('public/landing.html')

@bp.route('/uploads/<path:filename>')
def serve_upload(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)

@bp.route('/contact', methods=['GET', 'POST'])
def contact():
    from app.forms.public_forms import ContactForm
    from app.models import ContactMessage
    from app.extensions import db
    from flask import request, jsonify

    form = ContactForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            msg = ContactMessage(
                name=form.name.data,
                email=form.email.data,
                subject=form.subject.data,
                message=form.message.data
            )
            db.session.add(msg)
            db.session.commit()
            return jsonify({'status': 'success', 'message': 'Message sent successfully!'})
        return jsonify({'status': 'error', 'errors': form.errors}), 400
        
    return render_template('public/contact.html', form=form)

