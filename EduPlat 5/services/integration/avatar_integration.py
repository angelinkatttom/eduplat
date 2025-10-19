"""
AvatarIntegration - Интеграция с цифровыми аватарами
Адаптация поведения аватаров на основе эмоционального состояния
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass

from ..analytics.session_data_model import SessionData
from ..emotional_monitoring.emotional_test import EmotionalTestResult
from ..recommendation.adaptive_engine import AdaptationRecommendation


@dataclass
class AvatarAdaptation:
    """Адаптация поведения аватара"""
    avatar_id: str
    user_id: str
    session_id: str
    emotional_state: str  # 'positive'|'neutral'|'negative'|'frustrated'
    adaptation_type: str  # 'voice'|'gesture'|'content'|'pace'|'style'
    adaptation_params: Dict[str, Any]
    timestamp: datetime


class AvatarIntegration:
    """Интеграция эмоционального мониторинга с цифровыми аватарами"""
    
    def __init__(self):
        self.avatar_adaptations_db = "avatar_adaptations.json"
        self.avatar_adaptations: List[AvatarAdaptation] = []
        self._load_adaptations()
    
    def _load_adaptations(self):
        """Загрузка адаптаций аватаров"""
        try:
            with open(self.avatar_adaptations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.avatar_adaptations = [
                    AvatarAdaptation(
                        avatar_id=aa['avatar_id'],
                        user_id=aa['user_id'],
                        session_id=aa['session_id'],
                        emotional_state=aa['emotional_state'],
                        adaptation_type=aa['adaptation_type'],
                        adaptation_params=aa['adaptation_params'],
                        timestamp=datetime.fromisoformat(aa['timestamp'])
                    )
                    for aa in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.avatar_adaptations = []
    
    def _save_adaptations(self):
        """Сохранение адаптаций аватаров"""
        data = []
        for aa in self.avatar_adaptations:
            data.append({
                'avatar_id': aa.avatar_id,
                'user_id': aa.user_id,
                'session_id': aa.session_id,
                'emotional_state': aa.emotional_state,
                'adaptation_type': aa.adaptation_type,
                'adaptation_params': aa.adaptation_params,
                'timestamp': aa.timestamp.isoformat()
            })
        
        with open(self.avatar_adaptations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def adapt_avatar_behavior(self, avatar_id: str, user_id: str, session_id: str,
                            emotional_result: EmotionalTestResult, 
                            session_data: SessionData,
                            recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """
        Адаптация поведения аватара на основе эмоционального состояния и рекомендаций
        """
        # Определяем эмоциональное состояние
        emotional_state = self._determine_emotional_state(emotional_result, session_data)
        
        # Получаем адаптации для аватара
        adaptations = self._get_avatar_adaptations(avatar_id, emotional_state, recommendation)
        
        # Создаем адаптацию
        adaptation = AvatarAdaptation(
            avatar_id=avatar_id,
            user_id=user_id,
            session_id=session_id,
            emotional_state=emotional_state,
            adaptation_type='comprehensive',
            adaptation_params=adaptations,
            timestamp=datetime.now()
        )
        
        # Сохраняем адаптацию
        self.avatar_adaptations.append(adaptation)
        self._save_adaptations()
        
        return {
            'avatar_id': avatar_id,
            'emotional_state': emotional_state,
            'adaptations': adaptations,
            'recommendations': self._generate_avatar_recommendations(emotional_state, recommendation)
        }
    
    def _determine_emotional_state(self, emotional_result: EmotionalTestResult, 
                                 session_data: SessionData) -> str:
        """Определение эмоционального состояния"""
        # Анализируем результаты теста
        mood = emotional_result.dimensions.get('mood', 3)
        anxiety = emotional_result.dimensions.get('anxiety', 3)
        stress = emotional_result.dimensions.get('stress', 3)
        engagement = emotional_result.dimensions.get('engagement', 3)
        
        # Анализируем поведенческие данные
        accuracy = session_data.performance.accuracy_rate
        retry_count = session_data.performance.retry_count
        hint_usage = session_data.behavioral.hint_usage_count
        
        # Определяем состояние
        if mood <= 2 or anxiety >= 4 or stress >= 4:
            return 'frustrated'
        elif accuracy < 0.3 or retry_count >= 3 or hint_usage >= 3:
            return 'negative'
        elif mood >= 4 and engagement >= 4 and accuracy > 0.7:
            return 'positive'
        else:
            return 'neutral'
    
    def _get_avatar_adaptations(self, avatar_id: str, emotional_state: str, 
                              recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Получение адаптаций для аватара"""
        adaptations = {
            'voice': self._adapt_voice_style(emotional_state, recommendation),
            'gestures': self._adapt_gestures(emotional_state, recommendation),
            'content_delivery': self._adapt_content_delivery(emotional_state, recommendation),
            'pace': self._adapt_pace(recommendation.pace),
            'encouragement_level': self._adapt_encouragement(emotional_state)
        }
        
        # Специфичные адаптации для разных аватаров
        avatar_specific = self._get_avatar_specific_adaptations(avatar_id, emotional_state)
        adaptations.update(avatar_specific)
        
        return adaptations
    
    def _adapt_voice_style(self, emotional_state: str, recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Адаптация стиля голоса"""
        voice_adaptations = {
            'frustrated': {
                'tone': 'calm_and_supportive',
                'speed': 'slow',
                'volume': 'soft',
                'pitch': 'lower',
                'phrases': [
                    'Давайте попробуем еще раз, но не торопитесь',
                    'Я понимаю, что это сложно. Мы справимся вместе',
                    'Давайте сделаем перерыв и вернемся к этому позже'
                ]
            },
            'negative': {
                'tone': 'encouraging',
                'speed': 'moderate',
                'volume': 'normal',
                'pitch': 'medium',
                'phrases': [
                    'Вы делаете хорошие успехи!',
                    'Каждый шаг важен, продолжайте',
                    'Я верю, что у вас получится'
                ]
            },
            'neutral': {
                'tone': 'professional',
                'speed': 'normal',
                'volume': 'normal',
                'pitch': 'medium',
                'phrases': [
                    'Давайте продолжим изучение',
                    'Следующий шаг...',
                    'Отлично, переходим дальше'
                ]
            },
            'positive': {
                'tone': 'enthusiastic',
                'speed': 'normal_to_fast',
                'volume': 'normal_to_loud',
                'pitch': 'higher',
                'phrases': [
                    'Превосходно! Вы отлично справляетесь!',
                    'Это замечательно! Продолжайте в том же духе!',
                    'Вы настоящий исследователь!'
                ]
            }
        }
        
        return voice_adaptations.get(emotional_state, voice_adaptations['neutral'])
    
    def _adapt_gestures(self, emotional_state: str, recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Адаптация жестов аватара"""
        gesture_adaptations = {
            'frustrated': {
                'frequency': 'minimal',
                'type': 'calming',
                'intensity': 'subtle',
                'gestures': ['nodding', 'open_palms', 'gentle_movements']
            },
            'negative': {
                'frequency': 'moderate',
                'type': 'encouraging',
                'intensity': 'medium',
                'gestures': ['thumbs_up', 'pointing', 'open_arms']
            },
            'neutral': {
                'frequency': 'normal',
                'type': 'explanatory',
                'intensity': 'medium',
                'gestures': ['pointing', 'counting', 'demonstrating']
            },
            'positive': {
                'frequency': 'high',
                'type': 'celebratory',
                'intensity': 'energetic',
                'gestures': ['clapping', 'victory_signs', 'excited_movements']
            }
        }
        
        return gesture_adaptations.get(emotional_state, gesture_adaptations['neutral'])
    
    def _adapt_content_delivery(self, emotional_state: str, recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Адаптация подачи контента"""
        delivery_adaptations = {
            'frustrated': {
                'complexity': 'simplified',
                'examples': 'more_detailed',
                'explanations': 'step_by_step',
                'visual_aids': 'increased',
                'interaction': 'guided'
            },
            'negative': {
                'complexity': 'slightly_simplified',
                'examples': 'clear',
                'explanations': 'thorough',
                'visual_aids': 'normal',
                'interaction': 'encouraging'
            },
            'neutral': {
                'complexity': 'standard',
                'examples': 'normal',
                'explanations': 'standard',
                'visual_aids': 'normal',
                'interaction': 'standard'
            },
            'positive': {
                'complexity': 'challenging',
                'examples': 'advanced',
                'explanations': 'detailed',
                'visual_aids': 'rich',
                'interaction': 'exploratory'
            }
        }
        
        return delivery_adaptations.get(emotional_state, delivery_adaptations['neutral'])
    
    def _adapt_pace(self, pace_recommendation: str) -> Dict[str, Any]:
        """Адаптация темпа аватара"""
        pace_adaptations = {
            'slow': {
                'speech_rate': 0.7,
                'pause_duration': 1.5,
                'transition_time': 2.0,
                'repetition': True
            },
            'normal': {
                'speech_rate': 1.0,
                'pause_duration': 1.0,
                'transition_time': 1.5,
                'repetition': False
            },
            'fast': {
                'speech_rate': 1.3,
                'pause_duration': 0.7,
                'transition_time': 1.0,
                'repetition': False
            },
            'adaptive': {
                'speech_rate': 1.0,
                'pause_duration': 1.0,
                'transition_time': 1.5,
                'repetition': 'as_needed'
            }
        }
        
        return pace_adaptations.get(pace_recommendation, pace_adaptations['normal'])
    
    def _adapt_encouragement(self, emotional_state: str) -> Dict[str, Any]:
        """Адаптация уровня поощрения"""
        encouragement_levels = {
            'frustrated': {
                'frequency': 'high',
                'type': 'supportive',
                'messages': [
                    'Вы справитесь!',
                    'Не сдавайтесь!',
                    'Каждый делает ошибки, это нормально!'
                ]
            },
            'negative': {
                'frequency': 'moderate',
                'type': 'encouraging',
                'messages': [
                    'Хорошая работа!',
                    'Продолжайте!',
                    'Вы на правильном пути!'
                ]
            },
            'neutral': {
                'frequency': 'normal',
                'type': 'acknowledging',
                'messages': [
                    'Правильно!',
                    'Отлично!',
                    'Молодец!'
                ]
            },
            'positive': {
                'frequency': 'high',
                'type': 'celebratory',
                'messages': [
                    'Потрясающе!',
                    'Вы гений!',
                    'Невероятно!'
                ]
            }
        }
        
        return encouragement_levels.get(emotional_state, encouragement_levels['neutral'])
    
    def _get_avatar_specific_adaptations(self, avatar_id: str, emotional_state: str) -> Dict[str, Any]:
        """Специфичные адаптации для разных аватаров"""
        # Базовые адаптации для всех аватаров
        base_adaptations = {
            'personality_traits': self._get_personality_adaptations(emotional_state),
            'teaching_style': self._get_teaching_style_adaptations(emotional_state),
            'interaction_patterns': self._get_interaction_adaptations(emotional_state)
        }
        
        # Специфичные адаптации для исторических личностей
        if 'herodotus' in avatar_id.lower():
            base_adaptations['historical_context'] = self._get_herodotus_adaptations(emotional_state)
        elif 'pharaoh' in avatar_id.lower():
            base_adaptations['historical_context'] = self._get_pharaoh_adaptations(emotional_state)
        elif 'ramses' in avatar_id.lower():
            base_adaptations['historical_context'] = self._get_ramses_adaptations(emotional_state)
        
        return base_adaptations
    
    def _get_personality_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Адаптация личностных черт аватара"""
        personality_adaptations = {
            'frustrated': {
                'patience': 'very_high',
                'empathy': 'maximum',
                'strictness': 'low',
                'humor': 'gentle'
            },
            'negative': {
                'patience': 'high',
                'empathy': 'high',
                'strictness': 'low',
                'humor': 'encouraging'
            },
            'neutral': {
                'patience': 'normal',
                'empathy': 'normal',
                'strictness': 'normal',
                'humor': 'normal'
            },
            'positive': {
                'patience': 'normal',
                'empathy': 'high',
                'strictness': 'normal',
                'humor': 'enthusiastic'
            }
        }
        
        return personality_adaptations.get(emotional_state, personality_adaptations['neutral'])
    
    def _get_teaching_style_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Адаптация стиля преподавания"""
        teaching_adaptations = {
            'frustrated': {
                'method': 'scaffolded',
                'feedback': 'immediate_and_detailed',
                'questions': 'leading',
                'examples': 'step_by_step'
            },
            'negative': {
                'method': 'guided',
                'feedback': 'encouraging',
                'questions': 'supportive',
                'examples': 'clear'
            },
            'neutral': {
                'method': 'standard',
                'feedback': 'normal',
                'questions': 'standard',
                'examples': 'normal'
            },
            'positive': {
                'method': 'exploratory',
                'feedback': 'celebratory',
                'questions': 'challenging',
                'examples': 'advanced'
            }
        }
        
        return teaching_adaptations.get(emotional_state, teaching_adaptations['neutral'])
    
    def _get_interaction_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Адаптация паттернов взаимодействия"""
        interaction_adaptations = {
            'frustrated': {
                'frequency': 'high',
                'type': 'supportive',
                'response_time': 'immediate',
                'follow_up': 'always'
            },
            'negative': {
                'frequency': 'moderate',
                'type': 'encouraging',
                'response_time': 'quick',
                'follow_up': 'often'
            },
            'neutral': {
                'frequency': 'normal',
                'type': 'standard',
                'response_time': 'normal',
                'follow_up': 'as_needed'
            },
            'positive': {
                'frequency': 'high',
                'type': 'celebratory',
                'response_time': 'quick',
                'follow_up': 'frequent'
            }
        }
        
        return interaction_adaptations.get(emotional_state, interaction_adaptations['neutral'])
    
    def _get_herodotus_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Специфичные адаптации для аватара Геродота"""
        herodotus_adaptations = {
            'frustrated': {
                'storytelling': 'simple_anecdotes',
                'historical_examples': 'basic',
                'language': 'simplified',
                'approach': 'patient_teacher'
            },
            'negative': {
                'storytelling': 'encouraging_stories',
                'historical_examples': 'motivational',
                'language': 'clear',
                'approach': 'supportive_historian'
            },
            'neutral': {
                'storytelling': 'standard',
                'historical_examples': 'normal',
                'language': 'normal',
                'approach': 'professional_historian'
            },
            'positive': {
                'storytelling': 'epic_tales',
                'historical_examples': 'detailed',
                'language': 'rich',
                'approach': 'master_storyteller'
            }
        }
        
        return herodotus_adaptations.get(emotional_state, herodotus_adaptations['neutral'])
    
    def _get_pharaoh_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Специфичные адаптации для аватара Фараона"""
        pharaoh_adaptations = {
            'frustrated': {
                'authority': 'gentle_leader',
                'wisdom': 'patient_guidance',
                'approach': 'compassionate_ruler',
                'language': 'reassuring'
            },
            'negative': {
                'authority': 'encouraging_leader',
                'wisdom': 'motivational_guidance',
                'approach': 'supportive_ruler',
                'language': 'encouraging'
            },
            'neutral': {
                'authority': 'normal',
                'wisdom': 'standard',
                'approach': 'professional_ruler',
                'language': 'formal'
            },
            'positive': {
                'authority': 'inspiring_leader',
                'wisdom': 'deep_insights',
                'approach': 'magnificent_ruler',
                'language': 'regal'
            }
        }
        
        return pharaoh_adaptations.get(emotional_state, pharaoh_adaptations['neutral'])
    
    def _get_ramses_adaptations(self, emotional_state: str) -> Dict[str, Any]:
        """Специфичные адаптации для аватара Рамсеса II"""
        ramses_adaptations = {
            'frustrated': {
                'military_style': 'gentle_commander',
                'strategy': 'step_by_step',
                'approach': 'patient_general',
                'language': 'reassuring'
            },
            'negative': {
                'military_style': 'encouraging_commander',
                'strategy': 'guided',
                'approach': 'supportive_general',
                'language': 'motivational'
            },
            'neutral': {
                'military_style': 'standard',
                'strategy': 'normal',
                'approach': 'professional_general',
                'language': 'formal'
            },
            'positive': {
                'military_style': 'inspiring_commander',
                'strategy': 'advanced',
                'approach': 'great_general',
                'language': 'heroic'
            }
        }
        
        return ramses_adaptations.get(emotional_state, ramses_adaptations['neutral'])
    
    def _generate_avatar_recommendations(self, emotional_state: str, 
                                       recommendation: AdaptationRecommendation) -> List[str]:
        """Генерация рекомендаций для аватара"""
        recommendations = []
        
        if emotional_state == 'frustrated':
            recommendations.extend([
                'Используйте максимально терпеливый тон',
                'Предлагайте больше подсказок и поддержки',
                'Делайте частые перерывы в объяснениях',
                'Используйте простые, понятные примеры'
            ])
        elif emotional_state == 'negative':
            recommendations.extend([
                'Поддерживайте и поощряйте ученика',
                'Используйте мотивирующие примеры',
                'Показывайте прогресс и достижения',
                'Предлагайте альтернативные подходы'
            ])
        elif emotional_state == 'positive':
            recommendations.extend([
                'Используйте энергичный и энтузиастичный тон',
                'Предлагайте дополнительные вызовы',
                'Поделитесь интересными историческими фактами',
                'Поощряйте исследовательский подход'
            ])
        
        # Добавляем рекомендации на основе адаптации
        if recommendation.pace == 'slow':
            recommendations.append('Говорите медленно и четко')
        elif recommendation.pace == 'fast':
            recommendations.append('Можете ускорить темп объяснений')
        
        if recommendation.difficulty < 0.5:
            recommendations.append('Упростите объяснения и примеры')
        elif recommendation.difficulty > 0.7:
            recommendations.append('Можете добавить более сложные элементы')
        
        return recommendations
    
    def get_avatar_adaptation_history(self, user_id: str, avatar_id: str, days: int = 7) -> List[AvatarAdaptation]:
        """Получение истории адаптаций аватара"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            aa for aa in self.avatar_adaptations 
            if aa.user_id == user_id and aa.avatar_id == avatar_id 
            and aa.timestamp.timestamp() > cutoff_date
        ]
    
    def get_avatar_effectiveness(self, user_id: str, avatar_id: str) -> Dict[str, Any]:
        """Анализ эффективности адаптаций аватара"""
        history = self.get_avatar_adaptation_history(user_id, avatar_id, 14)
        
        if not history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоциональных состояний
        emotional_states = [aa.emotional_state for aa in history]
        state_distribution = {}
        for state in emotional_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ типов адаптаций
        adaptation_types = [aa.adaptation_type for aa in history]
        type_distribution = {}
        for atype in adaptation_types:
            type_distribution[atype] = type_distribution.get(atype, 0) + 1
        
        return {
            'total_adaptations': len(history),
            'emotional_state_distribution': state_distribution,
            'adaptation_type_distribution': type_distribution,
            'most_common_state': max(state_distribution, key=state_distribution.get) if state_distribution else None,
            'effectiveness_score': self._calculate_avatar_effectiveness(history)
        }
    
    def _calculate_avatar_effectiveness(self, history: List[AvatarAdaptation]) -> float:
        """Вычисление эффективности аватара"""
        if not history:
            return 0.0
        
        # Простая метрика эффективности на основе разнообразия состояний
        unique_states = len(set(aa.emotional_state for aa in history))
        total_adaptations = len(history)
        
        # Эффективность = разнообразие состояний / общее количество адаптаций
        effectiveness = unique_states / total_adaptations
        
        return min(effectiveness, 1.0)


