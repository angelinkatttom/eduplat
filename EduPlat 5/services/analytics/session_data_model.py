"""
SessionDataModel - Модель данных сессии пользователя
Собирает поведенческие и перфоманс-метрики для анализа
"""

import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict


@dataclass
class BehavioralMetrics:
    """Поведенческие метрики пользователя"""
    response_time: float  # мс
    task_completion_time: float  # мс
    pause_count: int  # >5 с
    average_pause_duration: float  # мс
    interaction_speed: float  # действий/мин
    interaction_depth: float  # 1–3
    hint_usage_count: int
    retry_count: int
    action_diversity: float  # 0–1


@dataclass
class PerformanceMetrics:
    """Метрики производительности"""
    accuracy_rate: float  # 0–1
    first_attempt_success: bool
    error_pattern: str  # 'random'|'systematic'
    correct_answers: int
    total_questions: int


@dataclass
class EmotionalMetrics:
    """Эмоциональные метрики"""
    self_report_score: int  # 1–5
    follow_up_action: Optional[str]  # 'break'|'simplify'|'hint'|'chat'
    mood: float  # 1-5
    anxiety: float  # 1-5
    concentration: float  # 1-5
    engagement: float  # 1-5
    stress: float  # 1-5


@dataclass
class ContextMetrics:
    """Контекстные метрики"""
    task_type: str
    difficulty: float  # 0–1
    subject: str
    format: str  # 'video'|'text'|'interactive'|'game'


@dataclass
class SessionData:
    """Полная модель данных сессии"""
    user_id: str
    session_id: str
    timestamp: datetime
    behavioral: BehavioralMetrics
    performance: PerformanceMetrics
    emotional: EmotionalMetrics
    context: ContextMetrics
    
    def to_dict(self) -> Dict[str, Any]:
        """Конвертация в словарь для JSON сериализации"""
        data = asdict(self)
        data['timestamp'] = self.timestamp.isoformat()
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SessionData':
        """Создание из словаря"""
        data['timestamp'] = datetime.fromisoformat(data['timestamp'])
        return cls(**data)


class SessionDataModel:
    """Модель для работы с данными сессий"""
    
    def __init__(self, db_file: str = "emotional_monitoring_db.json"):
        self.db_file = db_file
        self.sessions: List[SessionData] = []
        self._load_data()
    
    def _load_data(self):
        """Загрузка данных из файла"""
        try:
            with open(self.db_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.sessions = [SessionData.from_dict(session) for session in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.sessions = []
    
    def _save_data(self):
        """Сохранение данных в файл"""
        with open(self.db_file, 'w', encoding='utf-8') as f:
            json.dump([session.to_dict() for session in self.sessions], f, ensure_ascii=False, indent=2)
    
    def add_session(self, session: SessionData):
        """Добавление новой сессии"""
        self.sessions.append(session)
        self._save_data()
    
    def get_user_sessions(self, user_id: str, limit: int = 10) -> List[SessionData]:
        """Получение сессий пользователя"""
        user_sessions = [s for s in self.sessions if s.user_id == user_id]
        return sorted(user_sessions, key=lambda x: x.timestamp, reverse=True)[:limit]
    
    def get_recent_sessions(self, user_id: str, days: int = 7) -> List[SessionData]:
        """Получение недавних сессий за указанное количество дней"""
        cutoff_date = datetime.now().timestamp() - (days * 24 * 60 * 60)
        return [
            s for s in self.sessions 
            if s.user_id == user_id and s.timestamp.timestamp() > cutoff_date
        ]
    
    def get_baseline_data(self, user_id: str) -> Dict[str, float]:
        """Получение базовых данных пользователя для сравнения"""
        user_sessions = self.get_user_sessions(user_id, 20)
        
        if not user_sessions:
            return self._get_default_baseline()
        
        # Вычисляем средние значения
        response_times = [s.behavioral.response_time for s in user_sessions]
        pause_counts = [s.behavioral.pause_count for s in user_sessions]
        accuracies = [s.performance.accuracy_rate for s in user_sessions]
        speeds = [s.behavioral.interaction_speed for s in user_sessions]
        pauses = [s.behavioral.average_pause_duration for s in user_sessions]
        
        return {
            'avg_response': sum(response_times) / len(response_times),
            'avg_pauses': sum(pause_counts) / len(pause_counts),
            'avg_accuracy': sum(accuracies) / len(accuracies),
            'avg_speed': sum(speeds) / len(speeds),
            'avg_pause': sum(pauses) / len(pauses)
        }
    
    def _get_default_baseline(self) -> Dict[str, float]:
        """Базовые значения по умолчанию"""
        return {
            'avg_response': 2000.0,  # 2 секунды
            'avg_pauses': 2.0,
            'avg_accuracy': 0.7,
            'avg_speed': 10.0,  # 10 действий в минуту
            'avg_pause': 5000.0  # 5 секунд
        }
    
    def get_session_statistics(self, user_id: str) -> Dict[str, Any]:
        """Получение статистики по сессиям пользователя"""
        user_sessions = self.get_user_sessions(user_id, 50)
        
        if not user_sessions:
            return {}
        
        # Статистика по эмоциональному состоянию
        emotional_scores = [s.emotional.self_report_score for s in user_sessions]
        avg_emotional = sum(emotional_scores) / len(emotional_scores)
        
        # Статистика по производительности
        accuracies = [s.performance.accuracy_rate for s in user_sessions]
        avg_accuracy = sum(accuracies) / len(accuracies)
        
        # Статистика по поведению
        response_times = [s.behavioral.response_time for s in user_sessions]
        avg_response_time = sum(response_times) / len(response_times)
        
        return {
            'total_sessions': len(user_sessions),
            'avg_emotional_score': avg_emotional,
            'avg_accuracy': avg_accuracy,
            'avg_response_time': avg_response_time,
            'sessions_per_day': len(user_sessions) / 7 if user_sessions else 0
        }


