"""
Integration Services
Интеграция эмоционального мониторинга с существующими компонентами EduPlat
"""

from .avatar_integration import AvatarIntegration
from .gamification_integration import GamificationIntegration
from .lesson_integration import LessonIntegration

__all__ = ['AvatarIntegration', 'GamificationIntegration', 'LessonIntegration']


