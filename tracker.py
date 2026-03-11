import time
import psutil
import pygetwindow as gw
from pynput import mouse, keyboard
from datetime import datetime, timedelta
from app import app
from database import db
from models import ActivityLog, AppCategory

# Config settings
IDLE_THRESHOLD_SECONDS = 300 # 5 minutes

class FocusTracker:
    def __init__(self):
        self.last_activity_time = time.time()
        self.current_app = None
        self.start_time = None
        
        # Setup listeners for user activity
        self.mouse_listener = mouse.Listener(on_move=self.on_activity, on_click=self.on_activity, on_scroll=self.on_activity)
        self.keyboard_listener = keyboard.Listener(on_press=self.on_activity)
        self.mouse_listener.start()
        self.keyboard_listener.start()

    def on_activity(self, *args):
        self.last_activity_time = time.time()

    def get_active_window(self):
        try:
            window = gw.getActiveWindow()
            if window:
                return window.title
        except Exception:
            pass
        return "Unknown"

    def get_category(self, app_name):
        with app.app_context():
            # Find category logic
            # Simplistic approach: just check by string inclusion for now
            app_name_lower = app_name.lower()
            
            # Later we can check the database user preferences for category
            category = AppCategory.query.filter(AppCategory.app_name.ilike(f'%{app_name_lower}%')).first()
            if category:
                return category.category

            # Default map
            productive = [
                'code', 'pycharm', 'word', 'excel', 'powerpoint', 'notion', 
                'vs code', 'visual studio', 'studio', 'python', 'api.py', 'tracker.py', 
                'app.py', 'chrome', 'brave', 'edge', 'github', 'stackoverflow', 
                'terminal', 'powershell', 'cmd', 'focus detector', 'antigravity',
                'cursor', 'slack', 'teams', 'doc', 'pdf'
            ]
            distracting = [
                'instagram', 'facebook', 'youtube', 'netflix', 'game', 
                'twitter', 'x.com', 'reddit', 'discord', 'whatsapp', 'telegram',
                'tiktok', 'prime video', 'disney', 'spotify'
            ]
            
            for p in productive:
                if p in app_name_lower:
                    return 'productive'
            for d in distracting:
                if d in app_name_lower:
                    return 'distracting'
            
            return 'neutral'

    def log_activity(self, app_name, category, duration, end_time):
        if duration <= 0:
            return
            
        with app.app_context():
            # For this simple background tracker, we assume a single local user for the client app.
            from models import User
            first_user = User.query.first()
            if not first_user:
                print("No user registered yet. Cannot log activity.")
                return

            log = ActivityLog(
                user_id=first_user.id,
                app_name=app_name,
                category=category,
                start_time=self.start_time,
                end_time=end_time,
                duration=duration
            )
            db.session.add(log)
            db.session.commit()
            print(f"Logged: {app_name} [{category}] - {duration}s")

    def run(self):
        print("Focus Tracker started...")
        self.current_app = self.get_active_window()
        self.start_time = datetime.now()

        while True:
            time.sleep(1)
            
            now = datetime.now()
            idle_time = time.time() - self.last_activity_time
            
            # Check if idle
            if idle_time > IDLE_THRESHOLD_SECONDS:
                active_app = "Idle"
            else:
                active_app = self.get_active_window()

            # If app changed or became idle, OR 30 seconds have passed, log it!
            should_log = (active_app != self.current_app) or ((now - self.start_time).total_seconds() >= 30)

            if should_log:
                end_time = now
                duration = int((end_time - self.start_time).total_seconds())
                
                # Check for "Unknown" or empty window titles that might be glitches
                if self.current_app and self.current_app.strip() != "":
                    if self.current_app == "Idle":
                        category = "idle"
                    else:
                        category = self.get_category(self.current_app)
                    
                    self.log_activity(self.current_app, category, duration, end_time)

                self.current_app = active_app
                self.start_time = now

if __name__ == "__main__":
    tracker = FocusTracker()
    tracker.run()
