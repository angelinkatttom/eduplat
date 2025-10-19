"""
EmotionalMonitor - Монитор эмоционального состояния
Непрерывный мониторинг эмоционального состояния пользователей
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

from .emotional_test import EmotionalTestResult, EmotionalStateTest


@dataclass
class EmotionalState:
    """Состояние эмоционального мониторинга"""
    user_id: str
    timestamp: datetime
    emotional_score: float
    dimensions: Dict[str, float]
    state: str  # 'positive'|'neutral'|'negative'|'frustrated'
    risk_level: str  # 'low'|'medium'|'high'|'critical'
    interventions: List[str]


class EmotionalMonitor:
    """Монитор эмоционального состояния"""
    
    def __init__(self):
        self.emotional_test = EmotionalStateTest()
        self.monitoring_db = "emotional_monitoring.json"
        self.emotional_states: List[EmotionalState] = []
        self._load_emotional_states()
    
    def _load_emotional_states(self):
        """Загрузка состояний эмоционального мониторинга"""
        try:
            with open(self.monitoring_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.emotional_states = [
                    EmotionalState(
                        user_id=es['user_id'],
                        timestamp=datetime.fromisoformat(es['timestamp']),
                        emotional_score=es['emotional_score'],
                        dimensions=es['dimensions'],
                        state=es['state'],
                        risk_level=es['risk_level'],
                        interventions=es['interventions']
                    )
                    for es in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.emotional_states = []
    
    def _save_emotional_states(self):
        """Сохранение состояний эмоционального мониторинга"""
        data = []
        for es in self.emotional_states:
            data.append({
                'user_id': es.user_id,
                'timestamp': es.timestamp.isoformat(),
                'emotional_score': es.emotional_score,
                'dimensions': es.dimensions,
                'state': es.state,
                'risk_level': es.risk_level,
                'interventions': es.interventions
            })
        
        with open(self.monitoring_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def monitor_emotional_state(self, user_id: str, emotional_result: EmotionalTestResult) -> EmotionalState:
        """Мониторинг эмоционального состояния пользователя"""
        # Определяем эмоциональное состояние
        emotional_score = emotional_result.self_report_score / 5.0
        state = self._determine_emotional_state(emotional_result)
        risk_level = self._assess_risk_level(emotional_result)
        
        # Генерируем вмешательства
        interventions = self._generate_interventions(state, risk_level, emotional_result)
        
        # Создаем состояние
        emotional_state = EmotionalState(
            user_id=user_id,
            timestamp=datetime.now(),
            emotional_score=emotional_score,
            dimensions=emotional_result.dimensions,
            state=state,
            risk_level=risk_level,
            interventions=interventions
        )
        
        # Сохраняем состояние
        self.emotional_states.append(emotional_state)
        self._save_emotional_states()
        
        return emotional_state
    
    def _determine_emotional_state(self, emotional_result: EmotionalTestResult) -> str:
        """Определение эмоционального состояния"""
        mood = emotional_result.dimensions.get('mood', 3)
        anxiety = emotional_result.dimensions.get('anxiety', 3)
        stress = emotional_result.dimensions.get('stress', 3)
        engagement = emotional_result.dimensions.get('engagement', 3)
        
        # Критерии для определения состояния
        if mood <= 2 or anxiety >= 4 or stress >= 4:
            return 'frustrated'
        elif mood >= 4 and engagement >= 4 and anxiety <= 2:
            return 'positive'
        elif mood <= 3 or engagement <= 3 or anxiety >= 3:
            return 'negative'
        else:
            return 'neutral'
    
    def _assess_risk_level(self, emotional_result: EmotionalTestResult) -> str:
        """Оценка уровня риска"""
        mood = emotional_result.dimensions.get('mood', 3)
        anxiety = emotional_result.dimensions.get('anxiety', 3)
        stress = emotional_result.dimensions.get('stress', 3)
        concentration = emotional_result.dimensions.get('concentration', 3)
        
        # Критерии для определения уровня риска
        risk_factors = 0
        
        if mood <= 2:
            risk_factors += 2
        elif mood <= 3:
            risk_factors += 1
        
        if anxiety >= 4:
            risk_factors += 2
        elif anxiety >= 3:
            risk_factors += 1
        
        if stress >= 4:
            risk_factors += 2
        elif stress >= 3:
            risk_factors += 1
        
        if concentration <= 2:
            risk_factors += 1
        
        # Определяем уровень риска
        if risk_factors >= 5:
            return 'critical'
        elif risk_factors >= 3:
            return 'high'
        elif risk_factors >= 1:
            return 'medium'
        else:
            return 'low'
    
    def _generate_interventions(self, state: str, risk_level: str, 
                             emotional_result: EmotionalTestResult) -> List[str]:
        """Генерация вмешательств"""
        interventions = []
        
        # Вмешательства на основе состояния
        if state == 'frustrated':
            interventions.extend([
                'Предоставить эмоциональную поддержку',
                'Упростить текущие задания',
                'Предложить перерыв',
                'Использовать поощряющий тон'
            ])
        elif state == 'negative':
            interventions.extend([
                'Добавить мотивирующие элементы',
                'Показать прогресс и достижения',
                'Использовать ободряющие сообщения'
            ])
        elif state == 'positive':
            interventions.extend([
                'Поддерживать высокий уровень мотивации',
                'Предложить дополнительные вызовы',
                'Поощрить исследовательский подход'
            ])
        
        # Вмешательства на основе уровня риска
        if risk_level == 'critical':
            interventions.extend([
                'Немедленное вмешательство',
                'Связь с родителями/учителями',
                'Предложение профессиональной помощи'
            ])
        elif risk_level == 'high':
            interventions.extend([
                'Усиленная поддержка',
                'Частые проверки состояния',
                'Адаптация всех элементов обучения'
            ])
        elif risk_level == 'medium':
            interventions.extend([
                'Дополнительная поддержка',
                'Мониторинг прогресса',
                'Адаптация сложности'
            ])
        
        # Специфичные вмешательства на основе измерений
        if emotional_result.dimensions.get('anxiety', 0) >= 4:
            interventions.append('Техники релаксации и дыхания')
        
        if emotional_result.dimensions.get('concentration', 0) <= 2:
            interventions.append('Упражнения на концентрацию')
        
        if emotional_result.dimensions.get('engagement', 0) <= 2:
            interventions.append('Интерактивные элементы и геймификация')
        
        return interventions
    
    def get_emotional_timeline(self, user_id: str, days: int = 7) -> List[EmotionalState]:
        """Получение временной линии эмоционального состояния"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            es for es in self.emotional_states 
            if es.user_id == user_id and es.timestamp.timestamp() > cutoff_date
        ]
    
    def get_emotional_analytics(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение аналитики эмоционального состояния"""
        timeline = self.get_emotional_timeline(user_id, days)
        
        if not timeline:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ состояний
        states = [es.state for es in timeline]
        state_distribution = {}
        for state in states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней риска
        risk_levels = [es.risk_level for es in timeline]
        risk_distribution = {}
        for risk in risk_levels:
            risk_distribution[risk] = risk_distribution.get(risk, 0) + 1
        
        # Анализ эмоциональных баллов
        emotional_scores = [es.emotional_score for es in timeline]
        avg_emotional_score = sum(emotional_scores) / len(emotional_scores)
        
        # Анализ измерений
        dimensions_analysis = {}
        for dimension in ['mood', 'anxiety', 'concentration', 'engagement', 'stress']:
            values = [es.dimensions.get(dimension, 0) for es in timeline]
            dimensions_analysis[dimension] = {
                'average': sum(values) / len(values),
                'min': min(values),
                'max': max(values),
                'trend': self._calculate_trend(values)
            }
        
        # Анализ трендов
        emotional_trend = self._calculate_trend(emotional_scores)
        
        return {
            'total_observations': len(timeline),
            'state_distribution': state_distribution,
            'risk_distribution': risk_distribution,
            'average_emotional_score': avg_emotional_score,
            'dimensions_analysis': dimensions_analysis,
            'emotional_trend': emotional_trend,
            'insights': self._generate_emotional_insights(state_distribution, risk_distribution, avg_emotional_score),
            'recommendations': self._generate_emotional_recommendations(state_distribution, risk_distribution, avg_emotional_score)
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
    
    def _generate_emotional_insights(self, state_distribution: Dict[str, int],
                                  risk_distribution: Dict[str, int],
                                  avg_emotional_score: float) -> List[str]:
        """Генерация инсайтов об эмоциональном состоянии"""
        insights = []
        
        # Инсайты на основе состояний
        if state_distribution.get('frustrated', 0) > state_distribution.get('positive', 0):
            insights.append('Частые случаи фрустрации - требуется дополнительная поддержка')
        
        if state_distribution.get('positive', 0) > state_distribution.get('negative', 0):
            insights.append('Преобладают положительные эмоции - отличный знак!')
        
        # Инсайты на основе уровней риска
        if risk_distribution.get('critical', 0) > 0:
            insights.append('Обнаружены критические состояния - требуется немедленное вмешательство')
        
        if risk_distribution.get('high', 0) > risk_distribution.get('low', 0):
            insights.append('Высокий уровень риска - требуется усиленная поддержка')
        
        # Инсайты на основе эмоционального балла
        if avg_emotional_score >= 0.8:
            insights.append('Отличное эмоциональное состояние!')
        elif avg_emotional_score >= 0.6:
            insights.append('Хорошее эмоциональное состояние')
        elif avg_emotional_score >= 0.4:
            insights.append('Среднее эмоциональное состояние')
        else:
            insights.append('Низкое эмоциональное состояние - требуется внимание')
        
        return insights
    
    def _generate_emotional_recommendations(self, state_distribution: Dict[str, int],
                                         risk_distribution: Dict[str, int],
                                         avg_emotional_score: float) -> List[str]:
        """Генерация рекомендаций на основе эмоционального состояния"""
        recommendations = []
        
        # Рекомендации на основе состояний
        if state_distribution.get('frustrated', 0) > 0:
            recommendations.append('Увеличить эмоциональную поддержку')
            recommendations.append('Упростить сложные задания')
            recommendations.append('Предлагать больше перерывов')
        
        if state_distribution.get('negative', 0) > state_distribution.get('positive', 0):
            recommendations.append('Добавить мотивирующие элементы')
            recommendations.append('Показывать прогресс и достижения')
            recommendations.append('Использовать поощряющий тон')
        
        # Рекомендации на основе уровней риска
        if risk_distribution.get('critical', 0) > 0:
            recommendations.append('Немедленное вмешательство специалистов')
            recommendations.append('Связь с родителями/учителями')
        
        if risk_distribution.get('high', 0) > 0:
            recommendations.append('Усиленная поддержка и мониторинг')
            recommendations.append('Адаптация всех элементов обучения')
        
        # Рекомендации на основе эмоционального балла
        if avg_emotional_score < 0.5:
            recommendations.append('Пересмотреть стратегию эмоциональной поддержки')
            recommendations.append('Добавить элементы релаксации и медитации')
        
        return recommendations
    
    def get_system_emotional_health(self) -> Dict[str, Any]:
        """Получение системного здоровья эмоционального состояния"""
        if not self.emotional_states:
            return {'message': 'Нет данных для анализа'}
        
        # Общая статистика
        total_observations = len(self.emotional_states)
        unique_users = len(set(es.user_id for es in self.emotional_states))
        
        # Анализ за последние 24 часа
        recent_cutoff = datetime.now().timestamp() - 24 * 60 * 60
        recent_observations = [es for es in self.emotional_states if es.timestamp.timestamp() > recent_cutoff]
        
        # Анализ состояний
        all_states = [es.state for es in self.emotional_states]
        state_distribution = {}
        for state in all_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней риска
        all_risk_levels = [es.risk_level for es in self.emotional_states]
        risk_distribution = {}
        for risk in all_risk_levels:
            risk_distribution[risk] = risk_distribution.get(risk, 0) + 1
        
        # Анализ эмоциональных баллов
        all_emotional_scores = [es.emotional_score for es in self.emotional_states]
        avg_emotional_score = sum(all_emotional_scores) / len(all_emotional_scores)
        
        # Определение системного здоровья
        if risk_distribution.get('critical', 0) > 0:
            system_health = 'critical'
        elif risk_distribution.get('high', 0) > total_observations * 0.2:
            system_health = 'concerning'
        elif avg_emotional_score >= 0.7:
            system_health = 'excellent'
        elif avg_emotional_score >= 0.5:
            system_health = 'good'
        else:
            system_health = 'needs_attention'
        
        return {
            'total_observations': total_observations,
            'unique_users': unique_users,
            'recent_observations_24h': len(recent_observations),
            'state_distribution': state_distribution,
            'risk_distribution': risk_distribution,
            'average_emotional_score': avg_emotional_score,
            'system_health': system_health
        }


