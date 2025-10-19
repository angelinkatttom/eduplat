import uuid
from datetime import datetime
import json
import os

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

# Mock db object to maintain compatibility
class MockDB:
    def get(self, key, default=None):
        data = get_db()
        return data.get(key, default)
    
    def __setitem__(self, key, value):
        data = get_db()
        data[key] = value
        save_db(data)

db = MockDB()

class User:
    def __init__(self, username, email):
        self.id = str(uuid.uuid4())
        self.username = username
        self.email = email
        self.created_at = datetime.now().isoformat()
    
    def save(self):
        users = db.get("users", {})
        users[self.id] = {
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at
        }
        db["users"] = users
        return self
    
    @staticmethod
    def get_by_id(user_id):
        users = db.get("users", {})
        if user_id in users:
            user_data = users[user_id]
            user = User(user_data["username"], user_data["email"])
            user.id = user_id
            user.created_at = user_data["created_at"]
            return user
        return None
    
    @staticmethod
    def get_or_create_default():
        """Get or create a default user for this MVP"""
        users = db.get("users", {})
        if not users:
            user = User("Student", "student@example.com")
            user.save()
            return user
        # Return first user
        user_id = list(users.keys())[0]
        return User.get_by_id(user_id)

class QuizResult:
    def __init__(self, user_id, topic_id, score, total_questions):
        self.id = str(uuid.uuid4())
        self.user_id = user_id
        self.topic_id = topic_id
        self.score = score
        self.total_questions = total_questions
        self.completed_at = datetime.now().isoformat()
    
    def save(self):
        results = db.get("quiz_results", {})
        results[self.id] = {
            "user_id": self.user_id,
            "topic_id": self.topic_id,
            "score": self.score,
            "total_questions": self.total_questions,
            "completed_at": self.completed_at
        }
        db["quiz_results"] = results
        return self
    
    @staticmethod
    def get_by_user_id(user_id):
        results = db.get("quiz_results", {})
        user_results = []
        for result_id, result_data in results.items():
            if result_data["user_id"] == user_id:
                result = QuizResult(
                    result_data["user_id"],
                    result_data["topic_id"],
                    result_data["score"],
                    result_data["total_questions"]
                )
                result.id = result_id
                result.completed_at = result_data["completed_at"]
                user_results.append(result)
        return user_results

class UserProgress:
    def __init__(self, user_id):
        self.user_id = user_id
        self.completed_topics = []
        self.total_score = 0
        self.level = "Bronze"
    
    def save(self):
        progress = db.get("user_progress", {})
        progress[self.user_id] = {
            "completed_topics": self.completed_topics,
            "total_score": self.total_score,
            "level": self.level
        }
        db["user_progress"] = progress
        return self
    
    @staticmethod
    def get_by_user_id(user_id):
        progress_data = db.get("user_progress", {})
        if user_id in progress_data:
            progress = UserProgress(user_id)
            data = progress_data[user_id]
            progress.completed_topics = data["completed_topics"]
            progress.total_score = data["total_score"]
            progress.level = data["level"]
            return progress
        return UserProgress(user_id)
    
    def update_progress(self, topic_id, score):
        if topic_id not in self.completed_topics:
            self.completed_topics.append(topic_id)
        self.total_score += score
        
        # Update level based on score
        if self.total_score >= 100:
            self.level = "Gold"
        elif self.total_score >= 50:
            self.level = "Silver"
        else:
            self.level = "Bronze"
        
        self.save()


class Friendship:
    def __init__(self, user_id, friend_id, status="pending"):
        self.id = str(uuid.uuid4())
        self.user_id = user_id  # user who sent the request
        self.friend_id = friend_id  # user who received the request
        self.status = status  # pending, accepted, declined
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def save(self):
        friendships = db.get("friendships", {})
        friendships[self.id] = {
            "user_id": self.user_id,
            "friend_id": self.friend_id,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
        db["friendships"] = friendships
        return self
    
    def accept(self):
        """Accept friend request"""
        self.status = "accepted"
        self.updated_at = datetime.now().isoformat()
        self.save()
        return self
    
    def decline(self):
        """Decline friend request"""
        self.status = "declined"
        self.updated_at = datetime.now().isoformat()
        self.save()
        return self
    
    @staticmethod
    def get_by_id(friendship_id):
        friendships = db.get("friendships", {})
        if friendship_id in friendships:
            data = friendships[friendship_id]
            friendship = Friendship(data["user_id"], data["friend_id"], data["status"])
            friendship.id = friendship_id
            friendship.created_at = data["created_at"]
            friendship.updated_at = data["updated_at"]
            return friendship
        return None
    
    @staticmethod
    def get_user_friends(user_id, status="accepted"):
        """Get all friends for a user with given status"""
        friendships = db.get("friendships", {})
        friends = []
        
        for friendship_data in friendships.values():
            if friendship_data["status"] == status:
                if friendship_data["user_id"] == user_id:
                    # User sent the request
                    friend_user = User.get_by_id(friendship_data["friend_id"])
                    if friend_user:
                        friends.append(friend_user)
                elif friendship_data["friend_id"] == user_id:
                    # User received the request
                    friend_user = User.get_by_id(friendship_data["user_id"])
                    if friend_user:
                        friends.append(friend_user)
        
        return friends
    
    @staticmethod
    def get_friend_requests(user_id):
        """Get pending friend requests for a user"""
        friendships = db.get("friendships", {})
        requests = []
        
        for friendship_id, friendship_data in friendships.items():
            if (friendship_data["friend_id"] == user_id and 
                friendship_data["status"] == "pending"):
                friendship = Friendship(
                    friendship_data["user_id"],
                    friendship_data["friend_id"],
                    friendship_data["status"]
                )
                friendship.id = friendship_id
                friendship.created_at = friendship_data["created_at"]
                friendship.updated_at = friendship_data["updated_at"]
                requests.append(friendship)
        
        return requests
    
    @staticmethod
    def find_friendship(user_id, friend_id):
        """Find existing friendship between two users"""
        friendships = db.get("friendships", {})
        
        for friendship_id, friendship_data in friendships.items():
            if ((friendship_data["user_id"] == user_id and friendship_data["friend_id"] == friend_id) or
                (friendship_data["user_id"] == friend_id and friendship_data["friend_id"] == user_id)):
                friendship = Friendship(
                    friendship_data["user_id"],
                    friendship_data["friend_id"],
                    friendship_data["status"]
                )
                friendship.id = friendship_id
                friendship.created_at = friendship_data["created_at"]
                friendship.updated_at = friendship_data["updated_at"]
                return friendship
        
        return None
    
    @staticmethod
    def send_friend_request(user_id, friend_id):
        """Send a friend request"""
        # Check if friendship already exists
        existing = Friendship.find_friendship(user_id, friend_id)
        if existing:
            return existing
        
        # Create new friend request
        friendship = Friendship(user_id, friend_id)
        friendship.save()
        return friendship


class MinigameResult:
    """Store results from educational minigames"""
    def __init__(self, user_id, lesson_id, game_type, score, max_score, time_taken=None):
        self.id = str(uuid.uuid4())
        self.user_id = user_id
        self.lesson_id = lesson_id
        self.game_type = game_type  # "timeline", "character_match", "map_quest", "historical_quiz", "word_assembly", "memory_cards"
        self.score = score
        self.max_score = max_score
        self.time_taken = time_taken  # in seconds
        self.completed_at = datetime.now().isoformat()
    
    def save(self):
        results = db.get("minigame_results", {})
        results[self.id] = {
            "user_id": self.user_id,
            "lesson_id": self.lesson_id,
            "game_type": self.game_type,
            "score": self.score,
            "max_score": self.max_score,
            "time_taken": self.time_taken,
            "completed_at": self.completed_at
        }
        db["minigame_results"] = results
        return self
    
    @staticmethod
    def get_by_user_and_lesson(user_id, lesson_id):
        """Get all minigame results for a user and lesson"""
        results = db.get("minigame_results", {})
        user_results = []
        
        for result_id, result_data in results.items():
            if (result_data["user_id"] == user_id and 
                result_data["lesson_id"] == lesson_id):
                result = MinigameResult(
                    result_data["user_id"],
                    result_data["lesson_id"],
                    result_data["game_type"],
                    result_data["score"],
                    result_data["max_score"],
                    result_data.get("time_taken")
                )
                result.id = result_id
                result.completed_at = result_data["completed_at"]
                user_results.append(result)
        
        return user_results
    
    @staticmethod
    def get_user_best_scores(user_id):
        """Get user's best scores for each game type"""
        results = db.get("minigame_results", {})
        best_scores = {}
        
        for result_data in results.values():
            if result_data["user_id"] == user_id:
                game_type = result_data["game_type"]
                score = result_data["score"]
                
                if game_type not in best_scores or score > best_scores[game_type]:
                    best_scores[game_type] = score
        
        return best_scores

class SocialActivity:
    """Track social activities for sharing with friends"""
    def __init__(self, user_id, activity_type, data):
        self.id = str(uuid.uuid4())
        self.user_id = user_id
        self.activity_type = activity_type  # "lesson_completed", "level_up", "quiz_perfect", "minigame_high_score"
        self.data = data  # additional data about the activity
        self.created_at = datetime.now().isoformat()
    
    def save(self):
        activities = db.get("social_activities", {})
        activities[self.id] = {
            "user_id": self.user_id,
            "activity_type": self.activity_type,
            "data": self.data,
            "created_at": self.created_at
        }
        db["social_activities"] = activities
        return self
    
    @staticmethod
    def get_friends_feed(user_id, limit=20):
        """Get activity feed from user's friends"""
        # Get user's friends
        friends = Friendship.get_user_friends(user_id)
        friend_ids = [friend.id for friend in friends]
        
        # Get activities from friends
        activities = db.get("social_activities", {})
        feed = []
        
        for activity_id, activity_data in activities.items():
            if activity_data["user_id"] in friend_ids:
                activity = SocialActivity(
                    activity_data["user_id"],
                    activity_data["activity_type"],
                    activity_data["data"]
                )
                activity.id = activity_id
                activity.created_at = activity_data["created_at"]
                feed.append(activity)
        
        # Sort by creation time (newest first) and limit
        feed.sort(key=lambda x: x.created_at, reverse=True)
        return feed[:limit]
    
    @staticmethod
    def create_activity(user_id, activity_type, data):
        """Create and save a new social activity"""
        activity = SocialActivity(user_id, activity_type, data)
        activity.save()
        return activity


class UserPsychProfile:
    """User's psychological profile including various personality assessments"""
    def __init__(self, user_id):
        self.user_id = user_id
        self.psychotype = None  # "analyst", "diplomat", "sentinel", "explorer"
        self.learning_style = None  # "visual", "auditory", "kinesthetic", "reading_writing"
        self.motivation_type = None  # "achievement", "affiliation", "power", "autonomy"
        self.temperament = None  # "sanguine", "choleric", "melancholic", "phlegmatic"
        self.intelligence_type = None  # "logical", "linguistic", "spatial", "musical", "bodily", "interpersonal", "intrapersonal", "naturalistic"
        self.concentration_level = "medium"  # "low", "medium", "high"
        self.stress_tolerance = "medium"  # "low", "medium", "high"
        self.social_preference = "balanced"  # "introvert", "extrovert", "balanced"
        self.avatar_appearance = None  # JSON with avatar customization
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def save(self):
        profiles = db.get("psych_profiles", {})
        profiles[self.user_id] = {
            "psychotype": self.psychotype,
            "learning_style": self.learning_style,
            "motivation_type": self.motivation_type,
            "temperament": self.temperament,
            "intelligence_type": self.intelligence_type,
            "concentration_level": self.concentration_level,
            "stress_tolerance": self.stress_tolerance,
            "social_preference": self.social_preference,
            "avatar_appearance": self.avatar_appearance,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
        db["psych_profiles"] = profiles
        return self
    
    @staticmethod
    def get_by_user_id(user_id):
        profiles = db.get("psych_profiles", {})
        if user_id in profiles:
            profile = UserPsychProfile(user_id)
            data = profiles[user_id]
            profile.psychotype = data.get("psychotype")
            profile.learning_style = data.get("learning_style")
            profile.motivation_type = data.get("motivation_type")
            profile.temperament = data.get("temperament")
            profile.intelligence_type = data.get("intelligence_type")
            profile.concentration_level = data.get("concentration_level", "medium")
            profile.stress_tolerance = data.get("stress_tolerance", "medium")
            profile.social_preference = data.get("social_preference", "balanced")
            profile.avatar_appearance = data.get("avatar_appearance")
            profile.created_at = data.get("created_at")
            profile.updated_at = data.get("updated_at")
            return profile
        return UserPsychProfile(user_id)
    
    def update_test_result(self, test_type, result):
        """Update a specific test result"""
        if test_type == "psychotype":
            self.psychotype = result
        elif test_type == "learning_style":
            self.learning_style = result
        elif test_type == "motivation_type":
            self.motivation_type = result
        elif test_type == "temperament":
            self.temperament = result
        elif test_type == "intelligence_type":
            self.intelligence_type = result
        elif test_type == "concentration_level":
            self.concentration_level = result
        elif test_type == "stress_tolerance":
            self.stress_tolerance = result
        elif test_type == "social_preference":
            self.social_preference = result
        
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_avatar_appearance(self, appearance_data):
        """Update avatar appearance"""
        self.avatar_appearance = appearance_data
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def get_completion_percentage(self):
        """Get percentage of completed tests"""
        tests = [
            self.psychotype, self.learning_style, self.motivation_type,
            self.temperament, self.intelligence_type
        ]
        completed = sum(1 for test in tests if test is not None)
        return int((completed / len(tests)) * 100)
        
    def __getitem__(self, key):
        """Allow dictionary-style access for templates"""
        return getattr(self, key, None)
    
    def get_personality_summary(self):
        """Get a text summary of the personality profile"""
        summaries = {
            "psychotype": {
                "analyst": "Аналитик - любит логику и системность",
                "diplomat": "Дипломат - ценит гармонию и сотрудничество", 
                "sentinel": "Страж - надёжный и ответственный",
                "explorer": "Искатель - творческий и гибкий"
            },
            "learning_style": {
                "visual": "Визуал - лучше учится через картинки и схемы",
                "auditory": "Аудиал - предпочитает слушать и обсуждать",
                "kinesthetic": "Кинестетик - учится через движение и практику",
                "reading_writing": "Чтец/писатель - любит текст и письменные задания"
            },
            "temperament": {
                "sanguine": "Сангвиник - общительный и оптимистичный",
                "choleric": "Холерик - активный и целеустремлённый",
                "melancholic": "Меланхолик - вдумчивый и чувствительный",
                "phlegmatic": "Флегматик - спокойный и уравновешенный"
            }
        }
        
        summary = []
        for category, value in [("psychotype", self.psychotype), 
                               ("learning_style", self.learning_style),
                               ("temperament", self.temperament)]:
            if value and category in summaries:
                summary.append(summaries[category].get(value, ""))
        
        return "; ".join(summary) if summary else "Профиль ещё не заполнен"
