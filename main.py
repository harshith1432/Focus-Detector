from flask import Blueprint, render_template
from flask_login import login_required, current_user

main = Blueprint('main', __name__)

@main.route('/')
@login_required
def dashboard():
    return render_template('dashboard.html', name=current_user.name)

@main.route('/logs')
@login_required
def logs():
    return render_template('logs.html')

@main.route('/settings')
@login_required
def settings():
    return render_template('settings.html')

@main.route('/focus')
@login_required
def focus():
    return render_template('focus.html')
