"""
AdaptiveEngine - Главный адаптивный движок
Объединяет все модули для принятия решений об адаптации
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass

from ..analytics.session_data_model import SessionDataModel, SessionData
from ..analytics.feature_engineering import FeatureEngineering
from ..emotional_monitoring.emotional_test import EmotionalStateTest


@dataclass
class AdaptationRecommendation:
    """Рекомендация по адаптации"""
    user_id: str
    session_id: str
    timestamp: datetime
    pace: str  # 'slow'|'normal'|'fast'|'adaptive'
    difficulty: float  # 0.1-1.0
    content_style: str  # 'video'|'text'|'interactive'|'game'
    task_type: str  # 'scaffolded'|'completion'|'problem_solving'|'creative'
    break_type: Optional[str]  # 'rest_break'|'micro_break'|'active_break'
    reasoning: Dict[str, Any]  # Обоснование рекомендаций
    confidence: float  # 0-1, уверенность в рекомендации


class AdaptiveEngine:
    """Главный адаптивный движок"""
    
    def __init__(self):
        self.session_model = SessionDataModel()
        self.feature_engineering = FeatureEngineering()
        self.emotional_test = EmotionalStateTest()
        self.recommendations_db = "adaptive_recommendations.json"
        self.recommendations: List[AdaptationRecommendation] = []
        self._load_recommendations()
    
    def _load_recommendations(self):
        """Загрузка сохраненных рекомендаций"""
        try:
            with open(self.recommendations_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.recommendations = [
                    AdaptationRecommendation(
                        user_id=r['user_id'],
                        session_id=r['session_id'],
                        timestamp=datetime.fromisoformat(r['timestamp']),
                        pace=r['pace'],
                        difficulty=r['difficulty'],
                        content_style=r['content_style'],
                        task_type=r['task_type'],
                        break_type=r.get('break_type'),
                        reasoning=r['reasoning'],
                        confidence=r['confidence']
                    )
                    for r in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.recommendations = []
    
    def _save_recommendations(self):
        """Сохранение рекомендаций"""
        data = []
        for rec in self.recommendations:
            data.append({
                'user_id': rec.user_id,
                'session_id': rec.session_id,
                'timestamp': rec.timestamp.isoformat(),
                'pace': rec.pace,
                'difficulty': rec.difficulty,
                'content_style': rec.content_style,
                'task_type': rec.task_type,
                'break_type': rec.break_type,
                'reasoning': rec.reasoning,
                'confidence': rec.confidence
            })
        
        with open(self.recommendations_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def process_session(self, user_id: str, session_id: str, 
                       session_data: SessionData, user_profile: Dict[str, Any]) -> AdaptationRecommendation:
        """
        Обработка сессии и генерация рекомендаций
        """
        # Получаем базовые данные и историю
        baseline_data = self.session_model.get_baseline_data(user_id)
        recent_history = self.session_model.get_user_sessions(user_id, 10)
        
        # Вычисляем ключевые показатели
        cognitive_load = self.feature_engineering.calculate_cognitive_load(session_data, baseline_data)
        engagement = self.feature_engineering.calculate_engagement(session_data, baseline_data)
        frustration = self.feature_engineering.detect_frustration(session_data, recent_history)
        
        # Сохраняем в аналитику
        self._save_to_analytics(user_id, session_id, {
            'cognitive_load': cognitive_load,
            'engagement': engagement,
            'frustration': frustration,
            'timestamp': datetime.now().isoformat()
        })
        
        # Определяем адаптации
        session_duration = self._calculate_session_duration(session_data)
        age = user_profile.get('age', 10)  # По умолчанию 10 лет
        
        # Проверка на перерыв
        break_type = self.feature_engineering.should_trigger_break(
            session_duration, cognitive_load, engagement, age
        )
        
        # Адаптация сложности
        current_difficulty = session_data.context.difficulty
        new_difficulty = self.feature_engineering.adapt_difficulty(
            current_difficulty, cognitive_load, session_data.performance, engagement
        )
        
        # Адаптация стиля
        content_style = self.feature_engineering.adapt_style(
            user_profile, cognitive_load, engagement, session_data.context.format
        )
        
        # Адаптация типа задач
        task_type = self.feature_engineering.adapt_task_type(
            frustration, cognitive_load, user_profile
        )
        
        # Определение темпа
        pace = self.feature_engineering.determine_pace(cognitive_load, engagement, age)
        
        # Формирование обоснования
        reasoning = self._generate_reasoning(
            cognitive_load, engagement, frustration, session_data, user_profile
        )
        
        # Вычисление уверенности
        confidence = self._calculate_confidence(cognitive_load, engagement, recent_history)
        
        # Создание рекомендации
        recommendation = AdaptationRecommendation(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            pace=pace,
            difficulty=new_difficulty,
            content_style=content_style,
            task_type=task_type,
            break_type=break_type,
            reasoning=reasoning,
            confidence=confidence
        )
        
        # Сохранение рекомендации
        self.recommendations.append(recommendation)
        self._save_recommendations()
        
        return recommendation
    
    def _calculate_session_duration(self, session_data: SessionData) -> float:
        """Вычисление продолжительности сессии в минутах"""
        # Используем время выполнения задач как приблизительную продолжительность
        return session_data.behavioral.task_completion_time / 60000  # Конвертируем мс в минуты
    
    def _generate_reasoning(self, cognitive_load: float, engagement: float, 
                          frustration: bool, session_data: SessionData, 
                          user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Генерация обоснования рекомендаций"""
        reasoning = {
            'cognitive_load_analysis': {
                'value': cognitive_load,
                'level': self._get_level_description(cognitive_load),
                'impact': 'high' if cognitive_load > 0.7 else 'medium' if cognitive_load > 0.4 else 'low'
            },
            'engagement_analysis': {
                'value': engagement,
                'level': self._get_level_description(engagement),
                'impact': 'high' if engagement > 0.7 else 'medium' if engagement > 0.4 else 'low'
            },
            'frustration_detected': frustration,
            'performance_metrics': {
                'accuracy': session_data.performance.accuracy_rate,
                'retry_count': session_data.performance.retry_count,
                'hint_usage': session_data.behavioral.hint_usage_count
            },
            'user_profile_factors': {
                'age': user_profile.get('age', 'unknown'),
                'learning_style': user_profile.get('vark_style', 'unknown'),
                'self_efficacy': user_profile.get('self_efficacy', 'unknown')
            }
        }
        
        return reasoning
    
    def _get_level_description(self, value: float) -> str:
        """Получение текстового описания уровня"""
        if value >= 0.8:
            return 'very_high'
        elif value >= 0.6:
            return 'high'
        elif value >= 0.4:
            return 'medium'
        elif value >= 0.2:
            return 'low'
        else:
            return 'very_low'
    
    def _calculate_confidence(self, cognitive_load: float, engagement: float, 
                           history: List[SessionData]) -> float:
        """Вычисление уверенности в рекомендации"""
        # Базовая уверенность на основе четкости сигналов
        base_confidence = 0.5
        
        # Повышение уверенности при четких сигналах
        if cognitive_load > 0.8 or cognitive_load < 0.2:
            base_confidence += 0.2
        
        if engagement > 0.8 or engagement < 0.2:
            base_confidence += 0.2
        
        # Повышение уверенности при наличии истории
        if len(history) >= 3:
            base_confidence += 0.1
        
        return min(base_confidence, 1.0)
    
    def _save_to_analytics(self, user_id: str, session_id: str, metrics: Dict[str, Any]):
        """Сохранение метрик в аналитику"""
        analytics_file = "adaptive_analytics.json"
        try:
            with open(analytics_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = []
        
        data.append({
            'user_id': user_id,
            'session_id': session_id,
            'metrics': metrics
        })
        
        with open(analytics_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_user_recommendations(self, user_id: str, days: int = 7) -> List[AdaptationRecommendation]:
        """Получение рекомендаций пользователя за период"""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [
            r for r in self.recommendations 
            if r.user_id == user_id and r.timestamp > cutoff_date
        ]
    
    def get_adaptation_trends(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Анализ трендов адаптации"""
        recommendations = self.get_user_recommendations(user_id, days)
        
        if not recommendations:
            return {}
        
        # Анализ изменений сложности
        difficulties = [r.difficulty for r in recommendations]
        difficulty_trend = self._calculate_trend(difficulties)
        
        # Анализ стилей контента
        content_styles = [r.content_style for r in recommendations]
        style_distribution = self._count_distribution(content_styles)
        
        # Анализ типов задач
        task_types = [r.task_type for r in recommendations]
        task_distribution = self._count_distribution(task_types)
        
        # Анализ перерывов
        breaks = [r.break_type for r in recommendations if r.break_type]
        break_frequency = len(breaks) / len(recommendations)
        
        return {
            'difficulty_trend': difficulty_trend,
            'style_distribution': style_distribution,
            'task_distribution': task_distribution,
            'break_frequency': break_frequency,
            'total_recommendations': len(recommendations),
            'avg_confidence': sum(r.confidence for r in recommendations) / len(recommendations)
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
            return 'increasing'
        elif second_avg < first_avg - 0.1:
            return 'decreasing'
        else:
            return 'stable'
    
    def _count_distribution(self, items: List[str]) -> Dict[str, int]:
        """Подсчет распределения элементов"""
        distribution = {}
        for item in items:
            distribution[item] = distribution.get(item, 0) + 1
        return distribution
    
    def get_learning_insights(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение инсайтов об обучении"""
        recommendations = self.get_user_recommendations(user_id, days)
        trends = self.get_adaptation_trends(user_id, days)
        
        insights = {
            'adaptation_summary': trends,
            'recommendations': []
        }
        
        # Генерация рекомендаций на основе трендов
        if trends.get('difficulty_trend') == 'increasing':
            insights['recommendations'].append('Сложность постепенно увеличивается - хороший знак прогресса')
        
        if trends.get('break_frequency', 0) > 0.3:
            insights['recommendations'].append('Частые перерывы - возможно, стоит пересмотреть нагрузку')
        
        if trends.get('avg_confidence', 0) < 0.6:
            insights['recommendations'].append('Низкая уверенность в рекомендациях - нужно больше данных')
        
        return insights


