"""
MainIntegration - Главный интеграционный сервис
Объединяет все компоненты эмоционального мониторинга и адаптивного обучения
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass

from ..analytics.session_data_model import SessionDataModel, SessionData
from ..analytics.feature_engineering import FeatureEngineering
from ..emotional_monitoring.emotional_test import EmotionalStateTest
from ..recommendation.adaptive_engine import AdaptiveEngine
from ..recommendation.recommendation_service import RecommendationService
from .avatar_integration import AvatarIntegration
from .gamification_integration import GamificationIntegration
from .lesson_integration import LessonIntegration


@dataclass
class ComprehensiveAdaptation:
    """Комплексная адаптация всех компонентов"""
    user_id: str
    session_id: str
    lesson_id: str
    avatar_id: str
    timestamp: datetime
    emotional_state: str
    performance_level: str
    cognitive_load: float
    engagement: float
    frustration: bool
    adaptations: Dict[str, Any]
    recommendations: Dict[str, Any]
    effectiveness_score: float


class MainIntegration:
    """Главный интеграционный сервис"""
    
    def __init__(self):
        # Инициализация всех компонентов
        self.session_model = SessionDataModel()
        self.feature_engineering = FeatureEngineering()
        self.emotional_test = EmotionalStateTest()
        self.adaptive_engine = AdaptiveEngine()
        self.recommendation_service = RecommendationService()
        self.avatar_integration = AvatarIntegration()
        self.gamification_integration = GamificationIntegration()
        self.lesson_integration = LessonIntegration()
        
        # База данных для комплексных адаптаций
        self.comprehensive_adaptations_db = "comprehensive_adaptations.json"
        self.comprehensive_adaptations: List[ComprehensiveAdaptation] = []
        self._load_comprehensive_adaptations()
    
    def _load_comprehensive_adaptations(self):
        """Загрузка комплексных адаптаций"""
        try:
            with open(self.comprehensive_adaptations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.comprehensive_adaptations = [
                    ComprehensiveAdaptation(
                        user_id=ca['user_id'],
                        session_id=ca['session_id'],
                        lesson_id=ca['lesson_id'],
                        avatar_id=ca['avatar_id'],
                        timestamp=datetime.fromisoformat(ca['timestamp']),
                        emotional_state=ca['emotional_state'],
                        performance_level=ca['performance_level'],
                        cognitive_load=ca['cognitive_load'],
                        engagement=ca['engagement'],
                        frustration=ca['frustration'],
                        adaptations=ca['adaptations'],
                        recommendations=ca['recommendations'],
                        effectiveness_score=ca['effectiveness_score']
                    )
                    for ca in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.comprehensive_adaptations = []
    
    def _save_comprehensive_adaptations(self):
        """Сохранение комплексных адаптаций"""
        data = []
        for ca in self.comprehensive_adaptations:
            data.append({
                'user_id': ca.user_id,
                'session_id': ca.session_id,
                'lesson_id': ca.lesson_id,
                'avatar_id': ca.avatar_id,
                'timestamp': ca.timestamp.isoformat(),
                'emotional_state': ca.emotional_state,
                'performance_level': ca.performance_level,
                'cognitive_load': ca.cognitive_load,
                'engagement': ca.engagement,
                'frustration': ca.frustration,
                'adaptations': ca.adaptations,
                'recommendations': ca.recommendations,
                'effectiveness_score': ca.effectiveness_score
            })
        
        with open(self.comprehensive_adaptations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def process_comprehensive_adaptation(self, user_id: str, session_id: str, lesson_id: str, 
                                       avatar_id: str, session_data: SessionData,
                                       user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Комплексная обработка адаптации всех компонентов системы
        """
        # 1. Получаем результаты эмоционального теста
        emotional_result = self._get_emotional_test_result(user_id, session_id)
        
        # 2. Вычисляем ключевые показатели
        baseline_data = self.session_model.get_baseline_data(user_id)
        cognitive_load = self.feature_engineering.calculate_cognitive_load(session_data, baseline_data)
        engagement = self.feature_engineering.calculate_engagement(session_data, baseline_data)
        frustration = self.feature_engineering.detect_frustration(session_data, [])
        
        # 3. Получаем рекомендации от адаптивного движка
        recommendation = self.adaptive_engine.process_session(
            user_id, session_id, session_data, user_profile
        )
        
        # 4. Адаптируем все компоненты
        avatar_adaptation = self.avatar_integration.adapt_avatar_behavior(
            avatar_id, user_id, session_id, emotional_result, session_data, recommendation
        )
        
        gamification_adaptation = self.gamification_integration.adapt_gamification_elements(
            user_id, session_id, emotional_result, session_data, recommendation
        )
        
        lesson_adaptation = self.lesson_integration.adapt_lesson_content(
            lesson_id, user_id, session_id, emotional_result, session_data, recommendation
        )
        
        # 5. Создаем комплексную адаптацию
        comprehensive_adaptation = ComprehensiveAdaptation(
            user_id=user_id,
            session_id=session_id,
            lesson_id=lesson_id,
            avatar_id=avatar_id,
            timestamp=datetime.now(),
            emotional_state=avatar_adaptation['emotional_state'],
            performance_level=gamification_adaptation['performance_level'],
            cognitive_load=cognitive_load,
            engagement=engagement,
            frustration=frustration,
            adaptations={
                'avatar': avatar_adaptation,
                'gamification': gamification_adaptation,
                'lesson': lesson_adaptation
            },
            recommendations={
                'avatar': avatar_adaptation['recommendations'],
                'gamification': gamification_adaptation['recommendations'],
                'lesson': lesson_adaptation['recommendations']
            },
            effectiveness_score=self._calculate_effectiveness_score(
                cognitive_load, engagement, frustration, session_data
            )
        )
        
        # 6. Сохраняем комплексную адаптацию
        self.comprehensive_adaptations.append(comprehensive_adaptation)
        self._save_comprehensive_adaptations()
        
        # 7. Применяем рекомендации
        applied_recommendations = self.recommendation_service.apply_recommendations(
            user_id, session_id, session_data.to_dict(), user_profile
        )
        
        return {
            'comprehensive_adaptation': comprehensive_adaptation,
            'applied_recommendations': applied_recommendations,
            'effectiveness_score': comprehensive_adaptation.effectiveness_score,
            'next_steps': self._generate_next_steps(comprehensive_adaptation)
        }
    
    def _get_emotional_test_result(self, user_id: str, session_id: str) -> 'EmotionalTestResult':
        """Получение результата эмоционального теста"""
        # В реальной системе здесь был бы запрос к базе данных
        # Для демонстрации создаем мок-результат
        from ..emotional_monitoring.emotional_test import EmotionalTestResult
        
        return EmotionalTestResult(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            self_report_score=3,
            dimensions={
                'mood': 3,
                'anxiety': 3,
                'concentration': 3,
                'engagement': 3,
                'stress': 3
            },
            follow_up_action=None,
            test_duration=30.0
        )
    
    def _calculate_effectiveness_score(self, cognitive_load: float, engagement: float, 
                                     frustration: bool, session_data: SessionData) -> float:
        """Вычисление общего балла эффективности"""
        # Базовый балл на основе производительности
        performance_score = session_data.performance.accuracy_rate
        
        # Корректировка на основе когнитивной нагрузки
        if cognitive_load > 0.7:
            performance_score *= 0.8
        elif cognitive_load < 0.3:
            performance_score *= 1.1
        
        # Корректировка на основе вовлеченности
        if engagement > 0.7:
            performance_score *= 1.2
        elif engagement < 0.3:
            performance_score *= 0.9
        
        # Корректировка на основе фрустрации
        if frustration:
            performance_score *= 0.7
        
        return min(performance_score, 1.0)
    
    def _generate_next_steps(self, adaptation: ComprehensiveAdaptation) -> List[str]:
        """Генерация следующих шагов на основе адаптации"""
        next_steps = []
        
        if adaptation.emotional_state == 'frustrated':
            next_steps.extend([
                'Предоставить дополнительные подсказки',
                'Упростить следующие задания',
                'Предложить перерыв',
                'Использовать поддерживающий тон аватара'
            ])
        elif adaptation.emotional_state == 'positive':
            next_steps.extend([
                'Предложить дополнительные вызовы',
                'Использовать более сложные задания',
                'Поощрить исследовательский подход',
                'Поделиться дополнительными материалами'
            ])
        
        if adaptation.cognitive_load > 0.7:
            next_steps.append('Снизить когнитивную нагрузку')
        
        if adaptation.engagement < 0.4:
            next_steps.append('Повысить вовлеченность через геймификацию')
        
        if adaptation.frustration:
            next_steps.append('Предоставить эмоциональную поддержку')
        
        return next_steps
    
    def get_user_adaptation_history(self, user_id: str, days: int = 7) -> List[ComprehensiveAdaptation]:
        """Получение истории адаптаций пользователя"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            ca for ca in self.comprehensive_adaptations 
            if ca.user_id == user_id and ca.timestamp.timestamp() > cutoff_date
        ]
    
    def get_adaptation_analytics(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение аналитики адаптаций"""
        history = self.get_user_adaptation_history(user_id, days)
        
        if not history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоциональных состояний
        emotional_states = [ca.emotional_state for ca in history]
        state_distribution = {}
        for state in emotional_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней производительности
        performance_levels = [ca.performance_level for ca in history]
        level_distribution = {}
        for level in performance_levels:
            level_distribution[level] = level_distribution.get(level, 0) + 1
        
        # Анализ эффективности
        effectiveness_scores = [ca.effectiveness_score for ca in history]
        avg_effectiveness = sum(effectiveness_scores) / len(effectiveness_scores)
        
        # Анализ трендов
        trends = self._analyze_trends(history)
        
        return {
            'total_adaptations': len(history),
            'emotional_state_distribution': state_distribution,
            'performance_level_distribution': level_distribution,
            'average_effectiveness': avg_effectiveness,
            'trends': trends,
            'recommendations': self._generate_analytics_recommendations(
                state_distribution, level_distribution, avg_effectiveness, trends
            )
        }
    
    def _analyze_trends(self, history: List[ComprehensiveAdaptation]) -> Dict[str, Any]:
        """Анализ трендов адаптации"""
        if len(history) < 2:
            return {'message': 'Недостаточно данных для анализа трендов'}
        
        # Анализ тренда эффективности
        effectiveness_scores = [ca.effectiveness_score for ca in history]
        effectiveness_trend = self._calculate_trend(effectiveness_scores)
        
        # Анализ тренда эмоциональных состояний
        emotional_states = [ca.emotional_state for ca in history]
        emotional_trend = self._analyze_emotional_trend(emotional_states)
        
        # Анализ тренда когнитивной нагрузки
        cognitive_loads = [ca.cognitive_load for ca in history]
        cognitive_trend = self._calculate_trend(cognitive_loads)
        
        # Анализ тренда вовлеченности
        engagements = [ca.engagement for ca in history]
        engagement_trend = self._calculate_trend(engagements)
        
        return {
            'effectiveness_trend': effectiveness_trend,
            'emotional_trend': emotional_trend,
            'cognitive_trend': cognitive_trend,
            'engagement_trend': engagement_trend
        }
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Вычисление тренда значений"""
        if len(values) < 2:
            return 'stable'
        
        first_half = values[:len(values)//2]
        second_half = values[len(values)//2:]
        
        first_avg = sum(first_half) / len(first_half)
        second_avg = sum(second_half) / len(second_half)
        
        if second_avg > first_avg + 0.1:
            return 'improving'
        elif second_avg < first_avg - 0.1:
            return 'declining'
        else:
            return 'stable'
    
    def _analyze_emotional_trend(self, emotional_states: List[str]) -> str:
        """Анализ тренда эмоциональных состояний"""
        if len(emotional_states) < 2:
            return 'stable'
        
        # Подсчитываем переходы между состояниями
        positive_transitions = 0
        negative_transitions = 0
        
        for i in range(1, len(emotional_states)):
            prev = emotional_states[i-1]
            curr = emotional_states[i]
            
            if (prev == 'frustrated' and curr in ['negative', 'neutral', 'positive']) or \
               (prev == 'negative' and curr in ['neutral', 'positive']) or \
               (prev == 'neutral' and curr == 'positive'):
                positive_transitions += 1
            elif (prev == 'positive' and curr in ['neutral', 'negative', 'frustrated']) or \
                 (prev == 'neutral' and curr in ['negative', 'frustrated']) or \
                 (prev == 'negative' and curr == 'frustrated'):
                negative_transitions += 1
        
        if positive_transitions > negative_transitions:
            return 'improving'
        elif negative_transitions > positive_transitions:
            return 'declining'
        else:
            return 'stable'
    
    def _generate_analytics_recommendations(self, state_distribution: Dict[str, int],
                                          level_distribution: Dict[str, int],
                                          avg_effectiveness: float,
                                          trends: Dict[str, Any]) -> List[str]:
        """Генерация рекомендаций на основе аналитики"""
        recommendations = []
        
        # Рекомендации на основе эмоциональных состояний
        if state_distribution.get('frustrated', 0) > state_distribution.get('positive', 0):
            recommendations.append('Увеличьте поддерживающие элементы в обучении')
        
        if state_distribution.get('negative', 0) > state_distribution.get('neutral', 0):
            recommendations.append('Добавьте больше мотивирующих элементов')
        
        # Рекомендации на основе производительности
        if level_distribution.get('low', 0) > level_distribution.get('high', 0):
            recommendations.append('Снизьте общую сложность обучения')
        
        if level_distribution.get('excellent', 0) > 0:
            recommendations.append('Добавьте продвинутые материалы для отличников')
        
        # Рекомендации на основе эффективности
        if avg_effectiveness < 0.5:
            recommendations.append('Пересмотрите стратегию адаптации')
        elif avg_effectiveness > 0.8:
            recommendations.append('Отличная адаптация! Продолжайте в том же духе')
        
        # Рекомендации на основе трендов
        if trends.get('effectiveness_trend') == 'declining':
            recommendations.append('Обратите внимание на снижение эффективности')
        
        if trends.get('emotional_trend') == 'declining':
            recommendations.append('Улучшите эмоциональную поддержку')
        
        if trends.get('cognitive_trend') == 'improving':
            recommendations.append('Когнитивная нагрузка оптимизируется')
        
        if trends.get('engagement_trend') == 'declining':
            recommendations.append('Повысьте вовлеченность через геймификацию')
        
        return recommendations
    
    def get_system_health(self) -> Dict[str, Any]:
        """Получение состояния системы"""
        total_adaptations = len(self.comprehensive_adaptations)
        recent_adaptations = len([
            ca for ca in self.comprehensive_adaptations 
            if ca.timestamp.timestamp() > datetime.now().timestamp() - 24 * 60 * 60
        ])
        
        # Анализ эффективности системы
        if total_adaptations > 0:
            avg_effectiveness = sum(ca.effectiveness_score for ca in self.comprehensive_adaptations) / total_adaptations
        else:
            avg_effectiveness = 0.0
        
        return {
            'total_adaptations': total_adaptations,
            'recent_adaptations': recent_adaptations,
            'average_effectiveness': avg_effectiveness,
            'system_status': 'healthy' if avg_effectiveness > 0.6 else 'needs_attention',
            'components_status': {
                'emotional_monitoring': 'active',
                'adaptive_engine': 'active',
                'avatar_integration': 'active',
                'gamification_integration': 'active',
                'lesson_integration': 'active'
            }
        }


