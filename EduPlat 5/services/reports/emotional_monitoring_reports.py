"""
EmotionalMonitoringReports - Система отчетов по эмоциональному мониторингу
"""

import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass

from ..integration.main_integration import MainIntegration, ComprehensiveAdaptation
from ..analytics.session_data_model import SessionDataModel
from ..emotional_monitoring.emotional_test import EmotionalStateTest


@dataclass
class ReportData:
    """Данные отчета"""
    user_id: str
    report_type: str
    period_days: int
    generated_at: datetime
    data: Dict[str, Any]
    insights: List[str]
    recommendations: List[str]


class EmotionalMonitoringReports:
    """Система отчетов по эмоциональному мониторингу"""
    
    def __init__(self):
        self.main_integration = MainIntegration()
        self.session_model = SessionDataModel()
        self.emotional_test = EmotionalStateTest()
        self.reports_db = "emotional_monitoring_reports.json"
        self.reports: List[ReportData] = []
        self._load_reports()
    
    def _load_reports(self):
        """Загрузка отчетов"""
        try:
            with open(self.reports_db, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.reports = [
                    ReportData(
                        user_id=rd['user_id'],
                        report_type=rd['report_type'],
                        period_days=rd['period_days'],
                        generated_at=datetime.fromisoformat(rd['generated_at']),
                        data=rd['data'],
                        insights=rd['insights'],
                        recommendations=rd['recommendations']
                    )
                    for rd in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.reports = []
    
    def _save_reports(self):
        """Сохранение отчетов"""
        data = []
        for rd in self.reports:
            data.append({
                'user_id': rd.user_id,
                'report_type': rd.report_type,
                'period_days': rd.period_days,
                'generated_at': rd.generated_at.isoformat(),
                'data': rd.data,
                'insights': rd.insights,
                'recommendations': rd.recommendations
            })
        
        with open(self.reports_db, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def generate_comprehensive_report(self, user_id: str, days: int = 7) -> ReportData:
        """Генерация комплексного отчета"""
        # Получаем данные
        adaptation_history = self.main_integration.get_user_adaptation_history(user_id, days)
        emotional_history = self.emotional_test.get_user_emotional_history(user_id, days)
        session_statistics = self.session_model.get_session_statistics(user_id)
        
        # Анализируем данные
        report_data = self._analyze_comprehensive_data(adaptation_history, emotional_history, session_statistics)
        
        # Генерируем инсайты
        insights = self._generate_insights(report_data)
        
        # Генерируем рекомендации
        recommendations = self._generate_recommendations(report_data, insights)
        
        # Создаем отчет
        report = ReportData(
            user_id=user_id,
            report_type='comprehensive',
            period_days=days,
            generated_at=datetime.now(),
            data=report_data,
            insights=insights,
            recommendations=recommendations
        )
        
        # Сохраняем отчет
        self.reports.append(report)
        self._save_reports()
        
        return report
    
    def generate_emotional_timeline_report(self, user_id: str, days: int = 7) -> ReportData:
        """Генерация отчета по эмоциональной временной линии"""
        emotional_history = self.emotional_test.get_user_emotional_history(user_id, days)
        
        # Анализируем эмоциональные тренды
        timeline_data = self._analyze_emotional_timeline(emotional_history)
        
        # Генерируем инсайты
        insights = self._generate_emotional_insights(timeline_data)
        
        # Генерируем рекомендации
        recommendations = self._generate_emotional_recommendations(timeline_data, insights)
        
        # Создаем отчет
        report = ReportData(
            user_id=user_id,
            report_type='emotional_timeline',
            period_days=days,
            generated_at=datetime.now(),
            data=timeline_data,
            insights=insights,
            recommendations=recommendations
        )
        
        # Сохраняем отчет
        self.reports.append(report)
        self._save_reports()
        
        return report
    
    def generate_adaptation_effectiveness_report(self, user_id: str, days: int = 7) -> ReportData:
        """Генерация отчета по эффективности адаптаций"""
        adaptation_history = self.main_integration.get_user_adaptation_history(user_id, days)
        
        # Анализируем эффективность адаптаций
        effectiveness_data = self._analyze_adaptation_effectiveness(adaptation_history)
        
        # Генерируем инсайты
        insights = self._generate_effectiveness_insights(effectiveness_data)
        
        # Генерируем рекомендации
        recommendations = self._generate_effectiveness_recommendations(effectiveness_data, insights)
        
        # Создаем отчет
        report = ReportData(
            user_id=user_id,
            report_type='adaptation_effectiveness',
            period_days=days,
            generated_at=datetime.now(),
            data=effectiveness_data,
            insights=insights,
            recommendations=recommendations
        )
        
        # Сохраняем отчет
        self.reports.append(report)
        self._save_reports()
        
        return report
    
    def generate_parent_recommendations_report(self, user_id: str, days: int = 7) -> ReportData:
        """Генерация отчета с рекомендациями для родителей"""
        adaptation_history = self.main_integration.get_user_adaptation_history(user_id, days)
        emotional_history = self.emotional_test.get_user_emotional_history(user_id, days)
        
        # Анализируем данные для родителей
        parent_data = self._analyze_parent_data(adaptation_history, emotional_history)
        
        # Генерируем рекомендации для родителей
        parent_recommendations = self._generate_parent_recommendations(parent_data)
        
        # Создаем отчет
        report = ReportData(
            user_id=user_id,
            report_type='parent_recommendations',
            period_days=days,
            generated_at=datetime.now(),
            data=parent_data,
            insights=[],
            recommendations=parent_recommendations
        )
        
        # Сохраняем отчет
        self.reports.append(report)
        self._save_reports()
        
        return report
    
    def _analyze_comprehensive_data(self, adaptation_history: List[ComprehensiveAdaptation],
                                  emotional_history: List, session_statistics: Dict[str, Any]) -> Dict[str, Any]:
        """Анализ комплексных данных"""
        if not adaptation_history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоциональных состояний
        emotional_states = [ca.emotional_state for ca in adaptation_history]
        state_distribution = {}
        for state in emotional_states:
            state_distribution[state] = state_distribution.get(state, 0) + 1
        
        # Анализ уровней производительности
        performance_levels = [ca.performance_level for ca in adaptation_history]
        level_distribution = {}
        for level in performance_levels:
            level_distribution[level] = level_distribution.get(level, 0) + 1
        
        # Анализ эффективности
        effectiveness_scores = [ca.effectiveness_score for ca in adaptation_history]
        avg_effectiveness = sum(effectiveness_scores) / len(effectiveness_scores)
        
        # Анализ когнитивной нагрузки
        cognitive_loads = [ca.cognitive_load for ca in adaptation_history]
        avg_cognitive_load = sum(cognitive_loads) / len(cognitive_loads)
        
        # Анализ вовлеченности
        engagements = [ca.engagement for ca in adaptation_history]
        avg_engagement = sum(engagements) / len(engagements)
        
        # Анализ фрустрации
        frustration_count = sum(1 for ca in adaptation_history if ca.frustration)
        frustration_rate = frustration_count / len(adaptation_history)
        
        return {
            'total_sessions': len(adaptation_history),
            'emotional_state_distribution': state_distribution,
            'performance_level_distribution': level_distribution,
            'average_effectiveness': avg_effectiveness,
            'average_cognitive_load': avg_cognitive_load,
            'average_engagement': avg_engagement,
            'frustration_rate': frustration_rate,
            'session_statistics': session_statistics
        }
    
    def _analyze_emotional_timeline(self, emotional_history: List) -> Dict[str, Any]:
        """Анализ эмоциональной временной линии"""
        if not emotional_history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Создаем временную линию
        timeline = []
        for result in emotional_history:
            timeline.append({
                'timestamp': result.timestamp,
                'emotional_score': result.self_report_score,
                'dimensions': result.dimensions,
                'follow_up_action': result.follow_up_action
            })
        
        # Анализируем тренды
        emotional_scores = [r.self_report_score for r in emotional_history]
        avg_emotional_score = sum(emotional_scores) / len(emotional_scores)
        
        # Анализируем измерения
        dimensions_analysis = {}
        for dimension in ['mood', 'anxiety', 'concentration', 'engagement', 'stress']:
            values = [r.dimensions.get(dimension, 0) for r in emotional_history]
            dimensions_analysis[dimension] = {
                'average': sum(values) / len(values),
                'min': min(values),
                'max': max(values),
                'trend': self._calculate_trend(values)
            }
        
        return {
            'timeline': timeline,
            'average_emotional_score': avg_emotional_score,
            'dimensions_analysis': dimensions_analysis,
            'total_tests': len(emotional_history)
        }
    
    def _analyze_adaptation_effectiveness(self, adaptation_history: List[ComprehensiveAdaptation]) -> Dict[str, Any]:
        """Анализ эффективности адаптаций"""
        if not adaptation_history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эффективности по компонентам
        avatar_effectiveness = []
        gamification_effectiveness = []
        lesson_effectiveness = []
        
        for adaptation in adaptation_history:
            # Анализируем эффективность аватара
            if 'avatar' in adaptation.adaptations:
                avatar_effectiveness.append(adaptation.effectiveness_score)
            
            # Анализируем эффективность геймификации
            if 'gamification' in adaptation.adaptations:
                gamification_effectiveness.append(adaptation.effectiveness_score)
            
            # Анализируем эффективность урока
            if 'lesson' in adaptation.adaptations:
                lesson_effectiveness.append(adaptation.effectiveness_score)
        
        # Вычисляем среднюю эффективность по компонентам
        avg_avatar_effectiveness = sum(avatar_effectiveness) / len(avatar_effectiveness) if avatar_effectiveness else 0
        avg_gamification_effectiveness = sum(gamification_effectiveness) / len(gamification_effectiveness) if gamification_effectiveness else 0
        avg_lesson_effectiveness = sum(lesson_effectiveness) / len(lesson_effectiveness) if lesson_effectiveness else 0
        
        # Анализ трендов эффективности
        effectiveness_trend = self._calculate_trend([ca.effectiveness_score for ca in adaptation_history])
        
        return {
            'total_adaptations': len(adaptation_history),
            'avatar_effectiveness': avg_avatar_effectiveness,
            'gamification_effectiveness': avg_gamification_effectiveness,
            'lesson_effectiveness': avg_lesson_effectiveness,
            'overall_effectiveness': sum(ca.effectiveness_score for ca in adaptation_history) / len(adaptation_history),
            'effectiveness_trend': effectiveness_trend
        }
    
    def _analyze_parent_data(self, adaptation_history: List[ComprehensiveAdaptation],
                           emotional_history: List) -> Dict[str, Any]:
        """Анализ данных для родителей"""
        if not adaptation_history and not emotional_history:
            return {'message': 'Недостаточно данных для анализа'}
        
        # Анализ эмоционального благополучия
        emotional_wellbeing = self._assess_emotional_wellbeing(emotional_history)
        
        # Анализ академического прогресса
        academic_progress = self._assess_academic_progress(adaptation_history)
        
        # Анализ проблемных областей
        problem_areas = self._identify_problem_areas(adaptation_history, emotional_history)
        
        # Анализ сильных сторон
        strengths = self._identify_strengths(adaptation_history, emotional_history)
        
        return {
            'emotional_wellbeing': emotional_wellbeing,
            'academic_progress': academic_progress,
            'problem_areas': problem_areas,
            'strengths': strengths,
            'recommendations_priority': self._prioritize_recommendations(problem_areas, strengths)
        }
    
    def _assess_emotional_wellbeing(self, emotional_history: List) -> Dict[str, Any]:
        """Оценка эмоционального благополучия"""
        if not emotional_history:
            return {'score': 0, 'level': 'unknown', 'trend': 'stable'}
        
        # Вычисляем средний эмоциональный балл
        emotional_scores = [r.self_report_score for r in emotional_history]
        avg_score = sum(emotional_scores) / len(emotional_scores)
        
        # Определяем уровень благополучия
        if avg_score >= 4:
            level = 'excellent'
        elif avg_score >= 3:
            level = 'good'
        elif avg_score >= 2:
            level = 'fair'
        else:
            level = 'poor'
        
        # Анализируем тренд
        trend = self._calculate_trend(emotional_scores)
        
        return {
            'score': avg_score,
            'level': level,
            'trend': trend
        }
    
    def _assess_academic_progress(self, adaptation_history: List[ComprehensiveAdaptation]) -> Dict[str, Any]:
        """Оценка академического прогресса"""
        if not adaptation_history:
            return {'score': 0, 'level': 'unknown', 'trend': 'stable'}
        
        # Анализируем эффективность обучения
        effectiveness_scores = [ca.effectiveness_score for ca in adaptation_history]
        avg_effectiveness = sum(effectiveness_scores) / len(effectiveness_scores)
        
        # Определяем уровень прогресса
        if avg_effectiveness >= 0.8:
            level = 'excellent'
        elif avg_effectiveness >= 0.6:
            level = 'good'
        elif avg_effectiveness >= 0.4:
            level = 'fair'
        else:
            level = 'poor'
        
        # Анализируем тренд
        trend = self._calculate_trend(effectiveness_scores)
        
        return {
            'score': avg_effectiveness,
            'level': level,
            'trend': trend
        }
    
    def _identify_problem_areas(self, adaptation_history: List[ComprehensiveAdaptation],
                              emotional_history: List) -> List[str]:
        """Идентификация проблемных областей"""
        problem_areas = []
        
        # Анализ эмоциональных проблем
        if emotional_history:
            low_mood_count = sum(1 for r in emotional_history if r.dimensions.get('mood', 0) <= 2)
            if low_mood_count > len(emotional_history) * 0.3:
                problem_areas.append('Низкое настроение')
            
            high_anxiety_count = sum(1 for r in emotional_history if r.dimensions.get('anxiety', 0) >= 4)
            if high_anxiety_count > len(emotional_history) * 0.3:
                problem_areas.append('Высокая тревожность')
            
            low_concentration_count = sum(1 for r in emotional_history if r.dimensions.get('concentration', 0) <= 2)
            if low_concentration_count > len(emotional_history) * 0.3:
                problem_areas.append('Проблемы с концентрацией')
        
        # Анализ академических проблем
        if adaptation_history:
            high_frustration_count = sum(1 for ca in adaptation_history if ca.frustration)
            if high_frustration_count > len(adaptation_history) * 0.3:
                problem_areas.append('Частая фрустрация')
            
            low_effectiveness_count = sum(1 for ca in adaptation_history if ca.effectiveness_score < 0.4)
            if low_effectiveness_count > len(adaptation_history) * 0.3:
                problem_areas.append('Низкая эффективность обучения')
        
        return problem_areas
    
    def _identify_strengths(self, adaptation_history: List[ComprehensiveAdaptation],
                          emotional_history: List) -> List[str]:
        """Идентификация сильных сторон"""
        strengths = []
        
        # Анализ эмоциональных сильных сторон
        if emotional_history:
            high_mood_count = sum(1 for r in emotional_history if r.dimensions.get('mood', 0) >= 4)
            if high_mood_count > len(emotional_history) * 0.5:
                strengths.append('Стабильно хорошее настроение')
            
            high_engagement_count = sum(1 for r in emotional_history if r.dimensions.get('engagement', 0) >= 4)
            if high_engagement_count > len(emotional_history) * 0.5:
                strengths.append('Высокая вовлеченность')
        
        # Анализ академических сильных сторон
        if adaptation_history:
            high_effectiveness_count = sum(1 for ca in adaptation_history if ca.effectiveness_score >= 0.7)
            if high_effectiveness_count > len(adaptation_history) * 0.5:
                strengths.append('Высокая эффективность обучения')
            
            low_frustration_count = sum(1 for ca in adaptation_history if not ca.frustration)
            if low_frustration_count > len(adaptation_history) * 0.7:
                strengths.append('Устойчивость к фрустрации')
        
        return strengths
    
    def _prioritize_recommendations(self, problem_areas: List[str], strengths: List[str]) -> List[str]:
        """Приоритизация рекомендаций"""
        priorities = []
        
        # Высокий приоритет для критических проблем
        critical_problems = ['Низкое настроение', 'Высокая тревожность', 'Частая фрустрация']
        for problem in critical_problems:
            if problem in problem_areas:
                priorities.append(f'Высокий приоритет: {problem}')
        
        # Средний приоритет для других проблем
        other_problems = [p for p in problem_areas if p not in critical_problems]
        for problem in other_problems:
            priorities.append(f'Средний приоритет: {problem}')
        
        # Низкий приоритет для развития сильных сторон
        for strength in strengths:
            priorities.append(f'Развитие: {strength}')
        
        return priorities
    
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
    
    def _generate_insights(self, report_data: Dict[str, Any]) -> List[str]:
        """Генерация инсайтов"""
        insights = []
        
        if 'average_effectiveness' in report_data:
            effectiveness = report_data['average_effectiveness']
            if effectiveness >= 0.8:
                insights.append('Отличная эффективность обучения!')
            elif effectiveness >= 0.6:
                insights.append('Хорошая эффективность обучения')
            elif effectiveness >= 0.4:
                insights.append('Средняя эффективность обучения')
            else:
                insights.append('Низкая эффективность обучения - требуется внимание')
        
        if 'frustration_rate' in report_data:
            frustration_rate = report_data['frustration_rate']
            if frustration_rate > 0.5:
                insights.append('Высокий уровень фрустрации - требуется поддержка')
            elif frustration_rate > 0.3:
                insights.append('Умеренный уровень фрустрации')
            else:
                insights.append('Низкий уровень фрустрации - хороший знак')
        
        return insights
    
    def _generate_recommendations(self, report_data: Dict[str, Any], insights: List[str]) -> List[str]:
        """Генерация рекомендаций"""
        recommendations = []
        
        if 'average_effectiveness' in report_data:
            effectiveness = report_data['average_effectiveness']
            if effectiveness < 0.6:
                recommendations.append('Рекомендуется пересмотреть стратегию обучения')
                recommendations.append('Добавить больше поддерживающих элементов')
        
        if 'frustration_rate' in report_data:
            frustration_rate = report_data['frustration_rate']
            if frustration_rate > 0.3:
                recommendations.append('Увеличить частоту перерывов')
                recommendations.append('Упростить сложные задания')
        
        return recommendations
    
    def _generate_emotional_insights(self, timeline_data: Dict[str, Any]) -> List[str]:
        """Генерация эмоциональных инсайтов"""
        insights = []
        
        if 'average_emotional_score' in timeline_data:
            score = timeline_data['average_emotional_score']
            if score >= 4:
                insights.append('Отличное эмоциональное состояние!')
            elif score >= 3:
                insights.append('Хорошее эмоциональное состояние')
            elif score >= 2:
                insights.append('Среднее эмоциональное состояние')
            else:
                insights.append('Низкое эмоциональное состояние - требуется поддержка')
        
        return insights
    
    def _generate_emotional_recommendations(self, timeline_data: Dict[str, Any], insights: List[str]) -> List[str]:
        """Генерация эмоциональных рекомендаций"""
        recommendations = []
        
        if 'average_emotional_score' in timeline_data:
            score = timeline_data['average_emotional_score']
            if score < 3:
                recommendations.append('Рекомендуется увеличить эмоциональную поддержку')
                recommendations.append('Добавить больше мотивирующих элементов')
        
        return recommendations
    
    def _generate_effectiveness_insights(self, effectiveness_data: Dict[str, Any]) -> List[str]:
        """Генерация инсайтов по эффективности"""
        insights = []
        
        if 'overall_effectiveness' in effectiveness_data:
            effectiveness = effectiveness_data['overall_effectiveness']
            if effectiveness >= 0.8:
                insights.append('Отличная эффективность адаптаций!')
            elif effectiveness >= 0.6:
                insights.append('Хорошая эффективность адаптаций')
            else:
                insights.append('Низкая эффективность адаптаций - требуется оптимизация')
        
        return insights
    
    def _generate_effectiveness_recommendations(self, effectiveness_data: Dict[str, Any], insights: List[str]) -> List[str]:
        """Генерация рекомендаций по эффективности"""
        recommendations = []
        
        if 'overall_effectiveness' in effectiveness_data:
            effectiveness = effectiveness_data['overall_effectiveness']
            if effectiveness < 0.6:
                recommendations.append('Пересмотреть стратегию адаптации')
                recommendations.append('Оптимизировать параметры адаптации')
        
        return recommendations
    
    def _generate_parent_recommendations(self, parent_data: Dict[str, Any]) -> List[str]:
        """Генерация рекомендаций для родителей"""
        recommendations = []
        
        if 'emotional_wellbeing' in parent_data:
            wellbeing = parent_data['emotional_wellbeing']
            if wellbeing['level'] == 'poor':
                recommendations.append('Обратите внимание на эмоциональное состояние ребенка')
                recommendations.append('Рассмотрите возможность консультации с психологом')
            elif wellbeing['level'] == 'fair':
                recommendations.append('Поддерживайте ребенка в обучении')
                recommendations.append('Создайте комфортную среду для обучения')
        
        if 'academic_progress' in parent_data:
            progress = parent_data['academic_progress']
            if progress['level'] == 'poor':
                recommendations.append('Рассмотрите возможность дополнительной поддержки в обучении')
                recommendations.append('Обсудите с учителем стратегию обучения')
            elif progress['level'] == 'excellent':
                recommendations.append('Отличный прогресс! Продолжайте поддерживать ребенка')
        
        if 'problem_areas' in parent_data:
            problem_areas = parent_data['problem_areas']
            if problem_areas:
                recommendations.append(f'Обратите внимание на: {", ".join(problem_areas)}')
        
        if 'strengths' in parent_data:
            strengths = parent_data['strengths']
            if strengths:
                recommendations.append(f'Развивайте сильные стороны: {", ".join(strengths)}')
        
        return recommendations
    
    def get_user_reports(self, user_id: str, days: int = 30) -> List[ReportData]:
        """Получение отчетов пользователя"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            rd for rd in self.reports 
            if rd.user_id == user_id and rd.generated_at.timestamp() > cutoff_date
        ]
    
    def get_report_summary(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Получение сводки отчетов"""
        reports = self.get_user_reports(user_id, days)
        
        if not reports:
            return {'message': 'Нет отчетов за указанный период'}
        
        # Анализируем типы отчетов
        report_types = [rd.report_type for rd in reports]
        type_distribution = {}
        for rt in report_types:
            type_distribution[rt] = type_distribution.get(rt, 0) + 1
        
        # Анализируем последние инсайты
        recent_insights = []
        for report in reports[-3:]:  # Последние 3 отчета
            recent_insights.extend(report.insights)
        
        # Анализируем последние рекомендации
        recent_recommendations = []
        for report in reports[-3:]:  # Последние 3 отчета
            recent_recommendations.extend(report.recommendations)
        
        return {
            'total_reports': len(reports),
            'report_types': type_distribution,
            'recent_insights': recent_insights,
            'recent_recommendations': recent_recommendations,
            'last_report_date': max(rd.generated_at for rd in reports).isoformat() if reports else None
        }


