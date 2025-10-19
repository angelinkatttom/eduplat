"""
GamificationIntegration - Интеграция с геймификацией
Адаптация игровых элементов на основе эмоционального состояния и производительности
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
class GamificationAdaptation:
    """Адаптация геймификации"""
    user_id: str
    session_id: str
    emotional_state: str
    performance_level: str  # 'low'|'medium'|'high'|'excellent'
    gamification_type: str  # 'points'|'badges'|'leaderboard'|'challenges'|'rewards'
    adaptation_params: Dict[str, Any]
    timestamp: datetime


class GamificationIntegration:
    """Интеграция эмоционального мониторинга с геймификацией"""
    
    def __init__(self):
        self.gamification_adaptations_db = "gamification_adaptations.json"
        self.gamification_adaptations: List[GamificationAdaptation] = []
        self._load_adaptations()
    
    def _load_adaptations(self):
        """Загрузка адаптаций геймификации"""
        try:
            with open(self.gamification_adaptations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.gamification_adaptations = [
                    GamificationAdaptation(
                        user_id=ga['user_id'],
                        session_id=ga['session_id'],
                        emotional_state=ga['emotional_state'],
                        performance_level=ga['performance_level'],
                        gamification_type=ga['gamification_type'],
                        adaptation_params=ga['adaptation_params'],
                        timestamp=datetime.fromisoformat(ga['timestamp'])
                    )
                    for ga in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.gamification_adaptations = []
    
    def _save_adaptations(self):
        """Сохранение адаптаций геймификации"""
        data = []
        for ga in self.gamification_adaptations:
            data.append({
                'user_id': ga.user_id,
                'session_id': ga.session_id,
                'emotional_state': ga.emotional_state,
                'performance_level': ga.performance_level,
                'gamification_type': ga.gamification_type,
                'adaptation_params': ga.adaptation_params,
                'timestamp': ga.timestamp.isoformat()
            })
        
        with open(self.gamification_adaptations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def adapt_gamification_elements(self, user_id: str, session_id: str,
                                  emotional_result: EmotionalTestResult,
                                  session_data: SessionData,
                                  recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """
        Адаптация игровых элементов на основе эмоционального состояния и производительности
        """
        # Определяем эмоциональное состояние
        emotional_state = self._determine_emotional_state(emotional_result, session_data)
        
        # Определяем уровень производительности
        performance_level = self._determine_performance_level(session_data)
        
        # Получаем адаптации геймификации
        gamification_adaptations = self._get_gamification_adaptations(
            emotional_state, performance_level, recommendation
        )
        
        # Создаем адаптацию
        adaptation = GamificationAdaptation(
            user_id=user_id,
            session_id=session_id,
            emotional_state=emotional_state,
            performance_level=performance_level,
            gamification_type='comprehensive',
            adaptation_params=gamification_adaptations,
            timestamp=datetime.now()
        )
        
        # Сохраняем адаптацию
        self.gamification_adaptations.append(adaptation)
        self._save_adaptations()
        
        return {
            'user_id': user_id,
            'session_id': session_id,
            'emotional_state': emotional_state,
            'performance_level': performance_level,
            'gamification_adaptations': gamification_adaptations,
            'recommendations': self._generate_gamification_recommendations(
                emotional_state, performance_level, recommendation
            )
        }
    
    def _determine_emotional_state(self, emotional_result: EmotionalTestResult, 
                                 session_data: SessionData) -> str:
        """Определение эмоционального состояния для геймификации"""
        mood = emotional_result.dimensions.get('mood', 3)
        engagement = emotional_result.dimensions.get('engagement', 3)
        stress = emotional_result.dimensions.get('stress', 3)
        
        if mood <= 2 or stress >= 4:
            return 'frustrated'
        elif mood >= 4 and engagement >= 4:
            return 'positive'
        elif engagement <= 2:
            return 'negative'
        else:
            return 'neutral'
    
    def _determine_performance_level(self, session_data: SessionData) -> str:
        """Определение уровня производительности"""
        accuracy = session_data.performance.accuracy_rate
        retry_count = session_data.performance.retry_count
        hint_usage = session_data.behavioral.hint_usage_count
        
        if accuracy >= 0.9 and retry_count <= 1 and hint_usage <= 1:
            return 'excellent'
        elif accuracy >= 0.7 and retry_count <= 2 and hint_usage <= 2:
            return 'high'
        elif accuracy >= 0.5 and retry_count <= 3 and hint_usage <= 3:
            return 'medium'
        else:
            return 'low'
    
    def _get_gamification_adaptations(self, emotional_state: str, performance_level: str,
                                     recommendation: AdaptationRecommendation) -> Dict[str, Any]:
        """Получение адаптаций геймификации"""
        adaptations = {
            'points_system': self._adapt_points_system(emotional_state, performance_level),
            'badges': self._adapt_badges(emotional_state, performance_level),
            'leaderboard': self._adapt_leaderboard(emotional_state, performance_level),
            'challenges': self._adapt_challenges(emotional_state, performance_level),
            'rewards': self._adapt_rewards(emotional_state, performance_level),
            'progress_indicators': self._adapt_progress_indicators(emotional_state, performance_level)
        }
        
        return adaptations
    
    def _adapt_points_system(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация системы очков"""
        points_adaptations = {
            'frustrated': {
                'base_points': 20,  # Увеличенные базовые очки
                'bonus_multiplier': 1.5,  # Бонус за попытки
                'penalty_reduction': 0.5,  # Снижение штрафов
                'encouragement_bonus': 10,  # Бонус за поощрение
                'message': 'Каждая попытка важна! +{points} очков за старание!'
            },
            'negative': {
                'base_points': 15,
                'bonus_multiplier': 1.2,
                'penalty_reduction': 0.7,
                'encouragement_bonus': 5,
                'message': 'Хорошая работа! +{points} очков!'
            },
            'neutral': {
                'base_points': 10,
                'bonus_multiplier': 1.0,
                'penalty_reduction': 1.0,
                'encouragement_bonus': 0,
                'message': 'Получено {points} очков!'
            },
            'positive': {
                'base_points': 10,
                'bonus_multiplier': 1.0,
                'penalty_reduction': 1.0,
                'encouragement_bonus': 0,
                'message': 'Отлично! {points} очков!'
            }
        }
        
        return points_adaptations.get(emotional_state, points_adaptations['neutral'])
    
    def _adapt_badges(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация системы значков"""
        badge_adaptations = {
            'frustrated': {
                'difficulty_threshold': 0.3,  # Сниженный порог
                'new_badges': [
                    'persistence_badge',  # За настойчивость
                    'effort_badge',  # За усилия
                    'improvement_badge'  # За улучшение
                ],
                'unlock_message': 'Отлично! Вы получили значок за настойчивость!'
            },
            'negative': {
                'difficulty_threshold': 0.5,
                'new_badges': [
                    'progress_badge',  # За прогресс
                    'determination_badge'  # За решимость
                ],
                'unlock_message': 'Поздравляем! Новый значок!'
            },
            'neutral': {
                'difficulty_threshold': 0.7,
                'new_badges': [
                    'standard_badge'  # Стандартные значки
                ],
                'unlock_message': 'Получен новый значок!'
            },
            'positive': {
                'difficulty_threshold': 0.8,
                'new_badges': [
                    'excellence_badge',  # За отличные результаты
                    'mastery_badge',  # За мастерство
                    'champion_badge'  # За чемпионство
                ],
                'unlock_message': 'Потрясающе! Редкий значок!'
            }
        }
        
        return badge_adaptations.get(emotional_state, badge_adaptations['neutral'])
    
    def _adapt_leaderboard(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация таблицы лидеров"""
        leaderboard_adaptations = {
            'frustrated': {
                'visibility': 'hidden',  # Скрыть таблицу лидеров
                'focus': 'personal_progress',
                'comparison': 'self_only',
                'message': 'Сосредоточьтесь на своем прогрессе!'
            },
            'negative': {
                'visibility': 'limited',
                'focus': 'peer_support',
                'comparison': 'similar_level',
                'message': 'Сравнитесь с учениками вашего уровня!'
            },
            'neutral': {
                'visibility': 'normal',
                'focus': 'competition',
                'comparison': 'all_users',
                'message': 'Посмотрите, как вы выглядите среди других!'
            },
            'positive': {
                'visibility': 'enhanced',
                'focus': 'achievement',
                'comparison': 'top_players',
                'message': 'Вы в топе! Продолжайте в том же духе!'
            }
        }
        
        return leaderboard_adaptations.get(emotional_state, leaderboard_adaptations['neutral'])
    
    def _adapt_challenges(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация вызовов и заданий"""
        challenge_adaptations = {
            'frustrated': {
                'difficulty': 'easy',
                'frequency': 'reduced',
                'type': 'supportive',
                'rewards': 'increased',
                'challenges': [
                    'daily_effort_challenge',
                    'improvement_challenge',
                    'persistence_challenge'
                ]
            },
            'negative': {
                'difficulty': 'medium',
                'frequency': 'normal',
                'type': 'motivational',
                'rewards': 'normal',
                'challenges': [
                    'progress_challenge',
                    'determination_challenge'
                ]
            },
            'neutral': {
                'difficulty': 'normal',
                'frequency': 'normal',
                'type': 'standard',
                'rewards': 'normal',
                'challenges': [
                    'standard_challenge'
                ]
            },
            'positive': {
                'difficulty': 'hard',
                'frequency': 'increased',
                'type': 'competitive',
                'rewards': 'premium',
                'challenges': [
                    'mastery_challenge',
                    'excellence_challenge',
                    'champion_challenge'
                ]
            }
        }
        
        return challenge_adaptations.get(emotional_state, challenge_adaptations['neutral'])
    
    def _adapt_rewards(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация системы наград"""
        reward_adaptations = {
            'frustrated': {
                'frequency': 'high',
                'type': 'encouragement',
                'value': 'high',
                'rewards': [
                    'motivation_boost',
                    'extra_time',
                    'hint_unlock',
                    'progress_celebration'
                ]
            },
            'negative': {
                'frequency': 'moderate',
                'type': 'support',
                'value': 'medium',
                'rewards': [
                    'progress_acknowledgment',
                    'effort_recognition',
                    'improvement_celebration'
                ]
            },
            'neutral': {
                'frequency': 'normal',
                'type': 'standard',
                'value': 'normal',
                'rewards': [
                    'completion_reward',
                    'achievement_reward'
                ]
            },
            'positive': {
                'frequency': 'normal',
                'type': 'premium',
                'value': 'high',
                'rewards': [
                    'excellence_reward',
                    'mastery_reward',
                    'champion_reward',
                    'special_achievement'
                ]
            }
        }
        
        return reward_adaptations.get(emotional_state, reward_adaptations['neutral'])
    
    def _adapt_progress_indicators(self, emotional_state: str, performance_level: str) -> Dict[str, Any]:
        """Адаптация индикаторов прогресса"""
        progress_adaptations = {
            'frustrated': {
                'granularity': 'fine',  # Более детальный прогресс
                'milestones': 'frequent',  # Частые вехи
                'celebration': 'encouraging',
                'visual_style': 'supportive',
                'indicators': [
                    'effort_progress',
                    'attempt_progress',
                    'improvement_progress'
                ]
            },
            'negative': {
                'granularity': 'medium',
                'milestones': 'moderate',
                'celebration': 'supportive',
                'visual_style': 'motivational',
                'indicators': [
                    'progress_tracker',
                    'achievement_tracker'
                ]
            },
            'neutral': {
                'granularity': 'normal',
                'milestones': 'standard',
                'celebration': 'normal',
                'visual_style': 'standard',
                'indicators': [
                    'standard_progress'
                ]
            },
            'positive': {
                'granularity': 'coarse',
                'milestones': 'challenging',
                'celebration': 'exciting',
                'visual_style': 'premium',
                'indicators': [
                    'mastery_progress',
                    'excellence_progress',
                    'champion_progress'
                ]
            }
        }
        
        return progress_adaptations.get(emotional_state, progress_adaptations['neutral'])
    
    def _generate_gamification_recommendations(self, emotional_state: str, 
                                            performance_level: str,
                                            recommendation: AdaptationRecommendation) -> List[str]:
        """Генерация рекомендаций по геймификации"""
        recommendations = []
        
        if emotional_state == 'frustrated':
            recommendations.extend([
                'Увеличьте базовые очки для поощрения',
                'Добавьте значки за настойчивость и усилия',
                'Скрыть таблицу лидеров, чтобы не создавать дополнительный стресс',
                'Предлагайте более простые вызовы',
                'Увеличьте частоту наград для мотивации'
            ])
        elif emotional_state == 'negative':
            recommendations.extend([
                'Используйте мотивирующие сообщения',
                'Показывайте прогресс и достижения',
                'Предлагайте вызовы средней сложности',
                'Используйте поддерживающие награды'
            ])
        elif emotional_state == 'positive':
            recommendations.extend([
                'Предлагайте сложные вызовы для поддержания интереса',
                'Используйте премиальные награды',
                'Показывайте достижения в таблице лидеров',
                'Добавьте значки за мастерство и превосходство'
            ])
        
        # Рекомендации на основе производительности
        if performance_level == 'low':
            recommendations.append('Снизьте пороги для получения значков')
        elif performance_level == 'excellent':
            recommendations.append('Предлагайте эксклюзивные награды')
        
        # Рекомендации на основе адаптации
        if recommendation.difficulty < 0.5:
            recommendations.append('Упростите игровые элементы')
        elif recommendation.difficulty > 0.7:
            recommendations.append('Добавьте более сложные игровые механики')
        
        return recommendations
    
    def get_gamification_analytics(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение аналитики геймификации"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        user_adaptations = [
            ga for ga in self.gamification_adaptations 
            if ga.user_id == user_id and ga.timestamp.timestamp() > cutoff_date
        ]
        
        if not user_adaptations:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоциональных состояний
        emotional_states = [ga.emotional_state for ga in user_adaptations]
        state_distribution = {}
        for state in emotional_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней производительности
        performance_levels = [ga.performance_level for ga in user_adaptations]
        level_distribution = {}
        for level in performance_levels:
            level_distribution[level] = level_distribution.get(level, 0) + 1
        
        # Анализ эффективности геймификации
        effectiveness = self._calculate_gamification_effectiveness(user_adaptations)
        
        return {
            'total_adaptations': len(user_adaptations),
            'emotional_state_distribution': state_distribution,
            'performance_level_distribution': level_distribution,
            'effectiveness_score': effectiveness,
            'recommendations': self._generate_analytics_recommendations(
                state_distribution, level_distribution, effectiveness
            )
        }
    
    def _calculate_gamification_effectiveness(self, adaptations: List[GamificationAdaptation]) -> float:
        """Вычисление эффективности геймификации"""
        if not adaptations:
            return 0.0
        
        # Анализируем переходы между состояниями
        state_transitions = []
        for i in range(1, len(adaptations)):
            prev_state = adaptations[i-1].emotional_state
            curr_state = adaptations[i].emotional_state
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
    
    def _generate_analytics_recommendations(self, state_distribution: Dict[str, int],
                                         level_distribution: Dict[str, int],
                                         effectiveness: float) -> List[str]:
        """Генерация рекомендаций на основе аналитики"""
        recommendations = []
        
        # Рекомендации на основе эмоциональных состояний
        if state_distribution.get('frustrated', 0) > state_distribution.get('positive', 0):
            recommendations.append('Увеличьте поддерживающие игровые элементы')
        
        if state_distribution.get('negative', 0) > state_distribution.get('neutral', 0):
            recommendations.append('Добавьте больше мотивирующих элементов')
        
        # Рекомендации на основе производительности
        if level_distribution.get('low', 0) > level_distribution.get('high', 0):
            recommendations.append('Снизьте пороги для достижений')
        
        if level_distribution.get('excellent', 0) > 0:
            recommendations.append('Добавьте эксклюзивные награды для отличников')
        
        # Рекомендации на основе эффективности
        if effectiveness < 0.3:
            recommendations.append('Пересмотрите стратегию геймификации')
        elif effectiveness > 0.7:
            recommendations.append('Отличная работа! Продолжайте в том же духе')
        
        return recommendations


