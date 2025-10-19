"""
AnalyticsService - Сервис аналитики
Сбор и анализ данных о поведении и производительности пользователей
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

from .session_data_model import SessionDataModel, SessionData
from .feature_engineering import FeatureEngineering


@dataclass
class AnalyticsData:
    """Данные аналитики"""
    user_id: str
    session_id: str
    timestamp: datetime
    metrics: Dict[str, Any]
    insights: List[str]
    recommendations: List[str]


class AnalyticsService:
    """Сервис аналитики"""
    
    def __init__(self):
        self.session_model = SessionDataModel()
        self.feature_engineering = FeatureEngineering()
        self.analytics_db = "analytics_data.json"
        self.analytics_data: List[AnalyticsData] = []
        self._load_analytics()
    
    def _load_analytics(self):
        """Загрузка данных аналитики"""
        try:
            with open(self.analytics_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.analytics_data = [
                    AnalyticsData(
                        user_id=ad['user_id'],
                        session_id=ad['session_id'],
                        timestamp=datetime.fromisoformat(ad['timestamp']),
                        metrics=ad['metrics'],
                        insights=ad['insights'],
                        recommendations=ad['recommendations']
                    )
                    for ad in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.analytics_data = []
    
    def _save_analytics(self):
        """Сохранение данных аналитики"""
        data = []
        for ad in self.analytics_data:
            data.append({
                'user_id': ad.user_id,
                'session_id': ad.session_id,
                'timestamp': ad.timestamp.isoformat(),
                'metrics': ad.metrics,
                'insights': ad.insights,
                'recommendations': ad.recommendations
            })
        
        with open(self.analytics_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def analyze_session(self, user_id: str, session_id: str, session_data: SessionData) -> AnalyticsData:
        """Анализ сессии пользователя"""
        # Получаем базовые данные
        baseline_data = self.session_model.get_baseline_data(user_id)
        
        # Вычисляем ключевые показатели
        cognitive_load = self.feature_engineering.calculate_cognitive_load(session_data, baseline_data)
        engagement = self.feature_engineering.calculate_engagement(session_data, baseline_data)
        frustration = self.feature_engineering.detect_frustration(session_data, [])
        
        # Создаем метрики
        metrics = {
            'cognitive_load': cognitive_load,
            'engagement': engagement,
            'frustration': frustration,
            'accuracy': session_data.performance.accuracy_rate,
            'response_time': session_data.behavioral.response_time,
            'hint_usage': session_data.behavioral.hint_usage_count,
            'retry_count': session_data.performance.retry_count
        }
        
        # Генерируем инсайты
        insights = self._generate_insights(metrics)
        
        # Генерируем рекомендации
        recommendations = self._generate_recommendations(metrics, insights)
        
        # Создаем данные аналитики
        analytics_data = AnalyticsData(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            metrics=metrics,
            insights=insights,
            recommendations=recommendations
        )
        
        # Сохраняем данные
        self.analytics_data.append(analytics_data)
        self._save_analytics()
        
        return analytics_data
    
    def _generate_insights(self, metrics: Dict[str, Any]) -> List[str]:
        """Генерация инсайтов на основе метрик"""
        insights = []
        
        # Анализ когнитивной нагрузки
        if metrics['cognitive_load'] > 0.7:
            insights.append('Высокая когнитивная нагрузка - рекомендуется упростить материал')
        elif metrics['cognitive_load'] < 0.3:
            insights.append('Низкая когнитивная нагрузка - можно увеличить сложность')
        
        # Анализ вовлеченности
        if metrics['engagement'] > 0.7:
            insights.append('Высокая вовлеченность - отличный знак!')
        elif metrics['engagement'] < 0.4:
            insights.append('Низкая вовлеченность - рекомендуется добавить интерактивные элементы')
        
        # Анализ фрустрации
        if metrics['frustration']:
            insights.append('Обнаружена фрустрация - требуется дополнительная поддержка')
        
        # Анализ точности
        if metrics['accuracy'] > 0.8:
            insights.append('Отличная точность выполнения заданий')
        elif metrics['accuracy'] < 0.5:
            insights.append('Низкая точность - рекомендуется пересмотреть подход к обучению')
        
        return insights
    
    def _generate_recommendations(self, metrics: Dict[str, Any], insights: List[str]) -> List[str]:
        """Генерация рекомендаций на основе метрик и инсайтов"""
        recommendations = []
        
        # Рекомендации на основе когнитивной нагрузки
        if metrics['cognitive_load'] > 0.7:
            recommendations.append('Снизить сложность заданий')
            recommendations.append('Увеличить количество перерывов')
        elif metrics['cognitive_load'] < 0.3:
            recommendations.append('Увеличить сложность заданий')
            recommendations.append('Добавить дополнительные вызовы')
        
        # Рекомендации на основе вовлеченности
        if metrics['engagement'] < 0.4:
            recommendations.append('Добавить игровые элементы')
            recommendations.append('Использовать более интерактивный контент')
        
        # Рекомендации на основе фрустрации
        if metrics['frustration']:
            recommendations.append('Предоставить дополнительные подсказки')
            recommendations.append('Упростить текущие задания')
            recommendations.append('Сделать перерыв для восстановления')
        
        # Рекомендации на основе точности
        if metrics['accuracy'] < 0.5:
            recommendations.append('Пересмотреть стратегию обучения')
            recommendations.append('Добавить больше практических упражнений')
        
        return recommendations
    
    def get_user_analytics(self, user_id: str, days: int = 7) -> List[AnalyticsData]:
        """Получение аналитики пользователя за период"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            ad for ad in self.analytics_data 
            if ad.user_id == user_id and ad.timestamp.timestamp() > cutoff_date
        ]
    
    def get_analytics_summary(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение сводки аналитики"""
        user_analytics = self.get_user_analytics(user_id, days)
        
        if not user_analytics:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ метрик
        cognitive_loads = [ad.metrics['cognitive_load'] for ad in user_analytics]
        engagements = [ad.metrics['engagement'] for ad in user_analytics]
        accuracies = [ad.metrics['accuracy'] for ad in user_analytics]
        frustrations = [ad.metrics['frustration'] for ad in user_analytics]
        
        # Вычисляем средние значения
        avg_cognitive_load = sum(cognitive_loads) / len(cognitive_loads)
        avg_engagement = sum(engagements) / len(engagements)
        avg_accuracy = sum(accuracies) / len(accuracies)
        frustration_rate = sum(frustrations) / len(frustrations)
        
        # Анализ трендов
        cognitive_trend = self._calculate_trend(cognitive_loads)
        engagement_trend = self._calculate_trend(engagements)
        accuracy_trend = self._calculate_trend(accuracies)
        
        return {
            'total_sessions': len(user_analytics),
            'average_cognitive_load': avg_cognitive_load,
            'average_engagement': avg_engagement,
            'average_accuracy': avg_accuracy,
            'frustration_rate': frustration_rate,
            'trends': {
                'cognitive_load': cognitive_trend,
                'engagement': engagement_trend,
                'accuracy': accuracy_trend
            },
            'insights': self._get_summary_insights(avg_cognitive_load, avg_engagement, avg_accuracy, frustration_rate),
            'recommendations': self._get_summary_recommendations(avg_cognitive_load, avg_engagement, avg_accuracy, frustration_rate)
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
    
    def _get_summary_insights(self, cognitive_load: float, engagement: float, 
                            accuracy: float, frustration_rate: float) -> List[str]:
        """Получение сводных инсайтов"""
        insights = []
        
        if cognitive_load > 0.7:
            insights.append('Высокая средняя когнитивная нагрузка')
        elif cognitive_load < 0.3:
            insights.append('Низкая средняя когнитивная нагрузка')
        
        if engagement > 0.7:
            insights.append('Высокая средняя вовлеченность')
        elif engagement < 0.4:
            insights.append('Низкая средняя вовлеченность')
        
        if accuracy > 0.8:
            insights.append('Отличная средняя точность')
        elif accuracy < 0.5:
            insights.append('Низкая средняя точность')
        
        if frustration_rate > 0.3:
            insights.append('Частые случаи фрустрации')
        
        return insights
    
    def _get_summary_recommendations(self, cognitive_load: float, engagement: float,
                                   accuracy: float, frustration_rate: float) -> List[str]:
        """Получение сводных рекомендаций"""
        recommendations = []
        
        if cognitive_load > 0.7:
            recommendations.append('Рекомендуется снизить общую сложность обучения')
        elif cognitive_load < 0.3:
            recommendations.append('Можно увеличить сложность обучения')
        
        if engagement < 0.4:
            recommendations.append('Рекомендуется добавить больше интерактивных элементов')
        
        if accuracy < 0.5:
            recommendations.append('Рекомендуется пересмотреть стратегию обучения')
        
        if frustration_rate > 0.3:
            recommendations.append('Рекомендуется увеличить поддержку и поощрение')
        
        return recommendations
    
    def get_system_analytics(self) -> Dict[str, Any]:
        """Получение системной аналитики"""
        if not self.analytics_data:
            return {'message': 'Нет данных для анализа'}
        
        # Общая статистика
        total_sessions = len(self.analytics_data)
        unique_users = len(set(ad.user_id for ad in self.analytics_data))
        
        # Анализ за последние 24 часа
        recent_cutoff = datetime.now().timestamp() - 24 * 60 * 60
        recent_sessions = [ad for ad in self.analytics_data if ad.timestamp.timestamp() > recent_cutoff]
        
        # Анализ метрик
        all_cognitive_loads = [ad.metrics['cognitive_load'] for ad in self.analytics_data]
        all_engagements = [ad.metrics['engagement'] for ad in self.analytics_data]
        all_accuracies = [ad.metrics['accuracy'] for ad in self.analytics_data]
        all_frustrations = [ad.metrics['frustration'] for ad in self.analytics_data]
        
        return {
            'total_sessions': total_sessions,
            'unique_users': unique_users,
            'recent_sessions_24h': len(recent_sessions),
            'average_cognitive_load': sum(all_cognitive_loads) / len(all_cognitive_loads),
            'average_engagement': sum(all_engagements) / len(all_engagements),
            'average_accuracy': sum(all_accuracies) / len(all_accuracies),
            'frustration_rate': sum(all_frustrations) / len(all_frustrations),
            'system_health': 'healthy' if sum(all_accuracies) / len(all_accuracies) > 0.6 else 'needs_attention'
        }


