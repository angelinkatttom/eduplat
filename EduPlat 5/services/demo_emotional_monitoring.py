#!/usr/bin/env python3
"""
Демонстрация системы эмоционального мониторинга и адаптивного обучения
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List

from .integration.main_integration import MainIntegration
from .reports.emotional_monitoring_reports import EmotionalMonitoringReports
from .config.emotional_monitoring_config import get_config, get_age_group_config


class EmotionalMonitoringDemo:
    """Демонстрация системы эмоционального мониторинга"""
    
    def __init__(self):
        self.main_integration = MainIntegration()
        self.reports = EmotionalMonitoringReports()
        self.config = get_config()
        
        # Демонстрационные данные
        self.demo_users = self._create_demo_users()
        self.demo_sessions = self._create_demo_sessions()
    
    def _create_demo_users(self) -> List[Dict[str, Any]]:
        """Создание демонстрационных пользователей"""
        return [
            {
                'user_id': 'demo_user_1',
                'name': 'Анна',
                'age': 10,
                'grade': 5,
                'learning_style': 'visual',
                'vark_style': 'visual',
                'self_efficacy': 'medium'
            },
            {
                'user_id': 'demo_user_2',
                'name': 'Максим',
                'age': 12,
                'grade': 6,
                'learning_style': 'kinesthetic',
                'vark_style': 'kinesthetic',
                'self_efficacy': 'high'
            },
            {
                'user_id': 'demo_user_3',
                'name': 'София',
                'age': 9,
                'grade': 4,
                'learning_style': 'auditory',
                'vark_style': 'auditory',
                'self_efficacy': 'low'
            }
        ]
    
    def _create_demo_sessions(self) -> List[Dict[str, Any]]:
        """Создание демонстрационных сессий"""
        sessions = []
        
        # Сессия для Анны (хорошая производительность)
        sessions.append({
            'user_id': 'demo_user_1',
            'session_id': 'session_anna_1',
            'lesson_id': 'lesson_8',
            'avatar_id': 'herodotus',
            'behavioral': {
                'response_time': 2000,
                'task_completion_time': 30000,
                'pause_count': 1,
                'average_pause_duration': 3000,
                'interaction_speed': 15,
                'interaction_depth': 2.5,
                'hint_usage_count': 0,
                'retry_count': 0,
                'action_diversity': 0.8
            },
            'performance': {
                'accuracy_rate': 0.9,
                'first_attempt_success': True,
                'error_pattern': 'random',
                'correct_answers': 9,
                'total_questions': 10
            },
            'emotional': {
                'self_report_score': 4,
                'follow_up_action': None,
                'mood': 4,
                'anxiety': 2,
                'concentration': 4,
                'engagement': 4,
                'stress': 2
            },
            'context': {
                'task_type': 'lesson',
                'difficulty': 0.6,
                'subject': 'history',
                'format': 'interactive'
            }
        })
        
        # Сессия для Максима (средняя производительность)
        sessions.append({
            'user_id': 'demo_user_2',
            'session_id': 'session_maxim_1',
            'lesson_id': 'lesson_9',
            'avatar_id': 'pharaoh',
            'behavioral': {
                'response_time': 4000,
                'task_completion_time': 45000,
                'pause_count': 3,
                'average_pause_duration': 5000,
                'interaction_speed': 10,
                'interaction_depth': 2.0,
                'hint_usage_count': 2,
                'retry_count': 1,
                'action_diversity': 0.6
            },
            'performance': {
                'accuracy_rate': 0.7,
                'first_attempt_success': False,
                'error_pattern': 'systematic',
                'correct_answers': 7,
                'total_questions': 10
            },
            'emotional': {
                'self_report_score': 3,
                'follow_up_action': 'hint',
                'mood': 3,
                'anxiety': 3,
                'concentration': 3,
                'engagement': 3,
                'stress': 3
            },
            'context': {
                'task_type': 'lesson',
                'difficulty': 0.7,
                'subject': 'history',
                'format': 'interactive'
            }
        })
        
        # Сессия для Софии (проблемы с обучением)
        sessions.append({
            'user_id': 'demo_user_3',
            'session_id': 'session_sofia_1',
            'lesson_id': 'lesson_10',
            'avatar_id': 'ramses',
            'behavioral': {
                'response_time': 8000,
                'task_completion_time': 60000,
                'pause_count': 5,
                'average_pause_duration': 8000,
                'interaction_speed': 5,
                'interaction_depth': 1.5,
                'hint_usage_count': 4,
                'retry_count': 3,
                'action_diversity': 0.4
            },
            'performance': {
                'accuracy_rate': 0.4,
                'first_attempt_success': False,
                'error_pattern': 'systematic',
                'correct_answers': 4,
                'total_questions': 10
            },
            'emotional': {
                'self_report_score': 2,
                'follow_up_action': 'break',
                'mood': 2,
                'anxiety': 4,
                'concentration': 2,
                'engagement': 2,
                'stress': 4
            },
            'context': {
                'task_type': 'lesson',
                'difficulty': 0.8,
                'subject': 'history',
                'format': 'interactive'
            }
        })
        
        return sessions
    
    def run_demo(self):
        """Запуск демонстрации системы"""
        print("🧠 ДЕМОНСТРАЦИЯ СИСТЕМЫ ЭМОЦИОНАЛЬНОГО МОНИТОРИНГА")
        print("=" * 60)
        print()
        
        # 1. Демонстрация конфигурации
        self._demo_configuration()
        
        # 2. Демонстрация эмоционального тестирования
        self._demo_emotional_testing()
        
        # 3. Демонстрация адаптации
        self._demo_adaptation()
        
        # 4. Демонстрация отчетов
        self._demo_reports()
        
        # 5. Демонстрация интеграции
        self._demo_integration()
        
        print("\n🎉 ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
        print("Система эмоционального мониторинга готова к использованию!")
    
    def _demo_configuration(self):
        """Демонстрация конфигурации"""
        print("⚙️ КОНФИГУРАЦИЯ СИСТЕМЫ")
        print("-" * 30)
        print(f"Частота тестов: каждый {self.config.test_frequency} урок")
        print(f"Порог адаптации: {self.config.adaptation_threshold}")
        print(f"Максимум адаптаций за сессию: {self.config.max_adaptations_per_session}")
        print(f"Вес когнитивной нагрузки: {self.config.cognitive_load_weights}")
        print(f"Пороги вовлеченности: {self.config.engagement_thresholds}")
        print()
    
    def _demo_emotional_testing(self):
        """Демонстрация эмоционального тестирования"""
        print("😊 ЭМОЦИОНАЛЬНОЕ ТЕСТИРОВАНИЕ")
        print("-" * 35)
        
        for user in self.demo_users:
            print(f"\n👤 Пользователь: {user['name']} (возраст: {user['age']})")
            
            # Получаем конфигурацию для возрастной группы
            age_config = get_age_group_config(user['age'])
            print(f"   Конфигурация для возраста: {age_config}")
            
            # Симулируем эмоциональный тест
            emotional_result = self._simulate_emotional_test(user)
            print(f"   Эмоциональный балл: {emotional_result['self_report_score']}/5")
            print(f"   Измерения: {emotional_result['dimensions']}")
            if emotional_result['follow_up_action']:
                print(f"   Рекомендуемое действие: {emotional_result['follow_up_action']}")
    
    def _simulate_emotional_test(self, user: Dict[str, Any]) -> Dict[str, Any]:
        """Симуляция эмоционального теста"""
        # Симулируем результаты на основе профиля пользователя
        if user['self_efficacy'] == 'high':
            base_score = 4
        elif user['self_efficacy'] == 'medium':
            base_score = 3
        else:
            base_score = 2
        
        # Добавляем случайные вариации
        import random
        score = max(1, min(5, base_score + random.randint(-1, 1)))
        
        dimensions = {
            'mood': max(1, min(5, score + random.randint(-1, 1))),
            'anxiety': max(1, min(5, 6 - score + random.randint(-1, 1))),
            'concentration': max(1, min(5, score + random.randint(-1, 1))),
            'engagement': max(1, min(5, score + random.randint(-1, 1))),
            'stress': max(1, min(5, 6 - score + random.randint(-1, 1)))
        }
        
        follow_up_action = None
        if score <= 2:
            follow_up_action = 'break'
        elif dimensions['anxiety'] >= 4:
            follow_up_action = 'simplify'
        elif dimensions['concentration'] <= 2:
            follow_up_action = 'hint'
        
        return {
            'self_report_score': score,
            'dimensions': dimensions,
            'follow_up_action': follow_up_action
        }
    
    def _demo_adaptation(self):
        """Демонстрация адаптации"""
        print("\n🔄 АДАПТАЦИЯ СИСТЕМЫ")
        print("-" * 25)
        
        for session in self.demo_sessions:
            print(f"\n📚 Сессия: {session['lesson_id']} для пользователя {session['user_id']}")
            
            # Симулируем адаптацию
            adaptation_result = self._simulate_adaptation(session)
            
            print(f"   Эмоциональное состояние: {adaptation_result['emotional_state']}")
            print(f"   Уровень производительности: {adaptation_result['performance_level']}")
            print(f"   Когнитивная нагрузка: {adaptation_result['cognitive_load']:.2f}")
            print(f"   Вовлеченность: {adaptation_result['engagement']:.2f}")
            print(f"   Фрустрация: {'Да' if adaptation_result['frustration'] else 'Нет'}")
            print(f"   Эффективность: {adaptation_result['effectiveness_score']:.2f}")
            
            # Показываем адаптации
            adaptations = adaptation_result['adaptations']
            print(f"   Адаптации аватара: {len(adaptations['avatar'])} параметров")
            print(f"   Адаптации геймификации: {len(adaptations['gamification'])} параметров")
            print(f"   Адаптации урока: {len(adaptations['lesson'])} параметров")
    
    def _simulate_adaptation(self, session: Dict[str, Any]) -> Dict[str, Any]:
        """Симуляция адаптации"""
        # Определяем эмоциональное состояние
        emotional_score = session['emotional']['self_report_score']
        if emotional_score <= 2:
            emotional_state = 'frustrated'
        elif emotional_score >= 4:
            emotional_state = 'positive'
        elif emotional_score == 3:
            emotional_state = 'neutral'
        else:
            emotional_state = 'negative'
        
        # Определяем уровень производительности
        accuracy = session['performance']['accuracy_rate']
        if accuracy >= 0.9:
            performance_level = 'excellent'
        elif accuracy >= 0.7:
            performance_level = 'high'
        elif accuracy >= 0.5:
            performance_level = 'medium'
        else:
            performance_level = 'low'
        
        # Вычисляем когнитивную нагрузку
        cognitive_load = min(1.0, (session['behavioral']['response_time'] / 5000) + 
                           (session['behavioral']['hint_usage_count'] / 5) + 
                           ((1 - accuracy) * 2))
        
        # Вычисляем вовлеченность
        engagement = min(1.0, (emotional_score / 5) + (session['behavioral']['interaction_depth'] / 3) / 2)
        
        # Определяем фрустрацию
        retry_count = session['performance'].get('retry_count', 0)
        hint_usage = session['behavioral'].get('hint_usage_count', 0)
        frustration = (retry_count >= 3 or hint_usage >= 3 or emotional_score <= 2)
        
        # Вычисляем эффективность
        effectiveness_score = accuracy * engagement * (1 - cognitive_load * 0.5)
        
        return {
            'emotional_state': emotional_state,
            'performance_level': performance_level,
            'cognitive_load': cognitive_load,
            'engagement': engagement,
            'frustration': frustration,
            'effectiveness_score': effectiveness_score,
            'adaptations': {
                'avatar': {'voice_style': 'adaptive', 'gestures': 'adaptive'},
                'gamification': {'points_multiplier': 1.2, 'badges': 'adaptive'},
                'lesson': {'difficulty': 0.6, 'pace': 'adaptive'}
            }
        }
    
    def _demo_reports(self):
        """Демонстрация отчетов"""
        print("\n📊 СИСТЕМА ОТЧЕТОВ")
        print("-" * 20)
        
        for user in self.demo_users:
            print(f"\n👤 Отчет для пользователя: {user['name']}")
            
            # Симулируем генерацию отчета
            report_data = self._simulate_report_generation(user)
            
            print(f"   Тип отчета: {report_data['report_type']}")
            print(f"   Период: {report_data['period_days']} дней")
            print(f"   Инсайты: {len(report_data['insights'])}")
            print(f"   Рекомендации: {len(report_data['recommendations'])}")
            
            # Показываем примеры инсайтов и рекомендаций
            if report_data['insights']:
                print(f"   Пример инсайта: {report_data['insights'][0]}")
            if report_data['recommendations']:
                print(f"   Пример рекомендации: {report_data['recommendations'][0]}")
    
    def _simulate_report_generation(self, user: Dict[str, Any]) -> Dict[str, Any]:
        """Симуляция генерации отчета"""
        # Симулируем данные отчета
        insights = []
        recommendations = []
        
        if user['self_efficacy'] == 'high':
            insights.append('Отличная эффективность обучения!')
            recommendations.append('Продолжайте поддерживать высокий уровень')
        elif user['self_efficacy'] == 'medium':
            insights.append('Хорошая эффективность обучения')
            recommendations.append('Рассмотрите возможность дополнительных вызовов')
        else:
            insights.append('Низкая эффективность обучения - требуется внимание')
            recommendations.append('Рекомендуется дополнительная поддержка')
        
        return {
            'report_type': 'comprehensive',
            'period_days': 7,
            'insights': insights,
            'recommendations': recommendations
        }
    
    def _demo_integration(self):
        """Демонстрация интеграции"""
        print("\n🔗 ИНТЕГРАЦИЯ С КОМПОНЕНТАМИ")
        print("-" * 35)
        
        print("✅ Интеграция с цифровыми аватарами:")
        print("   • Адаптация голоса и жестов")
        print("   • Изменение стиля преподавания")
        print("   • Эмоциональная поддержка")
        
        print("\n✅ Интеграция с геймификацией:")
        print("   • Адаптация системы очков")
        print("   • Изменение сложности значков")
        print("   • Настройка вызовов")
        
        print("\n✅ Интеграция с уроками:")
        print("   • Адаптация содержания")
        print("   • Изменение темпа обучения")
        print("   • Настройка сложности")
        
        print("\n✅ Интеграция с аналитикой:")
        print("   • Сбор метрик в реальном времени")
        print("   • Генерация отчетов")
        print("   • Рекомендации для родителей")


def main():
    """Главная функция демонстрации"""
    print("🚀 Запуск демонстрации системы эмоционального мониторинга...")
    print()
    
    demo = EmotionalMonitoringDemo()
    demo.run_demo()
    
    print("\n📋 СЛЕДУЮЩИЕ ШАГИ:")
    print("1. Интегрировать с существующими уроками в data.py")
    print("2. Добавить маршруты в routes.py")
    print("3. Обновить шаблоны уроков")
    print("4. Протестировать на реальных данных")
    print("5. Настроить мониторинг и алерты")


if __name__ == "__main__":
    main()
