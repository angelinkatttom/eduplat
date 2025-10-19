"""
EmotionalMonitoringConfig - Конфигурация системы эмоционального мониторинга
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class EmotionalMonitoringConfig:
    """Конфигурация системы эмоционального мониторинга"""
    
    # Настройки тестирования
    test_frequency: int = 1  # Частота тестов (каждый урок)
    test_duration_threshold: int = 30  # Максимальная продолжительность теста в секундах
    
    # Настройки адаптации
    adaptation_threshold: float = 0.3  # Порог для срабатывания адаптации
    max_adaptations_per_session: int = 5  # Максимальное количество адаптаций за сессию
    
    # Настройки когнитивной нагрузки
    cognitive_load_weights: Dict[str, float] = None
    cognitive_load_thresholds: Dict[str, float] = None
    
    # Настройки вовлеченности
    engagement_weights: Dict[str, float] = None
    engagement_thresholds: Dict[str, float] = None
    
    # Настройки фрустрации
    frustration_flags_threshold: int = 2  # Количество флагов для детекции фрустрации
    frustration_cooldown: int = 300  # Кулдаун между детекциями фрустрации в секундах
    
    # Настройки перерывов
    break_triggers: Dict[str, Dict[str, Any]] = None
    break_durations: Dict[str, int] = None
    
    # Настройки сложности
    difficulty_adjustment_step: float = 0.1  # Шаг изменения сложности
    min_difficulty: float = 0.1  # Минимальная сложность
    max_difficulty: float = 1.0  # Максимальная сложность
    
    # Настройки аватаров
    avatar_adaptation_enabled: bool = True
    avatar_response_delay: int = 1000  # Задержка ответа аватара в мс
    
    # Настройки геймификации
    gamification_adaptation_enabled: bool = True
    points_multiplier_range: tuple = (0.5, 2.0)  # Диапазон множителей очков
    
    # Настройки уроков
    lesson_adaptation_enabled: bool = True
    content_adaptation_levels: List[str] = None
    
    # Настройки аналитики
    analytics_retention_days: int = 30  # Дни хранения аналитики
    report_generation_frequency: int = 7  # Частота генерации отчетов в днях
    
    def __post_init__(self):
        """Инициализация значений по умолчанию"""
        if self.cognitive_load_weights is None:
            self.cognitive_load_weights = {
                'response_time': 0.35,
                'pause_count': 0.25,
                'accuracy_deviation': 0.30,
                'hint_usage': 0.10
            }
        
        if self.cognitive_load_thresholds is None:
            self.cognitive_load_thresholds = {
                'low': 0.3,
                'medium': 0.6,
                'high': 0.8
            }
        
        if self.engagement_weights is None:
            self.engagement_weights = {
                'interaction_score': 0.6,
                'emotional_score': 0.4
            }
        
        if self.engagement_thresholds is None:
            self.engagement_thresholds = {
                'low': 0.3,
                'medium': 0.6,
                'high': 0.8
            }
        
        if self.break_triggers is None:
            self.break_triggers = {
                'rest_break': {
                    'duration_threshold': 35,  # минуты
                    'cognitive_load_threshold': 0.8
                },
                'micro_break': {
                    'cognitive_load_threshold': 0.8,
                    'interval_minutes': 18
                },
                'active_break': {
                    'engagement_threshold': 0.3,
                    'cognitive_load_range': (0.4, 0.6)
                }
            }
        
        if self.break_durations is None:
            self.break_durations = {
                'rest_break': 600,  # 10 минут
                'micro_break': 120,  # 2 минуты
                'active_break': 300  # 5 минут
            }
        
        if self.content_adaptation_levels is None:
            self.content_adaptation_levels = [
                'simplified',
                'standard',
                'enhanced',
                'advanced'
            ]


# Глобальная конфигурация
EMOTIONAL_MONITORING_CONFIG = EmotionalMonitoringConfig()


def get_config() -> EmotionalMonitoringConfig:
    """Получение конфигурации"""
    return EMOTIONAL_MONITORING_CONFIG


def update_config(**kwargs) -> None:
    """Обновление конфигурации"""
    global EMOTIONAL_MONITORING_CONFIG
    for key, value in kwargs.items():
        if hasattr(EMOTIONAL_MONITORING_CONFIG, key):
            setattr(EMOTIONAL_MONITORING_CONFIG, key, value)


def reset_config() -> None:
    """Сброс конфигурации к значениям по умолчанию"""
    global EMOTIONAL_MONITORING_CONFIG
    EMOTIONAL_MONITORING_CONFIG = EmotionalMonitoringConfig()


# Конфигурации для разных возрастных групп
AGE_GROUP_CONFIGS = {
    '6-8': {
        'attention_span': 12,
        'break_frequency': 'high',
        'difficulty_step': 0.05,
        'gamification_level': 'high'
    },
    '9-11': {
        'attention_span': 17,
        'break_frequency': 'medium',
        'difficulty_step': 0.1,
        'gamification_level': 'medium'
    },
    '12-14': {
        'attention_span': 25,
        'break_frequency': 'low',
        'difficulty_step': 0.15,
        'gamification_level': 'medium'
    },
    '15+': {
        'attention_span': 35,
        'break_frequency': 'minimal',
        'difficulty_step': 0.2,
        'gamification_level': 'low'
    }
}


def get_age_group_config(age: int) -> Dict[str, Any]:
    """Получение конфигурации для возрастной группы"""
    if age <= 8:
        return AGE_GROUP_CONFIGS['6-8']
    elif age <= 11:
        return AGE_GROUP_CONFIGS['9-11']
    elif age <= 14:
        return AGE_GROUP_CONFIGS['12-14']
    else:
        return AGE_GROUP_CONFIGS['15+']


# Конфигурации для разных предметов
SUBJECT_CONFIGS = {
    'history': {
        'content_adaptation': 'high',
        'visual_elements': 'rich',
        'interactivity': 'medium',
        'assessment_type': 'mixed'
    },
    'mathematics': {
        'content_adaptation': 'medium',
        'visual_elements': 'essential',
        'interactivity': 'high',
        'assessment_type': 'formative'
    },
    'literature': {
        'content_adaptation': 'low',
        'visual_elements': 'minimal',
        'interactivity': 'low',
        'assessment_type': 'summative'
    },
    'geography': {
        'content_adaptation': 'high',
        'visual_elements': 'rich',
        'interactivity': 'high',
        'assessment_type': 'mixed'
    }
}


def get_subject_config(subject: str) -> Dict[str, Any]:
    """Получение конфигурации для предмета"""
    return SUBJECT_CONFIGS.get(subject, SUBJECT_CONFIGS['history'])


# Конфигурации для разных типов обучения
LEARNING_STYLE_CONFIGS = {
    'visual': {
        'content_format': 'video',
        'visual_aids': 'high',
        'text_content': 'minimal'
    },
    'auditory': {
        'content_format': 'audio',
        'visual_aids': 'minimal',
        'text_content': 'medium'
    },
    'reading': {
        'content_format': 'text',
        'visual_aids': 'medium',
        'text_content': 'high'
    },
    'kinesthetic': {
        'content_format': 'interactive',
        'visual_aids': 'medium',
        'text_content': 'minimal'
    }
}


def get_learning_style_config(learning_style: str) -> Dict[str, Any]:
    """Получение конфигурации для стиля обучения"""
    return LEARNING_STYLE_CONFIGS.get(learning_style, LEARNING_STYLE_CONFIGS['visual'])


