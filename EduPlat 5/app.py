import os
import logging
from flask import Flask
import json

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "default_secret_key_for_dev")

# Simple local database using JSON file
DB_FILE = "local_db.json"

def get_db():
    """Get database data"""
    try:
        if os.path.exists(DB_FILE):
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    except:
        return {}

def save_db(data):
    """Save database data"""
    try:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving database: {e}")

# Initialize database
def init_db():
    """Initialize the database with default data if needed"""
    db = get_db()
    
    if "users" not in db:
        db["users"] = {}
    if "quiz_results" not in db:
        db["quiz_results"] = {}
    if "user_progress" not in db:
        db["user_progress"] = {}
    if "friendships" not in db:
        db["friendships"] = {}
    if "social_activities" not in db:
        db["social_activities"] = {}
    if "minigame_results" not in db:
        db["minigame_results"] = {}
    if "psych_profiles" not in db:
        db["psych_profiles"] = {}
    if "adaptive_profiles" not in db:
        db["adaptive_profiles"] = {}
    if "daily_streaks" not in db:
        db["daily_streaks"] = {}
    if "user_badges" not in db:
        db["user_badges"] = {}
    
    save_db(db)

# Import routes after app creation
from routes import *

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001, debug=True)
