"""
LessonIntegration - Интеграция с уроками
Адаптация уроков на основе эмоционального состояния и производительности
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
class LessonAdaptation:
    """Адаптация урока"""
    lesson_id: str
    user_id: str
    session_id: str
    emotional_state: str
    performance_level: str
    adaptation_type: str  # 'content'|'pace'|'difficulty'|'interactivity'|'assessment'
    adaptation_params: Dict[str, Any]
    timestamp: datetime


class LessonIntegration:
    """Интеграция эмоционального мониторинга с уроками"""
    
    def __init__(self):
        self.lesson_adaptations_db = "lesson_adaptations.json"
        self.lesson_adaptations: List[LessonAdaptation] = []
        self._load_adaptations()
    
    def _load_adaptations(self):
        """Загрузка адаптаций уроков"""
        try:
            with open(self.lesson_adaptations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.lesson_adaptations = [
                    LessonAdaptation(
                        lesson_id=la['lesson_id'],
                        user_id=la['user_id'],
                        session_id=la['session_id'],
                        emotional_state=la['emotional_state'],
                        performance_level=la['performance_level'],
                        adaptation_type=la['adaptation_type'],
                        adaptation_params=la['adaptation_params'],
                        timestamp=datetime.fromisoformat(la['timestamp'])
                    )
                    for la in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.lesson_adaptations = []
    
    def _save_adaptations(self):
        """Сохранение адаптаций уроков"""
        data = []
        for la in self.lesson_adaptations:
            data.append({
                'lesson_id': la.lesson_id,
                'user_id': la.user_id,
                'session_id': la.session_id,
                'emotional_state': la.emotional_state,
                'performance_level': la.performance_level,
                'adaptation_type': la.adaptation_type,
                'adaptation_params': la.adaptation_params,
                'timestamp': la.timestamp.isoformat()
            })
        
        with open(self.lesson_adaptations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def adapt_lesson_content(self, lesson_id: str, user_id: str, session_id: str,
                           emotional_result: EmotionalTestResult,
                           session_data: SessionData,
                           recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """
        Адаптация содержания урока на основе эмоционального состояния и рекомендаций
        """
        # Определяем эмоциональное состояние
        emotional_state = self._determine_emotional_state(emotional_result, session_data)
        
        # Определяем уровень производительности
        performance_level = self._determine_performance_level(session_data)
        
        # Получаем адаптации урока
        lesson_adaptations = self._get_lesson_adaptations(
            lesson_id, emotional_state, performance_level, recommendation
        )
        
        # Создаем адаптацию
        adaptation = LessonAdaptation(
            lesson_id=lesson_id,
            user_id=user_id,
            session_id=session_id,
            emotional_state=emotional_state,
            performance_level=performance_level,
            adaptation_type='comprehensive',
            adaptation_params=lesson_adaptations,
            timestamp=datetime.now()
        )
        
        # Сохраняем адаптацию
        self.lesson_adaptations.append(adaptation)
        self._save_adaptations()
        
        return {
            'lesson_id': lesson_id,
            'user_id': user_id,
            'session_id': session_id,
            'emotional_state': emotional_state,
            'performance_level': performance_level,
            'lesson_adaptations': lesson_adaptations,
            'recommendations': self._generate_lesson_recommendations(
                lesson_id, emotional_state, performance_level, recommendation
            )
        }
    
    def _determine_emotional_state(self, emotional_result: EmotionalTestResult, 
                                 session_data: SessionData) -> str:
        """Определение эмоционального состояния для урока"""
        mood = emotional_result.dimensions.get('mood', 3)
        anxiety = emotional_result.dimensions.get('anxiety', 3)
        concentration = emotional_result.dimensions.get('concentration', 3)
        engagement = emotional_result.dimensions.get('engagement', 3)
        stress = emotional_result.dimensions.get('stress', 3)
        
        if mood <= 2 or anxiety >= 4 or stress >= 4:
            return 'frustrated'
        elif concentration <= 2 or engagement <= 2:
            return 'negative'
        elif mood >= 4 and engagement >= 4:
            return 'positive'
        else:
            return 'neutral'
    
    def _determine_performance_level(self, session_data: SessionData) -> str:
        """Определение уровня производительности"""
        accuracy = session_data.performance.accuracy_rate
        retry_count = session_data.performance.retry_count
        hint_usage = session_data.behavioral.hint_usage_count
        response_time = session_data.behavioral.response_time
        
        if accuracy >= 0.9 and retry_count <= 1 and hint_usage <= 1 and response_time < 5000:
            return 'excellent'
        elif accuracy >= 0.7 and retry_count <= 2 and hint_usage <= 2 and response_time < 10000:
            return 'high'
        elif accuracy >= 0.5 and retry_count <= 3 and hint_usage <= 3 and response_time < 15000:
            return 'medium'
        else:
            return 'low'
    
    def _get_lesson_adaptations(self, lesson_id: str, emotional_state: str, 
                              performance_level: str, recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Получение адаптаций урока"""
        adaptations = {
            'content_adaptation': self._adapt_content(lesson_id, emotional_state, performance_level),
            'pace_adaptation': self._adapt_pace(recommendation.pace, emotional_state),
            'difficulty_adaptation': self._adapt_difficulty(recommendation.difficulty, performance_level),
            'interactivity_adaptation': self._adapt_interactivity(emotional_state, performance_level),
            'assessment_adaptation': self._adapt_assessment(emotional_state, performance_level),
            'visual_adaptation': self._adapt_visual_elements(emotional_state, performance_level)
        }
        
        return adaptations
    
    def _adapt_content(self, lesson_id: str, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация содержания урока"""
        content_adaptations = {
            'frustrated': {
                'complexity': 'simplified',
                'examples': 'more_detailed',
                'explanations': 'step_by_step',
                'language': 'simple',
                'structure': 'guided',
                'content_type': 'supportive'
            },
            'negative': {
                'complexity': 'slightly_simplified',
                'examples': 'clear',
                'explanations': 'thorough',
                'language': 'clear',
                'structure': 'structured',
                'content_type': 'motivational'
            },
            'neutral': {
                'complexity': 'standard',
                'examples': 'normal',
                'explanations': 'standard',
                'language': 'normal',
                'structure': 'standard',
                'content_type': 'educational'
            },
            'positive': {
                'complexity': 'challenging',
                'examples': 'advanced',
                'explanations': 'detailed',
                'language': 'rich',
                'structure': 'exploratory',
                'content_type': 'engaging'
            }
        }
        
        base_adaptation = content_adaptations.get(emotional_state, content_adaptations['neutral'])
        
        # Дополнительная адаптация на основе производительности
        if performance_level == 'low':
            base_adaptation['complexity'] = 'simplified'
            base_adaptation['examples'] = 'more_detailed'
        elif performance_level == 'excellent':
            base_adaptation['complexity'] = 'challenging'
            base_adaptation['examples'] = 'advanced'
        
        return base_adaptation
    
    def _adapt_pace(self, pace_recommendation: str, emotional_state: str) -> Dict[str, Any]:
        """Адаптация темпа урока"""
        pace_adaptations = {
            'slow': {
                'content_delivery_speed': 0.7,
                'pause_duration': 1.5,
                'transition_time': 2.0,
                'repetition': True,
                'break_frequency': 'high'
            },
            'normal': {
                'content_delivery_speed': 1.0,
                'pause_duration': 1.0,
                'transition_time': 1.5,
                'repetition': False,
                'break_frequency': 'normal'
            },
            'fast': {
                'content_delivery_speed': 1.3,
                'pause_duration': 0.7,
                'transition_time': 1.0,
                'repetition': False,
                'break_frequency': 'low'
            },
            'adaptive': {
                'content_delivery_speed': 1.0,
                'pause_duration': 1.0,
                'transition_time': 1.5,
                'repetition': 'as_needed',
                'break_frequency': 'adaptive'
            }
        }
        
        base_pace = pace_adaptations.get(pace_recommendation, pace_adaptations['normal'])
        
        # Дополнительная адаптация на основе эмоционального состояния
        if emotional_state == 'frustrated':
            base_pace['content_delivery_speed'] *= 0.8
            base_pace['pause_duration'] *= 1.5
            base_pace['break_frequency'] = 'high'
        elif emotional_state == 'positive':
            base_pace['content_delivery_speed'] *= 1.1
            base_pace['pause_duration'] *= 0.8
            base_pace['break_frequency'] = 'low'
        
        return base_pace
    
    def _adapt_difficulty(self, difficulty_recommendation: float, performance_level: str) -> Dict[str, Any]:
        """Адаптация сложности урока"""
        difficulty_adaptations = {
            'content_difficulty': difficulty_recommendation,
            'question_difficulty': difficulty_recommendation,
            'task_complexity': difficulty_recommendation,
            'prerequisite_knowledge': difficulty_recommendation,
            'cognitive_load': difficulty_recommendation
        }
        
        # Дополнительная адаптация на основе производительности
        if performance_level == 'low':
            difficulty_adaptations['content_difficulty'] *= 0.8
            difficulty_adaptations['question_difficulty'] *= 0.8
        elif performance_level == 'excellent':
            difficulty_adaptations['content_difficulty'] *= 1.2
            difficulty_adaptations['question_difficulty'] *= 1.2
        
        return difficulty_adaptations
    
    def _adapt_interactivity(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация интерактивности урока"""
        interactivity_adaptations = {
            'frustrated': {
                'interaction_frequency': 'high',
                'interaction_type': 'guided',
                'feedback_type': 'immediate_and_detailed',
                'hint_availability': 'always',
                'help_system': 'comprehensive',
                'interactive_elements': 'supportive'
            },
            'negative': {
                'interaction_frequency': 'moderate',
                'interaction_type': 'encouraging',
                'feedback_type': 'encouraging',
                'hint_availability': 'frequent',
                'help_system': 'available',
                'interactive_elements': 'motivational'
            },
            'neutral': {
                'interaction_frequency': 'normal',
                'interaction_type': 'standard',
                'feedback_type': 'standard',
                'hint_availability': 'normal',
                'help_system': 'standard',
                'interactive_elements': 'standard'
            },
            'positive': {
                'interaction_frequency': 'high',
                'interaction_type': 'exploratory',
                'feedback_type': 'celebratory',
                'hint_availability': 'on_demand',
                'help_system': 'minimal',
                'interactive_elements': 'engaging'
            }
        }
        
        return interactivity_adaptations.get(emotional_state, interactivity_adaptations['neutral'])
    
    def _adapt_assessment(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация оценки урока"""
        assessment_adaptations = {
            'frustrated': {
                'assessment_frequency': 'reduced',
                'assessment_type': 'formative',
                'feedback_detail': 'high',
                'retry_opportunities': 'unlimited',
                'penalty_system': 'minimal',
                'encouragement_level': 'high'
            },
            'negative': {
                'assessment_frequency': 'moderate',
                'assessment_type': 'mixed',
                'feedback_detail': 'moderate',
                'retry_opportunities': 'multiple',
                'penalty_system': 'reduced',
                'encouragement_level': 'moderate'
            },
            'neutral': {
                'assessment_frequency': 'normal',
                'assessment_type': 'standard',
                'feedback_detail': 'normal',
                'retry_opportunities': 'limited',
                'penalty_system': 'normal',
                'encouragement_level': 'normal'
            },
            'positive': {
                'assessment_frequency': 'normal',
                'assessment_type': 'challenging',
                'feedback_detail': 'normal',
                'retry_opportunities': 'limited',
                'penalty_system': 'normal',
                'encouragement_level': 'high'
            }
        }
        
        return assessment_adaptations.get(emotional_state, assessment_adaptations['neutral'])
    
    def _adapt_visual_elements(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация визуальных элементов урока"""
        visual_adaptations = {
            'frustrated': {
                'color_scheme': 'calming',
                'animation_level': 'minimal',
                'visual_complexity': 'simple',
                'font_size': 'large',
                'contrast': 'high',
                'distractions': 'minimal'
            },
            'negative': {
                'color_scheme': 'encouraging',
                'animation_level': 'low',
                'visual_complexity': 'moderate',
                'font_size': 'normal',
                'contrast': 'normal',
                'distractions': 'low'
            },
            'neutral': {
                'color_scheme': 'standard',
                'animation_level': 'normal',
                'visual_complexity': 'normal',
                'font_size': 'normal',
                'contrast': 'normal',
                'distractions': 'normal'
            },
            'positive': {
                'color_scheme': 'vibrant',
                'animation_level': 'high',
                'visual_complexity': 'rich',
                'font_size': 'normal',
                'contrast': 'normal',
                'distractions': 'normal'
            }
        }
        
        return visual_adaptations.get(emotional_state, visual_adaptations['neutral'])
    
    def _generate_lesson_recommendations(self, lesson_id: str, emotional_state: str, 
                                       performance_level: str, recommendation: AdaptationRecommendation) -> List[str]:
        """Генерация рекомендаций для урока"""
        recommendations = []
        
        if emotional_state == 'frustrated':
            recommendations.extend([
                'Упростите содержание урока',
                'Добавьте больше примеров и объяснений',
                'Увеличьте частоту интерактивных элементов',
                'Предоставьте больше подсказок и помощи',
                'Используйте поддерживающий тон в обратной связи'
            ])
        elif emotional_state == 'negative':
            recommendations.extend([
                'Используйте мотивирующие примеры',
                'Показывайте прогресс и достижения',
                'Добавьте элементы поощрения',
                'Используйте ободряющий тон'
            ])
        elif emotional_state == 'positive':
            recommendations.extend([
                'Добавьте более сложные элементы',
                'Предложите дополнительные вызовы',
                'Используйте богатый и детальный контент',
                'Поощряйте исследовательский подход'
            ])
        
        # Рекомендации на основе производительности
        if performance_level == 'low':
            recommendations.append('Снизьте сложность заданий')
        elif performance_level == 'excellent':
            recommendations.append('Добавьте продвинутые материалы')
        
        # Рекомендации на основе адаптации
        if recommendation.difficulty < 0.5:
            recommendations.append('Упростите все элементы урока')
        elif recommendation.difficulty > 0.7:
            recommendations.append('Добавьте более сложные элементы')
        
        if recommendation.pace == 'slow':
            recommendations.append('Замедлите подачу материала')
        elif recommendation.pace == 'fast':
            recommendations.append('Ускорьте подачу материала')
        
        return recommendations
    
    def get_lesson_adaptation_history(self, user_id: str, lesson_id: str, days: int = 7) -> List[LessonAdaptation]:
        """Получение истории адаптаций урока"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            la for la in self.lesson_adaptations 
            if la.user_id == user_id and la.lesson_id == lesson_id 
            and la.timestamp.timestamp() > cutoff_date
        ]
    
    def get_lesson_effectiveness(self, user_id: str, lesson_id: str) -> Dict[str, Any]:
        """Анализ эффективности адаптаций урока"""
        history = self.get_lesson_adaptation_history(user_id, lesson_id, 14)
        
        if not history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоциональных состояний
        emotional_states = [la.emotional_state for la in history]
        state_distribution = {}
        for state in emotional_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней производительности
        performance_levels = [la.performance_level for la in history]
        level_distribution = {}
        for level in performance_levels:
            level_distribution[level] = level_distribution.get(level, 0) + 1
        
        # Анализ эффективности адаптации
        effectiveness = self._calculate_lesson_effectiveness(history)
        
        return {
            'total_adaptations': len(history),
            'emotional_state_distribution': state_distribution,
            'performance_level_distribution': level_distribution,
            'effectiveness_score': effectiveness,
            'recommendations': self._generate_lesson_analytics_recommendations(
                state_distribution, level_distribution, effectiveness
            )
        }
    
    def _calculate_lesson_effectiveness(self, history: List[LessonAdaptation]) -> float:
        """Вычисление эффективности адаптации урока"""
        if not history:
            return 0.0
        
        # Анализируем переходы между состояниями
        state_transitions = []
        for i in range(1, len(history)):
            prev_state = history[i-1].emotional_state
            curr_state = history[i].emotional_state
            state_transitions.append((prev_state, curr_state))
        
        # Подсчитываем положительные переходы
        positive_transitions = 0
        for prev, curr in state_transitions:
            if (prev == 'frustrated' and curr in ['negative', 'neutral', 'positive']) or \
               (prev == 'negative' and curr in ['neutral', 'positive']) or \
               (prev == 'neutral' and curr == 'positive'):
                positive_transitions += 1
        
        # Эффективность = доля положительных переходов
        if state_transitions:
            effectiveness = positive_transitions / len(state_transitions)
        else:
            effectiveness = 0.0
        
        return min(effectiveness, 1.0)
    
    def _generate_lesson_analytics_recommendations(self, state_distribution: Dict[str, int],
                                                level_distribution: Dict[str, int],
                                                effectiveness: float) -> List[str]:
        """Генерация рекомендаций на основе аналитики урока"""
        recommendations = []
        
        # Рекомендации на основе эмоциональных состояний
        if state_distribution.get('frustrated', 0) > state_distribution.get('positive', 0):
            recommendations.append('Упростите содержание урока')
        
        if state_distribution.get('negative', 0) > state_distribution.get('neutral', 0):
            recommendations.append('Добавьте больше мотивирующих элементов')
        
        # Рекомендации на основе производительности
        if level_distribution.get('low', 0) > level_distribution.get('high', 0):
            recommendations.append('Снизьте сложность заданий')
        
        if level_distribution.get('excellent', 0) > 0:
            recommendations.append('Добавьте продвинутые материалы')
        
        # Рекомендации на основе эффективности
        if effectiveness < 0.3:
            recommendations.append('Пересмотрите стратегию адаптации урока')
        elif effectiveness > 0.7:
            recommendations.append('Отличная адаптация! Продолжайте в том же духе')
        
        return recommendations


