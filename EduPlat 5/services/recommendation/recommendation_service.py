"""
RecommendationService - Сервис применения рекомендаций
Применяет адаптивные рекомендации к обучению
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

from .adaptive_engine import AdaptiveEngine, AdaptationRecommendation


@dataclass
class AppliedRecommendation:
    """Примененная рекомендация"""
    user_id: str
    session_id: str
    recommendation_id: str
    applied_at: datetime
    success: bool
    feedback: Optional[str] = None


class RecommendationService:
    """Сервис применения рекомендаций"""
    
    def __init__(self):
        self.adaptive_engine = AdaptiveEngine()
        self.applied_recommendations_db = "applied_recommendations.json"
        self.applied_recommendations: List[AppliedRecommendation] = []
        self._load_applied_recommendations()
    
    def _load_applied_recommendations(self):
        """Загрузка примененных рекомендаций"""
        try:
            with open(self.applied_recommendations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.applied_recommendations = [
                    AppliedRecommendation(
                        user_id=ar['user_id'],
                        session_id=ar['session_id'],
                        recommendation_id=ar['recommendation_id'],
                        applied_at=datetime.fromisoformat(ar['applied_at']),
                        success=ar['success'],
                        feedback=ar.get('feedback')
                    )
                    for ar in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.applied_recommendations = []
    
    def _save_applied_recommendations(self):
        """Сохранение примененных рекомендаций"""
        data = []
        for ar in self.applied_recommendations:
            data.append({
                'user_id': ar.user_id,
                'session_id': ar.session_id,
                'recommendation_id': ar.recommendation_id,
                'applied_at': ar.applied_at.isoformat(),
                'success': ar.success,
                'feedback': ar.feedback
            })
        
        with open(self.applied_recommendations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def apply_recommendations(self, user_id: str, session_id: str, 
                           session_data: Dict[str, Any], user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Применение рекомендаций к сессии
        """
        # Получаем рекомендацию от адаптивного движка
        recommendation = self.adaptive_engine.process_session(
            user_id, session_id, session_data, user_profile
        )
        
        # Применяем рекомендации
        applied_changes = self._apply_adaptive_changes(recommendation)
        
        # Сохраняем информацию о применении
        self._record_application(user_id, session_id, recommendation)
        
        return {
            'recommendation': recommendation,
            'applied_changes': applied_changes,
            'success': True
        }
    
    def _apply_adaptive_changes(self, recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Применение адаптивных изменений"""
        changes = {}
        
        # Применение темпа
        if recommendation.pace != 'normal':
            changes['pace'] = {
                'old': 'normal',
                'new': recommendation.pace,
                'reason': f"Адаптация темпа на основе когнитивной нагрузки: {recommendation.reasoning['cognitive_load_analysis']['level']}"
            }
        
        # Применение сложности
        if recommendation.difficulty != 0.5:  # Предполагаем базовую сложность 0.5
            changes['difficulty'] = {
                'old': 0.5,
                'new': recommendation.difficulty,
                'reason': f"Адаптация сложности: {recommendation.reasoning['cognitive_load_analysis']['level']} нагрузка"
            }
        
        # Применение стиля контента
        changes['content_style'] = {
            'old': 'interactive',  # Предполагаем базовый стиль
            'new': recommendation.content_style,
            'reason': f"Адаптация стиля на основе вовлеченности: {recommendation.reasoning['engagement_analysis']['level']}"
        }
        
        # Применение типа задач
        changes['task_type'] = {
            'old': 'problem_solving',  # Предполагаем базовый тип
            'new': recommendation.task_type,
            'reason': f"Адаптация типа задач: фрустрация={recommendation.reasoning['frustration_detected']}"
        }
        
        # Применение перерыва
        if recommendation.break_type:
            changes['break'] = {
                'type': recommendation.break_type,
                'reason': f"Рекомендован перерыв: {recommendation.break_type}"
            }
        
        return changes
    
    def _record_application(self, user_id: str, session_id: str, recommendation: AdaptationRecommendation):
        """Запись информации о применении рекомендации"""
        applied_rec = AppliedRecommendation(
            user_id=user_id,
            session_id=session_id,
            recommendation_id=f"{recommendation.user_id}_{recommendation.session_id}_{int(recommendation.timestamp.timestamp())}",
            applied_at=datetime.now(),
            success=True
        )
        
        self.applied_recommendations.append(applied_rec)
        self._save_applied_recommendations()
    
    def provide_break_guidance(self, break_type: str) -> Dict[str, Any]:
        """Предоставление руководства по перерывам"""
        break_guidance = {
            'rest_break': {
                'duration': '5-10 минут',
                'activities': [
                    'Глубокое дыхание',
                    'Растяжка',
                    'Прогулка по комнате',
                    'Слушание музыки'
                ],
                'message': 'Время для отдыха! Сделайте перерыв и расслабьтесь.'
            },
            'micro_break': {
                'duration': '1-2 минуты',
                'activities': [
                    'Закрыть глаза и расслабиться',
                    'Глубоко вдохнуть',
                    'Посмотреть в окно',
                    'Потянуться'
                ],
                'message': 'Короткий перерыв поможет восстановить концентрацию.'
            },
            'active_break': {
                'duration': '3-5 минут',
                'activities': [
                    'Легкие физические упражнения',
                    'Танцы под музыку',
                    'Игра с мячом',
                    'Йога или растяжка'
                ],
                'message': 'Активный перерыв поможет повысить энергию и вовлеченность.'
            }
        }
        
        return break_guidance.get(break_type, {
            'duration': '2-3 минуты',
            'activities': ['Расслабление', 'Глубокое дыхание'],
            'message': 'Сделайте короткий перерыв для восстановления.'
        })
    
    def adapt_content_delivery(self, content_style: str, difficulty: float) -> Dict[str, Any]:
        """Адаптация способа подачи контента"""
        delivery_adaptations = {
            'video': {
                'speed': 'slow' if difficulty > 0.7 else 'normal',
                'subtitles': True,
                'pause_points': True,
                'interactive_elements': False
            },
            'text': {
                'font_size': 'large' if difficulty > 0.6 else 'normal',
                'line_spacing': 'increased' if difficulty > 0.6 else 'normal',
                'highlighting': True,
                'glossary': True
            },
            'interactive': {
                'step_by_step': True if difficulty > 0.6 else False,
                'immediate_feedback': True,
                'hints_available': True,
                'progress_indicator': True
            },
            'game': {
                'difficulty_level': 'easy' if difficulty > 0.7 else 'normal',
                'rewards': True,
                'leaderboard': False if difficulty > 0.6 else True,
                'social_features': True
            }
        }
        
        return delivery_adaptations.get(content_style, delivery_adaptations['interactive'])
    
    def adapt_task_sequence(self, task_type: str, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Адаптация последовательности задач"""
        sequence_adaptations = {
            'scaffolded': {
                'structure': 'guided',
                'hints': 'progressive',
                'examples': 'detailed',
                'practice': 'gradual'
            },
            'completion': {
                'structure': 'partial',
                'hints': 'minimal',
                'examples': 'brief',
                'practice': 'focused'
            },
            'problem_solving': {
                'structure': 'open',
                'hints': 'on_demand',
                'examples': 'varied',
                'practice': 'extensive'
            },
            'creative': {
                'structure': 'flexible',
                'hints': 'inspirational',
                'examples': 'diverse',
                'practice': 'exploratory'
            }
        }
        
        base_sequence = sequence_adaptations.get(task_type, sequence_adaptations['problem_solving'])
        
        # Дополнительная адаптация на основе профиля пользователя
        if user_profile.get('learning_style') == 'visual':
            base_sequence['visual_aids'] = True
        elif user_profile.get('learning_style') == 'auditory':
            base_sequence['audio_guidance'] = True
        elif user_profile.get('learning_style') == 'kinesthetic':
            base_sequence['hands_on'] = True
        
        return base_sequence
    
    def get_adaptation_feedback(self, user_id: str, session_id: str) -> Dict[str, Any]:
        """Получение обратной связи по адаптации"""
        user_recommendations = self.adaptive_engine.get_user_recommendations(user_id, 1)
        recent_recommendation = user_recommendations[0] if user_recommendations else None
        
        if not recent_recommendation:
            return {'message': 'Нет недавних рекомендаций для анализа'}
        
        feedback = {
            'recommendation': recent_recommendation,
            'effectiveness_indicators': {
                'confidence': recent_recommendation.confidence,
                'reasoning_quality': len(recent_recommendation.reasoning),
                'adaptation_completeness': self._assess_completeness(recent_recommendation)
            },
            'suggestions': self._generate_suggestions(recent_recommendation)
        }
        
        return feedback
    
    def _assess_completeness(self, recommendation: AdaptationRecommendation) -> float:
        """Оценка полноты адаптации"""
        completeness = 0.0
        
        # Проверяем наличие всех компонентов
        if recommendation.pace != 'normal':
            completeness += 0.2
        if recommendation.difficulty != 0.5:
            completeness += 0.2
        if recommendation.content_style != 'interactive':
            completeness += 0.2
        if recommendation.task_type != 'problem_solving':
            completeness += 0.2
        if recommendation.break_type:
            completeness += 0.2
        
        return completeness
    
    def _generate_suggestions(self, recommendation: AdaptationRecommendation) -> List[str]:
        """Генерация предложений по улучшению"""
        suggestions = []
        
        if recommendation.confidence < 0.6:
            suggestions.append('Рекомендуется собрать больше данных о пользователе для повышения точности')
        
        if recommendation.reasoning.get('frustration_detected'):
            suggestions.append('Обнаружена фрустрация - рассмотрите возможность упрощения материала')
        
        if recommendation.difficulty > 0.8:
            suggestions.append('Высокая сложность - убедитесь, что пользователь готов к такому уровню')
        
        if recommendation.break_type:
            suggestions.append('Рекомендуется предоставить руководство по перерыву')
        
        return suggestions
    
    def get_adaptation_statistics(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение статистики адаптации"""
        recommendations = self.adaptive_engine.get_user_recommendations(user_id, days)
        applied = [ar for ar in self.applied_recommendations if ar.user_id == user_id]
        
        if not recommendations:
            return {'message': 'Недостаточно данных для статистики'}
        
        # Статистика по типам адаптации
        pace_changes = sum(1 for r in recommendations if r.pace != 'normal')
        difficulty_changes = sum(1 for r in recommendations if r.difficulty != 0.5)
        style_changes = sum(1 for r in recommendations if r.content_style != 'interactive')
        break_triggers = sum(1 for r in recommendations if r.break_type)
        
        # Эффективность применения
        success_rate = sum(1 for ar in applied if ar.success) / len(applied) if applied else 0
        
        return {
            'total_recommendations': len(recommendations),
            'adaptation_frequency': {
                'pace_changes': pace_changes,
                'difficulty_changes': difficulty_changes,
                'style_changes': style_changes,
                'break_triggers': break_triggers
            },
            'effectiveness': {
                'success_rate': success_rate,
                'avg_confidence': sum(r.confidence for r in recommendations) / len(recommendations)
            },
            'trends': self.adaptive_engine.get_adaptation_trends(user_id, days)
        }


