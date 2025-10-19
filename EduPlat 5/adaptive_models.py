"""
Extended models for adaptive learning system
Расширенные модели для адаптивного обучения
"""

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


class AdaptiveStudentProfile:
    """
    Расширенный профиль ученика с научно-обоснованными тестами
    Extended student profile with science-based assessments
    """
    
    def __init__(self, user_id):
        self.user_id = user_id
        
        # Teaching Style Preference
        self.teaching_style = None  # "energetic", "calm", "supportive", "strict", "humorous"
        self.teaching_style_scores = None  # {"energetic": 10, "calm": 8, ...}
        
        # VARK Learning Style - процентное распределение
        self.vark_scores = None  # {"V": 30, "A": 25, "R": 20, "K": 25}
        self.vark_dominant = None  # "V", "A", "R", or "K"
        
        # Attention Type - Sohlberg & Mateer model
        self.attention_type = None  # "alternating", "selective", "sustained", "divided"
        self.attention_scores = None  # {"alternating": 10, "selective": 15, ...}
        
        # Cognitive Abilities
        self.cognitive_profile = None  # "memory_strong", "logic_strong", "speed_strong", "balanced"
        self.cognitive_memory = None  # percentage
        self.cognitive_logic = None  # percentage
        self.cognitive_speed = None  # percentage
        
        # Temperament - Eysenck model
        self.temperament_type = None  # "Сангвиник", "Холерик", "Флегматик", "Меланхолик"
        self.temperament_icon = None  # emoji icon
        self.temperament_description = None  # short description
        self.temperament_extraversion = None  # percentage
        self.temperament_stability = None  # percentage
        
        # Smeshariki Character Match - игровой психотип
        self.smeshariki_character = None  # "krosh", "nyusha", "losyash", "sovunya", "ezhik", "barash"
        self.smeshariki_name = None  # "Крош", "Нюша", etc.
        self.smeshariki_icon = None  # emoji icon
        self.smeshariki_description = None  # character description
        self.smeshariki_traits = None  # key traits
        
        # Jung/Eysenck Personality Dimensions
        self.personality_type = None  # 4-letter code like "ENTJ"
        self.personality_dimensions = None  # {"EI": "E", "NS": "N", "TF": "T", "JP": "J"}
        self.personality_scores = None  # {"E": 12, "S": 8, "T": 10, "J": 14}
        
        # Motivation - Self-Determination Theory
        self.motivation_type = None  # "intrinsic" or "extrinsic"
        self.motivation_needs = None  # {"autonomy": 12, "competence": 10, "relatedness": 8}
        
        # Locus of Control - Rotter scale
        self.locus_of_control = None  # "internal", "external", or "balanced"
        self.locus_percentages = None  # {"internal": 70, "external": 30}
        
        # Emotional State - PANAS + Cognitive Load (обновляется перед каждым уроком)
        self.current_emotional_state = None  # "optimal", "good", "moderate", "low_energy"
        self.energy_level = 3  # 1-5
        self.cognitive_load = 3  # 1-5
        self.positive_affect = 3  # 1-5
        self.negative_affect = 2  # 1-5
        
        # Timestamps
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.last_emotional_check = None
    
    def save(self):
        """Save profile to database"""
        data = get_db()
        profiles = data.get("adaptive_profiles", {})
        profiles[self.user_id] = self.to_dict()
        data["adaptive_profiles"] = profiles
        save_db(data)
        return self
    
    def to_dict(self):
        """Convert to dictionary for storage"""
        return {
            "user_id": self.user_id,
            "teaching_style": self.teaching_style,
            "teaching_style_scores": self.teaching_style_scores,
            "vark_scores": self.vark_scores,
            "vark_dominant": self.vark_dominant,
            "attention_type": self.attention_type,
            "attention_scores": self.attention_scores,
            "cognitive_profile": self.cognitive_profile,
            "cognitive_memory": self.cognitive_memory,
            "cognitive_logic": self.cognitive_logic,
            "cognitive_speed": self.cognitive_speed,
            "temperament_type": self.temperament_type,
            "temperament_icon": self.temperament_icon,
            "temperament_description": self.temperament_description,
            "temperament_extraversion": self.temperament_extraversion,
            "temperament_stability": self.temperament_stability,
            "smeshariki_character": self.smeshariki_character,
            "smeshariki_name": self.smeshariki_name,
            "smeshariki_icon": self.smeshariki_icon,
            "smeshariki_description": self.smeshariki_description,
            "smeshariki_traits": self.smeshariki_traits,
            "personality_type": self.personality_type,
            "personality_dimensions": self.personality_dimensions,
            "personality_scores": self.personality_scores,
            "motivation_type": self.motivation_type,
            "motivation_needs": self.motivation_needs,
            "locus_of_control": self.locus_of_control,
            "locus_percentages": self.locus_percentages,
            "current_emotional_state": self.current_emotional_state,
            "energy_level": self.energy_level,
            "cognitive_load": self.cognitive_load,
            "positive_affect": self.positive_affect,
            "negative_affect": self.negative_affect,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "last_emotional_check": self.last_emotional_check
        }
    
    @staticmethod
    def get_by_user_id(user_id):
        """Get profile by user ID"""
        data = get_db()
        profiles = data.get("adaptive_profiles", {})
        if user_id in profiles:
            profile = AdaptiveStudentProfile(user_id)
            data = profiles[user_id]
            
            profile.teaching_style = data.get("teaching_style")
            profile.teaching_style_scores = data.get("teaching_style_scores")
            profile.vark_scores = data.get("vark_scores")
            profile.vark_dominant = data.get("vark_dominant")
            profile.attention_type = data.get("attention_type")
            profile.attention_scores = data.get("attention_scores")
            profile.cognitive_profile = data.get("cognitive_profile")
            profile.cognitive_memory = data.get("cognitive_memory")
            profile.cognitive_logic = data.get("cognitive_logic")
            profile.cognitive_speed = data.get("cognitive_speed")
            profile.temperament_type = data.get("temperament_type")
            profile.temperament_icon = data.get("temperament_icon")
            profile.temperament_description = data.get("temperament_description")
            profile.temperament_extraversion = data.get("temperament_extraversion")
            profile.temperament_stability = data.get("temperament_stability")
            profile.smeshariki_character = data.get("smeshariki_character")
            profile.smeshariki_name = data.get("smeshariki_name")
            profile.smeshariki_icon = data.get("smeshariki_icon")
            profile.smeshariki_description = data.get("smeshariki_description")
            profile.smeshariki_traits = data.get("smeshariki_traits")
            profile.personality_type = data.get("personality_type")
            profile.personality_dimensions = data.get("personality_dimensions")
            profile.personality_scores = data.get("personality_scores")
            profile.motivation_type = data.get("motivation_type")
            profile.motivation_needs = data.get("motivation_needs")
            profile.locus_of_control = data.get("locus_of_control")
            profile.locus_percentages = data.get("locus_percentages")
            profile.current_emotional_state = data.get("current_emotional_state")
            profile.energy_level = data.get("energy_level", 3)
            profile.cognitive_load = data.get("cognitive_load", 3)
            profile.positive_affect = data.get("positive_affect", 3)
            profile.negative_affect = data.get("negative_affect", 2)
            profile.created_at = data.get("created_at")
            profile.updated_at = data.get("updated_at")
            profile.last_emotional_check = data.get("last_emotional_check")
            
            return profile
        return AdaptiveStudentProfile(user_id)
    
    def update_teaching_style(self, dominant_style, scores):
        """Update teaching style preference"""
        self.teaching_style = dominant_style
        self.teaching_style_scores = scores
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_vark(self, vark_scores):
        """Update VARK learning style scores"""
        self.vark_scores = vark_scores
        self.vark_dominant = max(vark_scores, key=vark_scores.get)
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_cognitive_abilities(self, profile, memory, logic, speed):
        """Update cognitive abilities profile"""
        self.cognitive_profile = profile
        self.cognitive_memory = memory
        self.cognitive_logic = logic
        self.cognitive_speed = speed
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_temperament(self, temperament_type, icon, description, extraversion, stability):
        """Update temperament profile"""
        self.temperament_type = temperament_type
        self.temperament_icon = icon
        self.temperament_description = description
        self.temperament_extraversion = extraversion
        self.temperament_stability = stability
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_smeshariki(self, character, name, icon, description, traits):
        """Update Smeshariki character match"""
        self.smeshariki_character = character
        self.smeshariki_name = name
        self.smeshariki_icon = icon
        self.smeshariki_description = description
        self.smeshariki_traits = traits
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_attention(self, attention_type, attention_scores):
        """Update attention type"""
        self.attention_type = attention_type
        self.attention_scores = attention_scores
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_personality(self, personality_type, dimensions, scores):
        """Update personality dimensions"""
        self.personality_type = personality_type
        self.personality_dimensions = dimensions
        self.personality_scores = scores
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_motivation(self, motivation_type, needs):
        """Update motivation profile"""
        self.motivation_type = motivation_type
        self.motivation_needs = needs
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_locus_of_control(self, locus_type, percentages):
        """Update locus of control"""
        self.locus_of_control = locus_type
        self.locus_percentages = percentages
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def update_emotional_state(self, state, energy, cognitive_load, positive_affect, negative_affect):
        """Update current emotional state (done before each lesson)"""
        self.current_emotional_state = state
        self.energy_level = energy
        self.cognitive_load = cognitive_load
        self.positive_affect = positive_affect
        self.negative_affect = negative_affect
        self.last_emotional_check = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
        self.save()
    
    def get_profile_for_adaptation(self):
        """Get profile data formatted for adaptation engine"""
        return {
            "vark_scores": self.vark_scores or {"V": 25, "A": 25, "R": 25, "K": 25},
            "attention_type": {
                "type": self.attention_type or "selective",
                "scores": self.attention_scores or {}
            },
            "personality_type": self.personality_type or "",
            "motivation_type": {
                "type": self.motivation_type or "intrinsic",
                "needs": self.motivation_needs or {"autonomy": 0, "competence": 0, "relatedness": 0}
            },
            "locus_of_control": {
                "type": self.locus_of_control or "balanced",
                "internal_percentage": self.locus_percentages.get("internal", 50) if self.locus_percentages else 50
            },
            "emotional_state": {
                "state": self.current_emotional_state or "good",
                "energy_level": self.energy_level,
                "cognitive_load": self.cognitive_load,
                "positive_affect": self.positive_affect,
                "negative_affect": self.negative_affect
            }
        }
    
    def get_completion_percentage(self):
        """Get percentage of completed assessments"""
        tests = [
            self.teaching_style,
            self.vark_scores,
            self.attention_type,
            self.cognitive_profile,
            self.smeshariki_character,
            self.temperament_type,
            self.personality_type,
            self.motivation_type,
            self.locus_of_control
        ]
        completed = sum(1 for test in tests if test is not None)
        return int((completed / len(tests)) * 100)
    
    def needs_emotional_check(self):
        """Check if emotional state needs updating (older than 4 hours)"""
        if not self.last_emotional_check:
            return True
        
        last_check = datetime.fromisoformat(self.last_emotional_check)
        now = datetime.now()
        hours_since = (now - last_check).total_seconds() / 3600
        
        return hours_since > 4  # Обновлять каждые 4 часа
    
    def can_skip_emotional_check(self):
        """Check if emotional check can be skipped (less than 2 hours since last check)"""
        if not self.last_emotional_check:
            return False
        
        last_check = datetime.fromisoformat(self.last_emotional_check)
        now = datetime.now()
        hours_since = (now - last_check).total_seconds() / 3600
        
        return hours_since < 2  # Можно пропустить если меньше 2 часов
    
    def get_visual_profile_summary(self):
        """Get visual summary for display"""
        summary = {
            "learning_style": self._get_vark_summary(),
            "attention": self._get_attention_summary(),
            "personality": self._get_personality_summary(),
            "motivation": self._get_motivation_summary(),
            "control": self._get_locus_summary(),
            "current_state": self._get_emotional_summary()
        }
        return summary
    
    def _get_vark_summary(self):
        if not self.vark_scores:
            return {"icon": "❓", "text": "Не определён", "color": "#gray"}
        
        dominant = self.vark_dominant
        percentage = self.vark_scores.get(dominant, 0)
        
        summaries = {
            "V": {"icon": "👁️", "text": f"Визуал ({percentage}%)", "color": "#6366f1"},
            "A": {"icon": "🎧", "text": f"Аудиал ({percentage}%)", "color": "#10b981"},
            "R": {"icon": "📚", "text": f"Чтец/Писатель ({percentage}%)", "color": "#f59e0b"},
            "K": {"icon": "🎯", "text": f"Кинестетик ({percentage}%)", "color": "#ef4444"}
        }
        
        return summaries.get(dominant, summaries["V"])
    
    def _get_attention_summary(self):
        if not self.attention_type:
            return {"icon": "❓", "text": "Не определён", "color": "#gray"}
        
        summaries = {
            "alternating": {"icon": "⚡", "text": "Переключаемое внимание", "color": "#ec4899"},
            "selective": {"icon": "🎯", "text": "Избирательное внимание", "color": "#6366f1"},
            "sustained": {"icon": "📖", "text": "Устойчивое внимание", "color": "#10b981"},
            "divided": {"icon": "🌪️", "text": "Распределённое внимание", "color": "#f59e0b"}
        }
        
        return summaries.get(self.attention_type, summaries["selective"])
    
    def _get_personality_summary(self):
        if not self.personality_type:
            return {"icon": "❓", "text": "Не определён", "color": "#gray"}
        
        # Простое описание на основе типа
        return {
            "icon": "👑",
            "text": f"Тип: {self.personality_type}",
            "color": "#8b5cf6"
        }
    
    def _get_motivation_summary(self):
        if not self.motivation_type:
            return {"icon": "❓", "text": "Не определена", "color": "#gray"}
        
        summaries = {
            "intrinsic": {"icon": "💡", "text": "Внутренняя мотивация", "color": "#10b981"},
            "extrinsic": {"icon": "🏆", "text": "Внешняя мотивация", "color": "#f59e0b"}
        }
        
        return summaries.get(self.motivation_type, summaries["intrinsic"])
    
    def _get_locus_summary(self):
        if not self.locus_of_control:
            return {"icon": "❓", "text": "Не определён", "color": "#gray"}
        
        summaries = {
            "internal": {"icon": "💪", "text": "Внутренний контроль", "color": "#10b981"},
            "external": {"icon": "🎲", "text": "Внешний контроль", "color": "#ef4444"},
            "balanced": {"icon": "⚖️", "text": "Сбалансированный", "color": "#6366f1"}
        }
        
        return summaries.get(self.locus_of_control, summaries["balanced"])
    
    def _get_emotional_summary(self):
        if not self.current_emotional_state:
            return {"icon": "😐", "text": "Нормально", "color": "#6b7280"}
        
        summaries = {
            "optimal": {"icon": "😃", "text": "Отлично!", "color": "#10b981"},
            "good": {"icon": "🙂", "text": "Хорошо", "color": "#3b82f6"},
            "moderate": {"icon": "😐", "text": "Средне", "color": "#f59e0b"},
            "low_energy": {"icon": "😔", "text": "Устал", "color": "#ef4444"}
        }
        
        return summaries.get(self.current_emotional_state, summaries["good"])
