#!/usr/bin/env python3
"""
Тест адаптивных алгоритмов
"""
from adaptive_learning import AdaptiveLearningEngine
import json

# Тестовый профиль 1: Визуал-экстраверт с высокой энергией
test_profile_1 = {
    "teaching_style_preference": {"energetic": 15, "calm": 5, "supportive": 12, "strict": 4, "humorous": 14},
    "vark_scores": {"V": 60, "A": 20, "R": 10, "K": 10},
    "attention_type": {"type": "alternating"},
    "emotional_state": {"energy_level": 5, "cognitive_load": 1, "positive_affect": 5, "negative_affect": 1},
    "cognitive_abilities": {"memory": 3, "logic": 3, "speed": 3},
    "locus_of_control": {"type": "internal"},
    "motivation_type": {"type": "intrinsic", "needs": {"autonomy": 15, "competence": 12, "relatedness": 8}},
    "personality_type": "ENTP",
    "temperament_type": "sanguine",
    "smeshariki_character": "krosh"
}

# Тестовый профиль 2: Кинестетик-интроверт с низкой энергией
test_profile_2 = {
    "teaching_style_preference": {"energetic": 4, "calm": 14, "supportive": 15, "strict": 3, "humorous": 6},
    "vark_scores": {"V": 15, "A": 15, "R": 20, "K": 50},
    "attention_type": {"type": "sustained"},
    "emotional_state": {"energy_level": 2, "cognitive_load": 4, "positive_affect": 2, "negative_affect": 4},
    "cognitive_abilities": {"memory": 2, "logic": 2, "speed": 1},
    "locus_of_control": {"type": "external"},
    "motivation_type": {"type": "extrinsic", "needs": {"autonomy": 5, "competence": 8, "relatedness": 14}},
    "personality_type": "ISFJ",
    "temperament_type": "melancholic",
    "smeshariki_character": "ezhik"
}

# Тестовый профиль 3: Аудиал-логик со средней энергией
test_profile_3 = {
    "teaching_style_preference": {"energetic": 8, "calm": 12, "supportive": 10, "strict": 9, "humorous": 7},
    "vark_scores": {"V": 20, "A": 50, "R": 20, "K": 10},
    "attention_type": {"type": "selective"},
    "emotional_state": {"energy_level": 3, "cognitive_load": 3, "positive_affect": 3, "negative_affect": 2},
    "cognitive_abilities": {"memory": 3, "logic": 3, "speed": 2},
    "locus_of_control": {"type": "balanced"},
    "motivation_type": {"type": "balanced", "needs": {"autonomy": 10, "competence": 10, "relatedness": 10}},
    "personality_type": "INTJ",
    "temperament_type": "phlegmatic",
    "smeshariki_character": "losyash"
}

def test_adaptive_engine(profile, profile_name):
    print(f"\n{'='*60}")
    print(f"ТЕСТ ПРОФИЛЯ: {profile_name}")
    print(f"{'='*60}")
    
    engine = AdaptiveLearningEngine(profile)
    adaptations = engine.get_lesson_adaptations({})
    
    print(f"\n👨‍🏫 СТИЛЬ ПРЕПОДАВАНИЯ (Teaching Style Preference):")
    print(json.dumps(adaptations["teaching_style"], indent=2, ensure_ascii=False))
    
    print(f"\n📊 ФОРМАТ КОНТЕНТА (VARK):")
    print(json.dumps(adaptations["content_format"], indent=2, ensure_ascii=False))
    
    print(f"\n⏱️ ТЕМП И ПЕЙСИНГ (Attention):")
    print(json.dumps(adaptations["pacing"], indent=2, ensure_ascii=False))
    
    print(f"\n🧩 СЛОЖНОСТЬ (Emotional + Cognitive + PANAS):")
    print(json.dumps(adaptations["complexity"], indent=2, ensure_ascii=False))
    
    print(f"\n💬 ОБРАТНАЯ СВЯЗЬ (Locus + Motivation):")
    print(json.dumps(adaptations["feedback_style"], indent=2, ensure_ascii=False))
    
    print(f"\n🎨 ВИЗУАЛЬНЫЙ СТИЛЬ (Personality + Temperament):")
    print(json.dumps(adaptations["visual_style"], indent=2, ensure_ascii=False))
    
    print(f"\n🎮 ГЕЙМИФИКАЦИЯ (Motivation):")
    print(json.dumps(adaptations["gamification"], indent=2, ensure_ascii=False))
    
    print(f"\n🎭 ТЕМПЕРАМЕНТ (Temperament):")
    print(json.dumps(adaptations["temperament_adjustments"], indent=2, ensure_ascii=False))
    
    print(f"\n🎬 ПЕРСОНАЛИЗАЦИЯ (Smeshariki):")
    print(json.dumps(adaptations["character_personalization"], indent=2, ensure_ascii=False))

if __name__ == "__main__":
    print("\n" + "="*60)
    print("ТЕСТИРОВАНИЕ АДАПТИВНЫХ АЛГОРИТМОВ")
    print("="*60)
    
    test_adaptive_engine(test_profile_1, "Визуал-Экстраверт (Крош) - Высокая энергия")
    test_adaptive_engine(test_profile_2, "Кинестетик-Интроверт (Ёжик) - Низкая энергия")
    test_adaptive_engine(test_profile_3, "Аудиал-Логик (Лосяш) - Средняя энергия")
    
    print("\n" + "="*60)
    print("✅ ТЕСТИРОВАНИЕ ЗАВЕРШЕНО")
    print("="*60 + "\n")
