"""
LessonRoutesIntegration - Интеграция с маршрутами уроков
Добавляет эмоциональный мониторинг к существующим урокам
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional
from flask import request, session, redirect, url_for, render_template, jsonify

from ..integration.main_integration import MainIntegration
from ..emotional_monitoring.emotional_test import EmotionalStateTest
from ..analytics.session_data_model import SessionData, BehavioralMetrics, PerformanceMetrics, EmotionalMetrics, ContextMetrics


class LessonRoutesIntegration:
    """Интеграция эмоционального мониторинга с маршрутами уроков"""
    
    def __init__(self, app=None):
        self.app = app
        self.main_integration = MainIntegration()
        self.emotional_test = EmotionalStateTest()
        
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Инициализация с Flask приложением"""
        self.app = app
        self._register_routes()
    
    def _register_routes(self):
        """Регистрация маршрутов"""
        
        @self.app.route('/emotional-test/<lesson_id>')
        def emotional_test_page(lesson_id):
            """Страница эмоционального теста перед уроком"""
            # Получаем вопросы теста
            test_questions = self.emotional_test.get_test_questions()
            
            return render_template('emotional_test.html', 
                                 lesson_id=lesson_id,
                                 questions=test_questions)
        
        @self.app.route('/submit-emotional-test/<lesson_id>', methods=['POST'])
        def submit_emotional_test(lesson_id):
            """Отправка результатов эмоционального теста"""
            try:
                # Получаем данные из формы
                answers = {}
                for question in self.emotional_test.get_test_questions():
                    question_id = question['id']
                    answer_value = request.form.get(f'question_{question_id}')
                    if answer_value:
                        answers[question_id] = int(answer_value)
                
                # Получаем ID пользователя и сессии
                user_id = session.get('user_id', 'default_user')
                session_id = f"session_{user_id}_{int(time.time())}"
                
                # Отправляем тест
                test_result = self.emotional_test.submit_test(user_id, session_id, answers)
                
                # Сохраняем результат в сессии
                session['emotional_test_result'] = {
                    'self_report_score': test_result.self_report_score,
                    'dimensions': test_result.dimensions,
                    'follow_up_action': test_result.follow_up_action
                }
                session['current_session_id'] = session_id
                
                # Перенаправляем на урок с адаптацией
                return redirect(url_for('lesson_with_adaptation', lesson_id=lesson_id))
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/lesson/<lesson_id>/adaptive')
        def lesson_with_adaptation(lesson_id):
            """Урок с адаптацией на основе эмоционального состояния"""
            try:
                # Получаем данные пользователя
                user_id = session.get('user_id', 'default_user')
                session_id = session.get('current_session_id', f"session_{user_id}_{int(time.time())}")
                
                # Получаем результат эмоционального теста
                emotional_result_data = session.get('emotional_test_result')
                if not emotional_result_data:
                    return redirect(url_for('emotional_test_page', lesson_id=lesson_id))
                
                # Создаем объект результата теста
                from ..emotional_monitoring.emotional_test import EmotionalTestResult
                emotional_result = EmotionalTestResult(
                    user_id=user_id,
                    session_id=session_id,
                    timestamp=datetime.now(),
                    self_report_score=emotional_result_data['self_report_score'],
                    dimensions=emotional_result_data['dimensions'],
                    follow_up_action=emotional_result_data.get('follow_up_action'),
                    test_duration=30.0
                )
                
                # Получаем данные урока
                lesson_data = self._get_lesson_data(lesson_id)
                if not lesson_data:
                    return jsonify({'error': 'Урок не найден'}), 404
                
                # Создаем данные сессии
                session_data = self._create_session_data(user_id, session_id, lesson_data, emotional_result)
                
                # Получаем профиль пользователя
                user_profile = self._get_user_profile(user_id)
                
                # Получаем ID аватара
                avatar_id = session.get('selected_avatar', 'herodotus')
                
                # Обрабатываем комплексную адаптацию
                adaptation_result = self.main_integration.process_comprehensive_adaptation(
                    user_id, session_id, lesson_id, avatar_id, session_data, user_profile
                )
                
                # Сохраняем адаптацию в сессии
                session['current_adaptation'] = adaptation_result
                
                # Рендерим урок с адаптацией
                return render_template('adaptive_lesson.html',
                                     lesson=lesson_data,
                                     adaptation=adaptation_result,
                                     emotional_state=adaptation_result['comprehensive_adaptation'].emotional_state)
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/lesson/<lesson_id>/complete', methods=['POST'])
        def complete_lesson(lesson_id):
            """Завершение урока с сохранением данных"""
            try:
                # Получаем данные из формы
                lesson_data = request.get_json()
                
                # Получаем данные пользователя
                user_id = session.get('user_id', 'default_user')
                session_id = session.get('current_session_id')
                
                if not session_id:
                    return jsonify({'error': 'Сессия не найдена'}), 400
                
                # Создаем финальные данные сессии
                final_session_data = self._create_final_session_data(
                    user_id, session_id, lesson_id, lesson_data
                )
                
                # Сохраняем данные сессии
                from ..analytics.session_data_model import SessionDataModel
                session_model = SessionDataModel()
                session_model.add_session(final_session_data)
                
                # Генерируем отчет
                from ..reports.emotional_monitoring_reports import EmotionalMonitoringReports
                reports = EmotionalMonitoringReports()
                report = reports.generate_comprehensive_report(user_id, 7)
                
                # Очищаем сессию
                session.pop('emotional_test_result', None)
                session.pop('current_session_id', None)
                session.pop('current_adaptation', None)
                
                return jsonify({
                    'success': True,
                    'message': 'Урок завершен успешно',
                    'report_id': report.user_id,
                    'effectiveness_score': adaptation_result['comprehensive_adaptation'].effectiveness_score
                })
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/reports/<user_id>')
        def user_reports(user_id):
            """Страница отчетов пользователя"""
            try:
                from ..reports.emotional_monitoring_reports import EmotionalMonitoringReports
                reports = EmotionalMonitoringReports()
                
                # Получаем отчеты пользователя
                user_reports = reports.get_user_reports(user_id, 30)
                
                # Получаем сводку
                summary = reports.get_report_summary(user_id, 7)
                
                return render_template('user_reports.html',
                                     user_id=user_id,
                                     reports=user_reports,
                                     summary=summary)
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
    
    def _get_lesson_data(self, lesson_id: str) -> Optional[Dict[str, Any]]:
        """Получение данных урока"""
        # Здесь должна быть интеграция с существующей системой уроков
        # Пока возвращаем мок-данные
        return {
            'id': lesson_id,
            'title': f'Урок {lesson_id}',
            'content': 'Содержание урока...',
            'difficulty': 0.6,
            'subject': 'history',
            'format': 'interactive'
        }
    
    def _create_session_data(self, user_id: str, session_id: str, lesson_data: Dict[str, Any], 
                           emotional_result) -> SessionData:
        """Создание данных сессии"""
        # Создаем поведенческие метрики
        behavioral = BehavioralMetrics(
            response_time=2000.0,
            task_completion_time=30000.0,
            pause_count=1,
            average_pause_duration=3000.0,
            interaction_speed=15.0,
            interaction_depth=2.5,
            hint_usage_count=0,
            retry_count=0,
            action_diversity=0.8
        )
        
        # Создаем метрики производительности
        performance = PerformanceMetrics(
            accuracy_rate=0.8,
            first_attempt_success=True,
            error_pattern='random',
            correct_answers=8,
            total_questions=10
        )
        
        # Создаем эмоциональные метрики
        emotional = EmotionalMetrics(
            self_report_score=emotional_result.self_report_score,
            follow_up_action=emotional_result.follow_up_action,
            mood=emotional_result.dimensions.get('mood', 3),
            anxiety=emotional_result.dimensions.get('anxiety', 3),
            concentration=emotional_result.dimensions.get('concentration', 3),
            engagement=emotional_result.dimensions.get('engagement', 3),
            stress=emotional_result.dimensions.get('stress', 3)
        )
        
        # Создаем контекстные метрики
        context = ContextMetrics(
            task_type=lesson_data.get('type', 'lesson'),
            difficulty=lesson_data.get('difficulty', 0.6),
            subject=lesson_data.get('subject', 'history'),
            format=lesson_data.get('format', 'interactive')
        )
        
        return SessionData(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            behavioral=behavioral,
            performance=performance,
            emotional=emotional,
            context=context
        )
    
    def _create_final_session_data(self, user_id: str, session_id: str, lesson_id: str, 
                                 lesson_data: Dict[str, Any]) -> SessionData:
        """Создание финальных данных сессии"""
        # Получаем данные из формы
        accuracy = lesson_data.get('accuracy', 0.8)
        retry_count = lesson_data.get('retry_count', 0)
        hint_usage = lesson_data.get('hint_usage', 0)
        response_time = lesson_data.get('response_time', 2000)
        completion_time = lesson_data.get('completion_time', 30000)
        
        # Создаем поведенческие метрики
        behavioral = BehavioralMetrics(
            response_time=float(response_time),
            task_completion_time=float(completion_time),
            pause_count=lesson_data.get('pause_count', 1),
            average_pause_duration=lesson_data.get('average_pause_duration', 3000),
            interaction_speed=lesson_data.get('interaction_speed', 15),
            interaction_depth=lesson_data.get('interaction_depth', 2.5),
            hint_usage_count=int(hint_usage),
            retry_count=int(retry_count),
            action_diversity=lesson_data.get('action_diversity', 0.8)
        )
        
        # Создаем метрики производительности
        performance = PerformanceMetrics(
            accuracy_rate=float(accuracy),
            first_attempt_success=retry_count == 0,
            error_pattern='systematic' if retry_count > 2 else 'random',
            correct_answers=int(accuracy * 10),
            total_questions=10
        )
        
        # Получаем эмоциональные данные из сессии
        emotional_data = session.get('emotional_test_result', {})
        emotional = EmotionalMetrics(
            self_report_score=emotional_data.get('self_report_score', 3),
            follow_up_action=emotional_data.get('follow_up_action'),
            mood=emotional_data.get('dimensions', {}).get('mood', 3),
            anxiety=emotional_data.get('dimensions', {}).get('anxiety', 3),
            concentration=emotional_data.get('dimensions', {}).get('concentration', 3),
            engagement=emotional_data.get('dimensions', {}).get('engagement', 3),
            stress=emotional_data.get('dimensions', {}).get('stress', 3)
        )
        
        # Создаем контекстные метрики
        context = ContextMetrics(
            task_type='lesson',
            difficulty=lesson_data.get('difficulty', 0.6),
            subject='history',
            format='interactive'
        )
        
        return SessionData(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            behavioral=behavioral,
            performance=performance,
            emotional=emotional,
            context=context
        )
    
    def _get_user_profile(self, user_id: str) -> Dict[str, Any]:
        """Получение профиля пользователя"""
        # Здесь должна быть интеграция с существующей системой пользователей
        # Пока возвращаем мок-данные
        return {
            'age': 10,
            'grade': 5,
            'learning_style': 'visual',
            'vark_style': 'visual',
            'self_efficacy': 'medium'
        }
    
    def add_emotional_monitoring_to_existing_lesson(self, lesson_id: str, lesson_data: Dict[str, Any]) -> Dict[str, Any]:
        """Добавление эмоционального мониторинга к существующему уроку"""
        # Добавляем поля для эмоционального мониторинга
        enhanced_lesson = lesson_data.copy()
        enhanced_lesson.update({
            'emotional_monitoring_enabled': True,
            'pre_lesson_test_required': True,
            'adaptation_enabled': True,
            'post_lesson_feedback_required': True,
            'monitoring_endpoints': {
                'emotional_test': f'/emotional-test/{lesson_id}',
                'adaptive_lesson': f'/lesson/{lesson_id}/adaptive',
                'complete_lesson': f'/lesson/{lesson_id}/complete'
            }
        })
        
        return enhanced_lesson
    
    def get_lesson_adaptation_data(self, lesson_id: str, user_id: str) -> Dict[str, Any]:
        """Получение данных адаптации для урока"""
        try:
            # Получаем историю адаптаций
            adaptation_history = self.main_integration.get_user_adaptation_history(user_id, 7)
            
            # Фильтруем по уроку
            lesson_adaptations = [ca for ca in adaptation_history if ca.lesson_id == lesson_id]
            
            if not lesson_adaptations:
                return {'message': 'Нет данных адаптации для этого урока'}
            
            # Анализируем адаптации
            latest_adaptation = lesson_adaptations[-1]
            
            return {
                'lesson_id': lesson_id,
                'user_id': user_id,
                'latest_adaptation': {
                    'emotional_state': latest_adaptation.emotional_state,
                    'performance_level': latest_adaptation.performance_level,
                    'effectiveness_score': latest_adaptation.effectiveness_score,
                    'adaptations': latest_adaptation.adaptations
                },
                'adaptation_history': len(lesson_adaptations),
                'recommendations': latest_adaptation.recommendations
            }
            
        except Exception as e:
            return {'error': str(e)}


