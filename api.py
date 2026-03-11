from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from models import ActivityLog, ProductivitySummary, AppCategory
from database import db
from datetime import datetime, date

api = Blueprint('api', __name__)

@api.route('/analytics/daily')
@login_required
def daily_analytics():
    # Summarize today's analytics for the current user
    today = date.today()
    logs = ActivityLog.query.filter_by(user_id=current_user.id).filter(
        db.func.date(ActivityLog.start_time) == today
    ).all()

    productive = sum(log.duration for log in logs if log.category == 'productive')
    distracting = sum(log.duration for log in logs if log.category == 'distracting')
    idle = sum(log.duration for log in logs if log.category == 'idle')
    neutral = sum(log.duration for log in logs if log.category == 'neutral')
    
    total_active = productive + distracting + neutral
    focus_score = (productive / total_active * 100) if total_active > 0 else 0

    return jsonify({
        'productive': productive,
        'distracting': distracting,
        'idle': idle,
        'neutral': neutral,
        'focus_score': round(focus_score, 2),
        'total_active': total_active
    })

@api.route('/logs')
@login_required
def get_logs():
    # Return recent logs for the current user
    logs = ActivityLog.query.filter_by(user_id=current_user.id).order_by(ActivityLog.start_time.desc()).limit(50).all()
    
    log_data = [{
        'id': log.id,
        'app_name': log.app_name,
        'category': log.category.capitalize(),
        'start_time': log.start_time.strftime('%I:%M %p'),
        'duration': log.duration, # in seconds
        'duration_str': f"{log.duration // 60}m {log.duration % 60}s"
    } for log in logs]
    
    return jsonify(log_data)

@api.route('/rules', methods=['POST'])
@login_required
def save_rule():
    data = request.get_json()
    if not data or 'app_name' not in data or 'category' not in data:
        return jsonify({'error': 'Missing data'}), 400
        
    app_name = data['app_name'].strip()
    category = data['category'].strip()
    
    if not app_name or not category:
        return jsonify({'error': 'Invalid data'}), 400
    
    # check if rule exists for user
    rule = AppCategory.query.filter_by(user_id=current_user.id, app_name=app_name).first()
    if rule:
        rule.category = category
    else:
        rule = AppCategory(user_id=current_user.id, app_name=app_name, category=category)
        db.session.add(rule)
        
    db.session.commit()
    
    return jsonify({'message': 'Rule saved successfully'})
