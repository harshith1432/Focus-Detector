import os
from flask import Flask, render_template
from database import db
from dotenv import load_dotenv

from flask_login import LoginManager

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

from models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Blueprint registrations
from auth import auth as auth_blueprint
app.register_blueprint(auth_blueprint)

from main import main as main_blueprint
app.register_blueprint(main_blueprint)

from api import api as api_blueprint
app.register_blueprint(api_blueprint, url_prefix='/api')

if __name__ == '__main__':
    # Start the focus tracker in a background thread
    # WERKZEUG_RUN_MAIN ensures it only runs once and not twice due to the Flask reloader
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true" or not app.debug:
        import threading
        from tracker import FocusTracker
        
        def start_tracker():
            try:
                tracker = FocusTracker()
                tracker.run()
            except Exception as e:
                print(f"Tracker failed to start: {e}")
                
        tracker_thread = threading.Thread(target=start_tracker, daemon=True)
        tracker_thread.start()

    app.run(debug=True)
