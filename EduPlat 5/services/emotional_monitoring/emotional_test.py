"""
EmotionalStateTest - Микротест эмоционального состояния
5-вопросный тест перед каждым уроком
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass


@dataclass
class EmotionalTestResult:
    """Результат микротеста эмоционального состояния"""
    user_id: str
    session_id: str
    timestamp: datetime
    self_report_score: int  # 1–5
    dimensions: Dict[str, float]  # mood, anxiety, concentration, engagement, stress
    follow_up_action: Optional[str]  # 'break'|'simplify'|'hint'|'chat'
    test_duration: float  # секунды


class EmotionalStateTest:
    """Микротест эмоционального состояния"""
    
    def __init__(self):
        self.test_questions = self._initialize_test_questions()
        self.db_file = "emotional_tests_db.json"
        self.test_results: List[EmotionalTestResult] = []
        self._load_data()
    
    def _initialize_test_questions(self) -> List[Dict[str, Any]]:
        """Инициализация вопросов теста"""
        return [
            {
                "id": "mood",
                "question": "Как ты себя чувствуешь прямо сейчас?",
                "options": [
                    {"text": "😢 Очень плохо", "value": 1},
                    {"text": "😔 Плохо", "value": 2},
                    {"text": "😐 Нормально", "value": 3},
                    {"text": "😊 Хорошо", "value": 4},
                    {"text": "😄 Отлично!", "value": 5}
                ]
            },
            {
                "id": "anxiety",
                "question": "Насколько ты волнуешься перед этим уроком?",
                "options": [
                    {"text": "😰 Очень сильно", "value": 5},
                    {"text": "😟 Сильно", "value": 4},
                    {"text": "😐 Немного", "value": 3},
                    {"text": "😌 Слабо", "value": 2},
                    {"text": "😎 Совсем не волнуюсь", "value": 1}
                ]
            },
            {
                "id": "concentration",
                "question": "Насколько хорошо ты можешь сосредоточиться?",
                "options": [
                    {"text": "🤯 Совсем не могу", "value": 1},
                    {"text": "😵 С трудом", "value": 2},
                    {"text": "😐 Нормально", "value": 3},
                    {"text": "😌 Хорошо", "value": 4},
                    {"text": "🧠 Отлично!", "value": 5}
                ]
            },
            {
                "id": "engagement",
                "question": "Насколько интересен тебе этот урок?",
                "options": [
                    {"text": "😴 Совсем не интересен", "value": 1},
                    {"text": "😑 Скучно", "value": 2},
                    {"text": "😐 Нормально", "value": 3},
                    {"text": "😊 Интересно", "value": 4},
                    {"text": "🤩 Очень интересно!", "value": 5}
                ]
            },
            {
                "id": "stress",
                "question": "Насколько ты напряжен сейчас?",
                "options": [
                    {"text": "😰 Очень напряжен", "value": 5},
                    {"text": "😟 Напряжен", "value": 4},
                    {"text": "😐 Нормально", "value": 3},
                    {"text": "😌 Расслаблен", "value": 2},
                    {"text": "😎 Очень расслаблен", "value": 1}
                ]
            }
        ]
    
    def _load_data(self):
        """Загрузка данных из файла"""
        try:
            with open(self.db_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.test_results = [
                    EmotionalTestResult(
                        user_id=r['user_id'],
                        session_id=r['session_id'],
                        timestamp=datetime.fromisoformat(r['timestamp']),
                        self_report_score=r['self_report_score'],
                        dimensions=r['dimensions'],
                        follow_up_action=r.get('follow_up_action'),
                        test_duration=r['test_duration']
                    )
                    for r in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.test_results = []
    
    def _save_data(self):
        """Сохранение данных в файл"""
        data = []
        for result in self.test_results:
            data.append({
                'user_id': result.user_id,
                'session_id': result.session_id,
                'timestamp': result.timestamp.isoformat(),
                'self_report_score': result.self_report_score,
                'dimensions': result.dimensions,
                'follow_up_action': result.follow_up_action,
                'test_duration': result.test_duration
            })
        
        with open(self.db_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_test_questions(self) -> List[Dict[str, Any]]:
        """Получение вопросов теста"""
        return self.test_questions
    
    def submit_test(self, user_id: str, session_id: str, answers: Dict[str, int]) -> EmotionalTestResult:
        """Отправка результатов теста"""
        start_time = time.time()
        
        # Вычисляем общий балл (среднее арифметическое)
        total_score = sum(answers.values())
        self_report_score = round(total_score / len(answers))
        
        # Определяем follow-up действие
        follow_up_action = self._determine_follow_up_action(answers)
        
        # Создаем результат
        result = EmotionalTestResult(
            user_id=user_id,
            session_id=session_id,
            timestamp=datetime.now(),
            self_report_score=self_report_score,
            dimensions=answers.copy(),
            follow_up_action=follow_up_action,
            test_duration=time.time() - start_time
        )
        
        # Сохраняем результат
        self.test_results.append(result)
        self._save_data()
        
        return result
    
    def _determine_follow_up_action(self, answers: Dict[str, int]) -> Optional[str]:
        """Определение follow-up действия на основе ответов"""
        # Если любой из показателей <= 2, предлагаем действие
        low_scores = [score for score in answers.values() if score <= 2]
        
        if not low_scores:
            return None
        
        # Анализируем конкретные проблемы
        if answers.get('anxiety', 0) >= 4:
            return 'break'  # Нужен перерыв
        elif answers.get('concentration', 0) <= 2:
            return 'simplify'  # Упростить материал
        elif answers.get('engagement', 0) <= 2:
            return 'hint'  # Дать подсказки
        elif answers.get('stress', 0) >= 4:
            return 'chat'  # Поговорить с пользователем
        else:
            return 'break'  # По умолчанию - перерыв
    
    def get_user_emotional_history(self, user_id: str, days: int = 7) -> List[EmotionalTestResult]:
        """Получение истории эмоционального состояния пользователя"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            r for r in self.test_results 
            if r.user_id == user_id and r.timestamp.timestamp() > cutoff_date
        ]
    
    def get_emotional_trends(self, user_id: str, days: int = 7) -> Dict[str, Any]:
        """Анализ трендов эмоционального состояния"""
        history = self.get_user_emotional_history(user_id, days)
        
        if not history:
            return {}
        
        # Вычисляем средние значения по каждому измерению
        dimensions = ['mood', 'anxiety', 'concentration', 'engagement', 'stress']
        trends = {}
        
        for dimension in dimensions:
            values = [r.dimensions.get(dimension, 0) for r in history]
            trends[dimension] = {
                'average': sum(values) / len(values),
                'min': min(values),
                'max': max(values),
                'trend': self._calculate_trend(values)
            }
        
        # Общий эмоциональный балл
        emotional_scores = [r.self_report_score for r in history]
        trends['overall'] = {
            'average': sum(emotional_scores) / len(emotional_scores),
            'trend': self._calculate_trend(emotional_scores)
        }
        
        return trends
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Вычисление тренда (улучшение/ухудшение/стабильно)"""
        if len(values) < 2:
            return 'stable'
        
        # Простой анализ тренда
        first_half = values[:len(values)//2]
        second_half = values[len(values)//2:]
        
        first_avg = sum(first_half) / len(first_half)
        second_avg = sum(second_half) / len(second_half)
        
        if second_avg > first_avg + 0.5:
            return 'improving'
        elif second_avg < first_avg - 0.5:
            return 'declining'
        else:
            return 'stable'
    
    def get_emotional_insights(self, user_id: str) -> Dict[str, Any]:
        """Получение инсайтов об эмоциональном состоянии"""
        history = self.get_user_emotional_history(user_id, 14)
        
        if not history:
            return {'message': 'Недостаточно данных для анализа'}
        
        insights = {}
        
        # Анализ проблемных областей
        problem_areas = []
        for dimension in ['mood', 'anxiety', 'concentration', 'engagement', 'stress']:
            values = [r.dimensions.get(dimension, 0) for r in history]
            avg_value = sum(values) / len(values)
            
            if dimension == 'anxiety' and avg_value >= 4:
                problem_areas.append('Высокий уровень тревожности')
            elif dimension == 'concentration' and avg_value <= 2:
                problem_areas.append('Проблемы с концентрацией')
            elif dimension == 'engagement' and avg_value <= 2:
                problem_areas.append('Низкая вовлеченность')
            elif dimension == 'stress' and avg_value >= 4:
                problem_areas.append('Высокий уровень стресса')
        
        insights['problem_areas'] = problem_areas
        
        # Рекомендации
        recommendations = []
        if 'Высокий уровень тревожности' in problem_areas:
            recommendations.append('Рекомендуем добавить больше перерывов и расслабляющих упражнений')
        if 'Проблемы с концентрацией' in problem_areas:
            recommendations.append('Предлагаем упростить материал и добавить интерактивные элементы')
        if 'Низкая вовлеченность' in problem_areas:
            recommendations.append('Рекомендуем использовать игровые элементы и разнообразить контент')
        
        insights['recommendations'] = recommendations
        
        return insights


