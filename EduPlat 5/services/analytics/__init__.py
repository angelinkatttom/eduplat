"""
Analytics Service
Сбор и анализ данных о поведении и производительности пользователей
"""

from .session_data_model import SessionDataModel
from .feature_engineering import FeatureEngineering
from .analytics_service import AnalyticsService

__all__ = ['SessionDataModel', 'FeatureEngineering', 'AnalyticsService']


