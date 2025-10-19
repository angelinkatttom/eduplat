"""
Feature Engineering - Вычисление ключевых показателей
Когнитивная нагрузка, вовлеченность, фрустрация
"""

import math
from typing import Dict, Any, List, Tuple
from .session_data_model import SessionData, BehavioralMetrics, PerformanceMetrics, EmotionalMetrics


class FeatureEngineering:
    """Вычисление ключевых показателей из данных сессии"""
    
    def __init__(self):
        self.clip = lambda x, min_val=0, max_val=1: max(min_val, min(max_val, x))
    
    def calculate_cognitive_load(self, session_data: SessionData, baseline: Dict[str, float]) -> float:
        """
        Вычисление когнитивной нагрузки
        cl = 0.35*clip(dr) + 0.25*clip(dp) + 0.30*clip(ad) + 0.10*clip(hl)
        """
        behavioral = session_data.behavioral
        performance = session_data.performance
        
        # Отклонение времени реакции
        dr = (behavioral.response_time - baseline['avg_response']) / baseline['avg_response']
        dr = self.clip(dr, -1, 1)
        
        # Отклонение количества пауз
        dp = (behavioral.pause_count - baseline['avg_pauses']) / (baseline['avg_pauses'] + 1)
        dp = self.clip(dp, -1, 1)
        
        # Отклонение точности (обратное)
        ad = (baseline['avg_accuracy'] - performance.accuracy_rate) / (baseline['avg_accuracy'] + 0.01)
        ad = self.clip(ad, -1, 1)
        
        # Использование подсказок (нормализованное)
        hl = behavioral.hint_usage_count / 5
        hl = self.clip(hl, 0, 1)
        
        # Итоговая когнитивная нагрузка
        cl = 0.35 * dr + 0.25 * dp + 0.30 * ad + 0.10 * hl
        return self.clip(cl, 0, 1)
    
    def calculate_engagement(self, session_data: SessionData, baseline: Dict[str, float]) -> float:
        """
        Вычисление вовлеченности
        iscore = (interactionDepth/3)*0.4 + actionDiversity*0.3 + min(interactionSpeed/baseline,1.2)*0.3
        escore = selfReportScore/5
        engagement = 0.6*iscore + 0.4*escore
        """
        behavioral = session_data.behavioral
        emotional = session_data.emotional
        
        # Интерактивный скор
        iscore = (
            (behavioral.interaction_depth / 3) * 0.4 +
            behavioral.action_diversity * 0.3 +
            min(behavioral.interaction_speed / baseline['avg_speed'], 1.2) * 0.3
        )
        iscore = self.clip(iscore, 0, 1)
        
        # Эмоциональный скор
        escore = emotional.self_report_score / 5
        
        # Итоговая вовлеченность
        engagement = 0.6 * iscore + 0.4 * escore
        return self.clip(engagement, 0, 1)
    
    def detect_frustration(self, session_data: SessionData, history: List[SessionData]) -> bool:
        """
        Детектор фрустрации
        Анализирует паттерны поведения, указывающие на фрустрацию
        """
        behavioral = session_data.behavioral
        performance = session_data.performance
        emotional = session_data.emotional
        
        flags = 0
        
        # Флаг 1: Много попыток
        if performance.retry_count >= 3:
            flags += 1
        
        # Флаг 2: Длинные паузы
        if history:
            avg_pause = sum(s.behavioral.average_pause_duration for s in history[-5:]) / 5
            if behavioral.average_pause_duration > avg_pause * 2:
                flags += 1
        elif behavioral.average_pause_duration > 10000:  # >10 секунд
            flags += 1
        
        # Флаг 3: Много подсказок без успеха
        if behavioral.hint_usage_count >= 2 and not performance.first_attempt_success:
            flags += 1
        
        # Флаг 4: Низкий эмоциональный балл
        if emotional.self_report_score <= 2:
            flags += 1
        
        # Флаг 5: Низкая точность
        if performance.accuracy_rate < 0.3:
            flags += 1
        
        # Флаг 6: Систематические ошибки
        if performance.error_pattern == 'systematic':
            flags += 1
        
        return flags >= 2
    
    def calculate_attention_span(self, age: int) -> int:
        """Вычисление продолжительности концентрации внимания по возрасту"""
        if age <= 6:
            return 12  # 12 минут
        elif age <= 8:
            return 17  # 17 минут
        elif age <= 10:
            return 25  # 25 минут
        else:
            return 35  # 35 минут
    
    def should_trigger_break(self, session_duration: float, cognitive_load: float, 
                           engagement: float, age: int) -> str:
        """
        Определение необходимости перерыва
        Возвращает тип перерыва или None
        """
        attention_span = self.calculate_attention_span(age)
        
        # Принудительный перерыв по времени
        if session_duration > attention_span:
            return 'rest_break'
        
        # Микро-перерыв при высокой когнитивной нагрузке
        if cognitive_load > 0.8:
            return 'micro_break'
        
        # Активный перерыв при низкой вовлеченности
        if engagement < 0.3 and 0.4 <= cognitive_load <= 0.6:
            return 'active_break'
        
        # Регулярные микро-перерывы каждые 18 минут
        if session_duration % 18 == 0:
            return 'micro_break'
        
        return None
    
    def adapt_difficulty(self, current_difficulty: float, cognitive_load: float, 
                        performance: PerformanceMetrics, engagement: float) -> float:
        """
        Адаптация сложности на основе метрик
        """
        accuracy = performance.accuracy_rate
        
        # Снижение сложности при высокой нагрузке или низкой точности
        if cognitive_load > 0.7 or accuracy < 0.5:
            return max(current_difficulty - 0.15, 0.1)
        
        # Сильное снижение при критически низкой точности
        if accuracy < 0.3 and performance.retry_count >= 3:
            return max(current_difficulty - 0.25, 0.1)
        
        # Повышение сложности при хороших показателях
        if engagement < 0.4 and cognitive_load < 0.3 and accuracy > 0.85:
            return min(current_difficulty + 0.2, 1.0)
        
        # Умеренное повышение при оптимальных условиях
        if 0.4 <= cognitive_load <= 0.6 and accuracy >= 0.7 and engagement > 0.6:
            return min(current_difficulty + 0.05, 1.0)
        
        # Повышение при отличных результатах
        if accuracy > 0.85 and 0.3 <= cognitive_load <= 0.5:
            return min(current_difficulty + 0.1, 1.0)
        
        return current_difficulty
    
    def adapt_style(self, user_profile: Dict[str, Any], cognitive_load: float, 
                   engagement: float, current_format: str) -> str:
        """
        Адаптация стиля обучения
        """
        # При высокой нагрузке используем VARK профиль
        if cognitive_load > 0.7:
            return self._map_vark_style(user_profile.get('vark_style', 'visual'))
        
        # При низкой вовлеченности переключаемся на игры
        if engagement < 0.4:
            return 'game'
        
        # При оптимальных условиях ротируем форматы
        if cognitive_load < 0.5 and engagement > 0.6:
            return self._rotate_format(current_format)
        
        return current_format
    
    def adapt_task_type(self, frustration: bool, cognitive_load: float, 
                       user_profile: Dict[str, Any]) -> str:
        """
        Адаптация типа задач
        """
        # При фрустрации используем структурированные задачи
        if frustration:
            return 'scaffolded'
        
        # При высокой нагрузке - задачи на завершение
        if cognitive_load > 0.6:
            return 'completion'
        
        # При оптимальной нагрузке - решение проблем
        if 0.4 <= cognitive_load <= 0.6:
            return 'problem_solving'
        
        # При низкой нагрузке и высокой самоэффективности - творческие
        if cognitive_load < 0.4 and user_profile.get('self_efficacy') == 'high':
            return 'creative'
        
        return 'problem_solving'
    
    def determine_pace(self, cognitive_load: float, engagement: float, age: int) -> str:
        """
        Определение темпа обучения
        """
        attention_span = self.calculate_attention_span(age)
        
        # Медленный темп при высокой нагрузке
        if cognitive_load > 0.7:
            return 'slow'
        
        # Быстрый темп при низкой нагрузке и высокой вовлеченности
        if cognitive_load < 0.3 and engagement > 0.7:
            return 'fast'
        
        # Адаптивный темп при средних показателях
        if 0.3 <= cognitive_load <= 0.6 and 0.4 <= engagement <= 0.7:
            return 'adaptive'
        
        return 'normal'
    
    def _map_vark_style(self, vark_style: str) -> str:
        """Маппинг VARK стиля на формат контента"""
        vark_mapping = {
            'visual': 'video',
            'auditory': 'audio',
            'reading': 'text',
            'kinesthetic': 'interactive'
        }
        return vark_mapping.get(vark_style, 'interactive')
    
    def _rotate_format(self, current_format: str) -> str:
        """Ротация форматов контента"""
        formats = ['video', 'text', 'interactive', 'game']
        try:
            current_index = formats.index(current_format)
            next_index = (current_index + 1) % len(formats)
            return formats[next_index]
        except ValueError:
            return 'interactive'
    
    def calculate_learning_efficiency(self, session_data: SessionData) -> float:
        """
        Вычисление эффективности обучения
        Комбинирует точность, скорость и вовлеченность
        """
        performance = session_data.performance
        behavioral = session_data.behavioral
        emotional = session_data.emotional
        
        # Нормализованные метрики
        accuracy_score = performance.accuracy_rate
        speed_score = min(behavioral.interaction_speed / 20, 1.0)  # Нормализация скорости
        engagement_score = emotional.self_report_score / 5
        
        # Взвешенная эффективность
        efficiency = (
            accuracy_score * 0.5 +      # 50% - точность
            speed_score * 0.3 +         # 30% - скорость
            engagement_score * 0.2      # 20% - вовлеченность
        )
        
        return self.clip(efficiency, 0, 1)
    
    def get_learning_insights(self, session_data: SessionData, history: List[SessionData]) -> Dict[str, Any]:
        """
        Получение инсайтов об обучении
        """
        cognitive_load = self.calculate_cognitive_load(session_data, {})
        engagement = self.calculate_engagement(session_data, {})
        frustration = self.detect_frustration(session_data, history)
        efficiency = self.calculate_learning_efficiency(session_data)
        
        insights = {
            'cognitive_load': cognitive_load,
            'engagement': engagement,
            'frustration': frustration,
            'efficiency': efficiency,
            'recommendations': []
        }
        
        # Рекомендации на основе метрик
        if cognitive_load > 0.7:
            insights['recommendations'].append('Высокая когнитивная нагрузка - рекомендуется упростить материал')
        
        if engagement < 0.4:
            insights['recommendations'].append('Низкая вовлеченность - рекомендуется добавить интерактивные элементы')
        
        if frustration:
            insights['recommendations'].append('Обнаружена фрустрация - рекомендуется сделать перерыв или упростить задачи')
        
        if efficiency < 0.5:
            insights['recommendations'].append('Низкая эффективность обучения - рекомендуется пересмотреть подход')
        
        return insights


