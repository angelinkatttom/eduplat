"""
Adaptive Learning System
Алгоритмы адаптации обучения на основе психологических профилей учеников
"""

class AdaptiveLearningEngine:
    """
    Движок адаптивного обучения
    Изменяет формат, темп, сложность и стиль подачи материала
    на основе психологического профиля ученика
    """
    
    def __init__(self, student_profile):
        self.profile = student_profile
        self.adaptations = {}
    
    def get_lesson_adaptations(self, base_lesson_config):
        """
        Получить адаптации для урока на основе профиля ученика
        """
        adaptations = {
            "teaching_style": self._adapt_teaching_style(),
            "content_format": self._adapt_content_format(),
            "pacing": self._adapt_pacing(),
            "complexity": self._adapt_complexity(),
            "feedback_style": self._adapt_feedback(),
            "visual_style": self._adapt_visual_style(),
            "interaction_mode": self._adapt_interaction(),
            "gamification": self._adapt_gamification(),
            "temperament_adjustments": self._adapt_by_temperament(),
            "character_personalization": self._adapt_by_character()
        }
        
        return adaptations
    
    def _adapt_teaching_style(self):
        """Адаптация стиля преподавания на основе предпочтений ученика"""
        teaching_pref = self.profile.get("teaching_style_preference", {})
        
        if not teaching_pref:
            return {
                "avatar_energy": "balanced",
                "communication_style": "friendly_and_clear",
                "instruction_method": "mixed",
                "support_level": "moderate"
            }
        
        energetic = teaching_pref.get("energetic", 0)
        calm = teaching_pref.get("calm", 0)
        supportive = teaching_pref.get("supportive", 0)
        strict = teaching_pref.get("strict", 0)
        humorous = teaching_pref.get("humorous", 0)
        
        if energetic > calm:
            avatar_energy = "high_energy" if energetic >= 12 else "moderately_energetic"
        else:
            avatar_energy = "calm_and_steady" if calm >= 12 else "balanced"
        
        if supportive > strict:
            support_level = "highly_supportive" if supportive >= 12 else "supportive"
            instruction_method = "gentle_guidance"
        else:
            support_level = "structured" if strict >= 12 else "balanced_structure"
            instruction_method = "clear_expectations"
        
        communication_style = "humorous_and_engaging" if humorous >= 10 else "friendly_and_clear"
        
        return {
            "avatar_energy": avatar_energy,
            "communication_style": communication_style,
            "instruction_method": instruction_method,
            "support_level": support_level,
            "use_humor": humorous >= 10,
            "encouragement_frequency": "high" if supportive >= 12 else "moderate",
            "expectations_clarity": "very_clear" if strict >= 10 else "balanced"
        }
    
    def _adapt_content_format(self):
        """Адаптация формата контента на основе VARK"""
        vark = self.profile.get("vark_scores", {})
        dominant = max(vark, key=vark.get) if vark else "V"
        
        formats = {
            "V": {  # Visual learners
                "primary": "visual",
                "content_types": ["infographics", "maps", "timelines", "diagrams", "images"],
                "media_preference": "video_with_visuals",
                "text_ratio": 30,  # 30% text, 70% visual
                "use_colors": True,
                "use_icons": True,
                "layout": "image_heavy"
            },
            "A": {  # Auditory learners
                "primary": "auditory",
                "content_types": ["audio_lectures", "discussions", "podcasts", "narration"],
                "media_preference": "audio_heavy_video",
                "text_ratio": 40,
                "use_sound_effects": True,
                "enable_tts": True,  # Text-to-speech
                "layout": "audio_focused"
            },
            "R": {  # Reading/Writing learners
                "primary": "text",
                "content_types": ["articles", "summaries", "notes", "lists", "quotes"],
                "media_preference": "text_with_images",
                "text_ratio": 70,
                "enable_note_taking": True,
                "provide_transcripts": True,
                "layout": "text_heavy"
            },
            "K": {  # Kinesthetic learners
                "primary": "interactive",
                "content_types": ["simulations", "games", "quizzes", "drag_drop", "role_play"],
                "media_preference": "interactive_elements",
                "text_ratio": 20,
                "use_animations": True,
                "enable_mini_games": True,
                "layout": "action_oriented"
            }
        }
        
        # Blend based on percentages
        result = formats.get(dominant, formats["V"])
        
        # Add secondary styles if significant (>25%)
        secondary_styles = [k for k, v in vark.items() if k != dominant and v > 25]
        if secondary_styles:
            result["secondary_styles"] = secondary_styles
            result["blend_approach"] = "multimodal"
        
        return result
    
    def _adapt_pacing(self):
        """Адаптация темпа на основе типа внимания"""
        attention = self.profile.get("attention_type", {})
        att_type = attention.get("type", "selective")
        
        pacing_configs = {
            "alternating": {
                "segment_duration": "short",  # 5-7 minutes
                "break_frequency": "high",  # Every 7-10 minutes
                "content_chunks": "small",  # Small information chunks
                "transition_speed": "fast",
                "variety": "high",  # Frequent activity changes
                "progress_indicators": "frequent"
            },
            "selective": {
                "segment_duration": "medium",  # 10-15 minutes
                "break_frequency": "medium",  # Every 15-20 minutes
                "content_chunks": "medium",
                "transition_speed": "moderate",
                "variety": "moderate",
                "progress_indicators": "balanced"
            },
            "sustained": {
                "segment_duration": "long",  # 20-30 minutes
                "break_frequency": "low",  # Every 25-30 minutes
                "content_chunks": "large",  # Deep dives
                "transition_speed": "slow",
                "variety": "low",  # Fewer but deeper topics
                "progress_indicators": "milestone_based"
            },
            "divided": {
                "segment_duration": "flexible",
                "break_frequency": "adaptive",
                "content_chunks": "parallel",  # Multiple simultaneous streams
                "transition_speed": "dynamic",
                "variety": "very_high",
                "progress_indicators": "multi_track"
            }
        }
        
        return pacing_configs.get(att_type, pacing_configs["selective"])
    
    def _adapt_complexity(self):
        """Адаптация сложности на основе эмоционального состояния и когнитивных способностей"""
        emotional_state = self.profile.get("emotional_state", {})
        cognitive_abilities = self.profile.get("cognitive_abilities", {})
        
        energy = emotional_state.get("energy_level", 3)
        cognitive_load = emotional_state.get("cognitive_load", 3)
        positive_affect = emotional_state.get("positive_affect", 3)
        negative_affect = emotional_state.get("negative_affect", 2)
        
        memory_score = cognitive_abilities.get("memory", 2)
        logic_score = cognitive_abilities.get("logic", 2)
        speed_score = cognitive_abilities.get("speed", 2)
        
        avg_cognitive = (memory_score + logic_score + speed_score) / 3 if cognitive_abilities else 2
        
        readiness_score = (
            energy * 0.25 + 
            (5 - cognitive_load) * 0.25 + 
            positive_affect * 0.2 + 
            (5 - negative_affect) * 0.2 +
            avg_cognitive * 0.1
        )
        
        if readiness_score >= 4:
            complexity_level = "high"
            adjustments = {
                "challenge_level": "advanced",
                "information_density": "high",
                "task_difficulty": "complex",
                "scaffolding": "minimal",
                "depth": "deep_analysis",
                "panas_mood": "positive_and_energized"
            }
        elif readiness_score >= 3:
            complexity_level = "medium"
            adjustments = {
                "challenge_level": "moderate",
                "information_density": "balanced",
                "task_difficulty": "standard",
                "scaffolding": "moderate",
                "depth": "balanced",
                "panas_mood": "stable_and_ready"
            }
        elif readiness_score >= 2:
            complexity_level = "low_medium"
            adjustments = {
                "challenge_level": "accessible",
                "information_density": "reduced",
                "task_difficulty": "simple_to_moderate",
                "scaffolding": "high",
                "depth": "surface_to_moderate",
                "panas_mood": "cautious_support_needed"
            }
        else:
            complexity_level = "low"
            adjustments = {
                "challenge_level": "easy",
                "information_density": "minimal",
                "task_difficulty": "simple",
                "scaffolding": "maximum",
                "depth": "surface_level",
                "add_breaks": True,
                "add_games": True,
                "panas_mood": "low_affect_gentle_approach"
            }
        
        if negative_affect >= 4:
            adjustments["emotional_support"] = "high"
            adjustments["positive_reinforcement"] = "frequent"
        
        if positive_affect >= 4:
            adjustments["encourage_exploration"] = True
            adjustments["creative_challenges"] = True
        
        adjustments["level"] = complexity_level
        adjustments["readiness_score"] = round(readiness_score, 2)
        return adjustments
    
    def _adapt_feedback(self):
        """Адаптация обратной связи на основе локуса контроля и мотивации"""
        locus = self.profile.get("locus_of_control", {})
        motivation = self.profile.get("motivation_type", {})
        
        locus_type = locus.get("type", "balanced")
        mot_type = motivation.get("type", "intrinsic")
        
        # Locus of control влияет на тип обратной связи
        if locus_type == "internal":
            feedback_base = {
                "style": "process_oriented",
                "focus": "effort_and_strategy",
                "language": "you_worked_hard",
                "error_handling": "learning_opportunity",
                "attribution": "controllable_factors"
            }
        elif locus_type == "external":
            feedback_base = {
                "style": "supportive_and_empowering",
                "focus": "capability_building",
                "language": "you_can_control_this",
                "error_handling": "step_by_step_guidance",
                "attribution": "teach_internal_attribution"
            }
        else:  # balanced
            feedback_base = {
                "style": "balanced",
                "focus": "growth_mindset",
                "language": "progress_and_effort",
                "error_handling": "constructive",
                "attribution": "mixed"
            }
        
        # Motivation влияет на дополнительные элементы
        if mot_type == "extrinsic":
            feedback_base.update({
                "use_rewards": True,
                "show_badges": True,
                "show_points": True,
                "use_leaderboards": True,
                "praise_style": "achievement_focused"
            })
        else:  # intrinsic
            feedback_base.update({
                "use_rewards": False,
                "show_progress": True,
                "show_mastery": True,
                "highlight_curiosity": True,
                "praise_style": "learning_focused"
            })
        
        # Add autonomy, competence, relatedness support
        needs = motivation.get("needs", {})
        if needs.get("autonomy", 0) > 10:
            feedback_base["offer_choices"] = True
        if needs.get("competence", 0) > 10:
            feedback_base["show_skill_growth"] = True
        if needs.get("relatedness", 0) > 10:
            feedback_base["social_comparison"] = True
            feedback_base["team_feedback"] = True
        
        return feedback_base
    
    def _adapt_visual_style(self):
        """Адаптация визуального стиля на основе личности и темперамента"""
        personality = self.profile.get("personality_type", "")
        temperament = self.profile.get("temperament_type", "")
        
        # Temperament takes priority if available (more fundamental trait)
        if temperament:
            temperament_styles = {
                "sanguine": {  # Экстраверт + Стабильный
                    "visual_energy": "very_high",
                    "colors": "bright_and_cheerful",
                    "animations": "playful_and_dynamic"
                },
                "choleric": {  # Экстраверт + Нестабильный
                    "visual_energy": "high",
                    "colors": "intense_and_bold",
                    "animations": "fast_and_energetic"
                },
                "phlegmatic": {  # Интроверт + Стабильный
                    "visual_energy": "low",
                    "colors": "soft_and_harmonious",
                    "animations": "smooth_and_slow"
                },
                "melancholic": {  # Интроверт + Нестабильный
                    "visual_energy": "minimal",
                    "colors": "muted_and_calm",
                    "animations": "subtle_and_gentle"
                }
            }
            temp_style = temperament_styles.get(temperament, {})
            visual_energy = temp_style.get("visual_energy", "balanced")
            colors = temp_style.get("colors", "balanced")
            animations = temp_style.get("animations", "moderate")
        elif personality:
            # Fallback to personality if temperament not available
            if "E" in personality:
                visual_energy = "high"
                colors = "vibrant_and_bold"
                animations = "dynamic"
            else:  # Introvert
                visual_energy = "calm"
                colors = "muted_and_soft"
                animations = "subtle"
        else:
            # Neither temperament nor personality available - use neutral defaults
            visual_energy = "balanced"
            colors = "balanced"
            animations = "moderate"
        
        # Sensing-Intuition влияет на конкретность vs абстрактность
        if personality and "S" in personality:
            imagery = "concrete_and_realistic"
            icons = "literal"
        elif personality and "N" in personality:
            imagery = "abstract_and_conceptual"
            icons = "symbolic"
        else:
            imagery = "balanced"
            icons = "mixed"
        
        # Thinking-Feeling влияет на эмоциональность дизайна
        if personality and "T" in personality:
            emotional_tone = "neutral_and_professional"
            use_emojis = False
        elif personality and "F" in personality:
            emotional_tone = "warm_and_friendly"
            use_emojis = True
        else:
            emotional_tone = "friendly_and_balanced"
            use_emojis = True  # Default for children
        
        # Judging-Perceiving влияет на структурированность
        if personality and "J" in personality:
            layout = "structured_and_organized"
            navigation = "linear_and_clear"
        elif personality and "P" in personality:
            layout = "flexible_and_explorative"
            navigation = "non_linear_and_open"
        else:
            layout = "balanced_structure"
            navigation = "flexible"
        
        return {
            "visual_energy": visual_energy,
            "color_scheme": colors,
            "animations": animations,
            "imagery_style": imagery,
            "icon_style": icons,
            "emotional_tone": emotional_tone,
            "use_emojis": use_emojis,
            "layout_structure": layout,
            "navigation_style": navigation
        }
    
    def _adapt_interaction(self):
        """Адаптация режима взаимодействия"""
        personality = self.profile.get("personality_type", "")
        motivation = self.profile.get("motivation_type", {})
        
        needs = motivation.get("needs", {})
        
        interaction = {
            "mode": "balanced",
            "social_features": False,
            "self_paced": True,
            "teacher_guided": False
        }
        
        # Autonomy need
        if needs.get("autonomy", 0) > 12:
            interaction.update({
                "mode": "self_directed",
                "offer_choices": True,
                "custom_path": True,
                "skip_allowed": True
            })
        
        # Relatedness need
        if needs.get("relatedness", 0) > 12:
            interaction.update({
                "social_features": True,
                "show_peer_progress": True,
                "enable_discussions": True,
                "collaborative_tasks": True
            })
        
        # Extraversion
        if personality and "E" in personality:
            interaction["social_elements"] = "high"
            interaction["group_activities"] = True
        elif personality and "I" in personality:
            interaction["social_elements"] = "low"
            interaction["solo_activities"] = True
        
        return interaction
    
    def _adapt_gamification(self):
        """Адаптация геймификации на основе мотивации"""
        motivation = self.profile.get("motivation_type", {})
        mot_type = motivation.get("type", "intrinsic")
        
        if mot_type == "extrinsic":
            gamification = {
                "level": "high",
                "points": True,
                "badges": True,
                "leaderboards": True,
                "achievements": True,
                "rewards": "visible_and_frequent",
                "competition": True,
                "progress_bars": True,
                "level_system": True,
                "unlock_content": True
            }
        elif mot_type == "intrinsic":
            gamification = {
                "level": "moderate",
                "points": False,
                "badges": False,
                "leaderboards": False,
                "achievements": "milestone_based",
                "rewards": "knowledge_based",
                "competition": False,
                "progress_tracking": "skill_mastery",
                "exploration": True,
                "curiosity_driven": True,
                "discovery_rewards": True
            }
        else:
            gamification = {
                "level": "balanced",
                "points": True,
                "badges": True,
                "leaderboards": False,
                "achievements": "balanced",
                "rewards": "mixed",
                "competition": "optional",
                "progress_bars": True,
                "skill_trees": True
            }
        
        return gamification
    
    def _adapt_by_temperament(self):
        """Адаптация интенсивности активностей на основе темперамента Айзенка"""
        temperament = self.profile.get("temperament_type", "")
        
        if not temperament:
            return {
                "activity_intensity": "balanced",
                "social_preference": "neutral",
                "interaction_frequency": "balanced",
                "energy_level": "moderate_tasks",
                "emotional_support": "neutral_and_supportive",
                "challenge_type": "balanced_variety",
                "feedback_frequency": "regular",
                "collaboration": "flexible",
                "pace": "moderate"
            }
        
        temperament_adaptations = {
            "sanguine": {  # Экстраверт + Стабильный (Активный, Общительный, Оптимистичный)
                "activity_intensity": "high",
                "social_preference": "highly_social",
                "interaction_frequency": "frequent",
                "energy_level": "high_energy_tasks",
                "emotional_support": "positive_and_cheerful",
                "challenge_type": "variety_and_fun",
                "feedback_frequency": "immediate_and_frequent",
                "collaboration": "group_activities_preferred",
                "pace": "fast_and_dynamic"
            },
            "choleric": {  # Экстраверт + Нестабильный (Амбициозный, Лидер, Импульсивный)
                "activity_intensity": "very_high",
                "social_preference": "competitive_social",
                "interaction_frequency": "goal_oriented",
                "energy_level": "challenging_tasks",
                "emotional_support": "achievement_focused",
                "challenge_type": "difficult_and_ambitious",
                "feedback_frequency": "results_based",
                "collaboration": "leadership_roles",
                "pace": "intense_and_fast"
            },
            "phlegmatic": {  # Интроверт + Стабильный (Спокойный, Уравновешенный, Надёжный)
                "activity_intensity": "low_to_moderate",
                "social_preference": "minimal_social",
                "interaction_frequency": "occasional",
                "energy_level": "calm_steady_tasks",
                "emotional_support": "stable_and_reassuring",
                "challenge_type": "methodical_and_consistent",
                "feedback_frequency": "periodic_and_gentle",
                "collaboration": "small_groups_or_solo",
                "pace": "slow_and_steady"
            },
            "melancholic": {  # Интроверт + Нестабильный (Вдумчивый, Перфекционист, Чувствительный)
                "activity_intensity": "moderate",
                "social_preference": "solo_or_minimal",
                "interaction_frequency": "rare",
                "energy_level": "deep_thinking_tasks",
                "emotional_support": "gentle_and_understanding",
                "challenge_type": "analytical_and_detailed",
                "feedback_frequency": "thoughtful_and_constructive",
                "collaboration": "independent_work_preferred",
                "pace": "careful_and_deliberate"
            }
        }
        
        return temperament_adaptations.get(temperament, {
            "activity_intensity": "balanced",
            "social_preference": "neutral",
            "interaction_frequency": "balanced",
            "energy_level": "moderate_tasks",
            "emotional_support": "neutral_and_supportive",
            "challenge_type": "balanced_variety",
            "feedback_frequency": "regular",
            "collaboration": "flexible",
            "pace": "moderate"
        })
    
    def _adapt_by_character(self):
        """Персонализация на основе персонажа Смешариков"""
        character = self.profile.get("smeshariki_character", "")
        
        if not character:
            return {"approach": "standard", "messaging": "neutral"}
        
        character_adaptations = {
            "krosh": {  # Крош - энергичный, любопытный, активный
                "learning_approach": "exploratory_and_playful",
                "motivational_messaging": "adventure_based",
                "content_style": "fun_and_exciting",
                "task_types": ["active_games", "quick_challenges", "exploration"],
                "energy_match": "high_energy",
                "praise_style": "enthusiastic_and_fun",
                "encouragement": "Давай попробуем что-то новое! 🐰⚡",
                "avatar_personality": "cheerful_and_energetic"
            },
            "nyusha": {  # Нюша - эмоциональная, творческая, выразительная
                "learning_approach": "creative_and_expressive",
                "motivational_messaging": "beauty_and_creativity",
                "content_style": "artistic_and_aesthetic",
                "task_types": ["creative_tasks", "artistic_expression", "storytelling"],
                "energy_match": "emotional_engagement",
                "praise_style": "warm_and_affirming",
                "encouragement": "Ты справишься прекрасно! 🌸✨",
                "avatar_personality": "expressive_and_caring"
            },
            "losyash": {  # Лосяш - аналитический, научный, рассудительный
                "learning_approach": "analytical_and_systematic",
                "motivational_messaging": "knowledge_and_discovery",
                "content_style": "scientific_and_detailed",
                "task_types": ["research", "problem_solving", "experiments"],
                "energy_match": "intellectual_engagement",
                "praise_style": "logical_and_factual",
                "encouragement": "Интересный вопрос! Разберёмся вместе 🔬🧪",
                "avatar_personality": "wise_and_thoughtful"
            },
            "sovunya": {  # Совунья - ответственная, организованная, заботливая
                "learning_approach": "structured_and_methodical",
                "motivational_messaging": "responsibility_and_care",
                "content_style": "organized_and_clear",
                "task_types": ["planning", "organizing", "step_by_step"],
                "energy_match": "steady_progress",
                "praise_style": "supportive_and_gentle",
                "encouragement": "Молодец! Продолжай в том же духе 🦉📚",
                "avatar_personality": "caring_and_organized"
            },
            "yezhik": {  # Ёжик - чувствительный, вдумчивый, осторожный
                "learning_approach": "gentle_and_reflective",
                "motivational_messaging": "safety_and_understanding",
                "content_style": "calm_and_supportive",
                "task_types": ["reflection", "careful_analysis", "safe_exploration"],
                "energy_match": "gentle_engagement",
                "praise_style": "soft_and_reassuring",
                "encouragement": "Не волнуйся, всё получится! 🦔💙",
                "avatar_personality": "sensitive_and_kind"
            },
            "barash": {  # Бараш - мечтательный, поэтичный, романтичный
                "learning_approach": "imaginative_and_dreamy",
                "motivational_messaging": "inspiration_and_beauty",
                "content_style": "poetic_and_inspiring",
                "task_types": ["creative_writing", "imagination", "abstract_thinking"],
                "energy_match": "inspirational",
                "praise_style": "poetic_and_inspiring",
                "encouragement": "Твои идеи прекрасны! Продолжай мечтать 🐏☁️",
                "avatar_personality": "dreamy_and_poetic"
            },
            "pin": {  # Пин - изобретательный, технический, смелый
                "learning_approach": "inventive_and_hands_on",
                "motivational_messaging": "innovation_and_building",
                "content_style": "technical_and_practical",
                "task_types": ["building", "tinkering", "experiments"],
                "energy_match": "creative_problem_solving",
                "praise_style": "practical_and_encouraging",
                "encouragement": "Отличная идея! Попробуй реализовать 🐧🔧",
                "avatar_personality": "inventive_and_bold"
            },
            "kopatych": {  # Копатыч - трудолюбивый, практичный, надёжный
                "learning_approach": "practical_and_experiential",
                "motivational_messaging": "hard_work_and_results",
                "content_style": "practical_and_grounded",
                "task_types": ["hands_on", "practical_applications", "real_world"],
                "energy_match": "steady_work",
                "praise_style": "down_to_earth",
                "encouragement": "Хорошая работа! Продолжай трудиться 🐻🌱",
                "avatar_personality": "practical_and_reliable"
            }
        }
        
        return character_adaptations.get(character, {
            "approach": "standard",
            "messaging": "neutral"
        })


# Таблица связей профиль → адаптации
ADAPTATION_RULES = {
    "vark": {
        "Visual (V > 40%)": {
            "content": ["Инфографика", "Карты", "Таймлайны", "Схемы"],
            "media": "Видео с визуальными эффектами",
            "format": "70% визуал, 30% текст",
            "tools": ["Графики", "Диаграммы", "Иллюстрации"]
        },
        "Auditory (A > 40%)": {
            "content": ["Аудио-лекции", "Подкасты", "Дискуссии"],
            "media": "Аудио-тяжелые видео",
            "format": "Озвучка всего контента",
            "tools": ["TTS", "Аудио-фрагменты", "Звуковые эффекты"]
        },
        "Reading/Writing (R > 40%)": {
            "content": ["Статьи", "Конспекты", "Списки", "Цитаты"],
            "media": "Текст с иллюстрациями",
            "format": "70% текст, 30% визуал",
            "tools": ["Заметки", "Транскрипты", "PDF"]
        },
        "Kinesthetic (K > 40%)": {
            "content": ["Симуляции", "Игры", "Квизы", "Интерактив"],
            "media": "Интерактивные элементы",
            "format": "Практические задания",
            "tools": ["Drag-and-drop", "Ролевые игры", "Мини-квесты"]
        }
    },
    
    "attention": {
        "Alternating": {
            "duration": "5-7 минут на сегмент",
            "breaks": "Каждые 7-10 минут",
            "variety": "Частая смена активностей",
            "chunking": "Малые порции информации"
        },
        "Sustained": {
            "duration": "20-30 минут на тему",
            "breaks": "Каждые 25-30 минут",
            "variety": "Глубокое погружение",
            "chunking": "Большие блоки информации"
        },
        "Divided": {
            "duration": "Гибкая",
            "breaks": "По требованию",
            "variety": "Параллельные потоки",
            "chunking": "Множественные треки"
        }
    },
    
    "personality": {
        "Extrovert (E)": {
            "visual": "Яркие цвета, динамика",
            "social": "Групповые активности",
            "feedback": "Публичное признание"
        },
        "Introvert (I)": {
            "visual": "Спокойные тона",
            "social": "Индивидуальная работа",
            "feedback": "Личная обратная связь"
        },
        "Thinking (T)": {
            "tone": "Логичный, нейтральный",
            "tasks": "Аналитические",
            "feedback": "На основе фактов"
        },
        "Feeling (F)": {
            "tone": "Эмоциональный, теплый",
            "tasks": "Про людей и истории",
            "feedback": "Эмпатичная"
        }
    },
    
    "motivation": {
        "Extrinsic": {
            "rewards": "Баллы, бейджи, уровни",
            "feedback": "Похвала, достижения",
            "competition": "Лидерборды",
            "progression": "Видимый прогресс"
        },
        "Intrinsic": {
            "rewards": "Знания, инсайты",
            "feedback": "Фокус на понимании",
            "competition": "Нет",
            "progression": "Мастерство навыков"
        },
        "Autonomy need": {
            "choice": "Свобода выбора тем",
            "pacing": "Самостоятельный темп",
            "path": "Гибкий маршрут"
        },
        "Relatedness need": {
            "social": "Групповые задания",
            "sharing": "Обмен с друзьями",
            "community": "Форумы, чаты"
        }
    },
    
    "locus_of_control": {
        "Internal": {
            "feedback": "Фокус на усилиях и стратегии",
            "errors": "Возможности для обучения",
            "attribution": "Твои действия → результат"
        },
        "External": {
            "feedback": "Обучение контролю",
            "errors": "Пошаговая поддержка",
            "attribution": "Учим внутреннему контролю"
        }
    },
    
    "emotional_state": {
        "Optimal (Энергия 4-5, Нагрузка 1-2)": {
            "complexity": "Высокая",
            "volume": "Большой объём",
            "challenges": "Сложные задания"
        },
        "Good (Энергия 3-4, Нагрузка 2-3)": {
            "complexity": "Средняя",
            "volume": "Стандартный",
            "challenges": "Умеренные"
        },
        "Low Energy (Энергия 1-2, Нагрузка 4-5)": {
            "complexity": "Низкая",
            "volume": "Минимальный",
            "challenges": "Лёгкие",
            "breaks": "Частые",
            "games": "Вместо сложных заданий"
        }
    }
}


def generate_adaptation_summary(profile):
    """Генерирует текстовое описание адаптаций для ученика"""
    engine = AdaptiveLearningEngine(profile)
    adaptations = engine.get_lesson_adaptations({})
    
    summary = {
        "learning_style": _describe_vark(profile.get("vark_scores", {})),
        "attention_style": _describe_attention(profile.get("attention_type", {})),
        "personality_fit": _describe_personality(profile.get("personality_type", "")),
        "motivation_drivers": _describe_motivation(profile.get("motivation_type", {})),
        "control_perception": _describe_locus(profile.get("locus_of_control", {})),
        "current_state": _describe_emotional(profile.get("emotional_state", {})),
        "recommended_approach": _generate_recommendations(adaptations)
    }
    
    return summary

def _describe_vark(vark_scores):
    if not vark_scores:
        return "Стандартный подход"
    
    dominant = max(vark_scores, key=vark_scores.get)
    percentage = vark_scores[dominant]
    
    descriptions = {
        "V": f"Визуальный стиль ({percentage}%) - тебе помогают схемы, карты, иллюстрации",
        "A": f"Аудиальный стиль ({percentage}%) - тебе помогает озвучка и обсуждения",
        "R": f"Текстовый стиль ({percentage}%) - тебе помогают чтение и конспекты",
        "K": f"Кинестетический стиль ({percentage}%) - тебе помогают практика и интерактив"
    }
    
    return descriptions.get(dominant, "Сбалансированный стиль")

def _describe_attention(attention_data):
    att_type = attention_data.get("type", "selective")
    
    descriptions = {
        "alternating": "Ты лучше работаешь с короткими, разнообразными заданиями",
        "sustained": "Ты можешь долго концентрироваться на одной теме",
        "divided": "Ты легко работаешь с несколькими задачами одновременно",
        "selective": "Ты хорошо фокусируешься при правильной подаче"
    }
    
    return descriptions.get(att_type, "Стандартная концентрация")

def _describe_personality(personality_type):
    if not personality_type or len(personality_type) != 4:
        return "Универсальный подход"
    
    traits = []
    if "E" in personality_type:
        traits.append("экстраверт - любишь общение")
    else:
        traits.append("интроверт - ценишь размышления")
    
    if "S" in personality_type:
        traits.append("практичный - любишь факты")
    else:
        traits.append("интуитивный - любишь теории")
    
    if "T" in personality_type:
        traits.append("мыслитель - ценишь логику")
    else:
        traits.append("чувствующий - ценишь эмоции")
    
    if "J" in personality_type:
        traits.append("организованный - любишь планы")
    else:
        traits.append("гибкий - любишь спонтанность")
    
    return f"Ты {', '.join(traits)}"

def _describe_motivation(motivation_data):
    mot_type = motivation_data.get("type", "intrinsic")
    
    if mot_type == "intrinsic":
        return "Тебя мотивирует интерес и понимание"
    else:
        return "Тебя мотивируют достижения и признание"

def _describe_locus(locus_data):
    locus_type = locus_data.get("type", "balanced")
    
    descriptions = {
        "internal": "Ты веришь, что успех зависит от твоих усилий",
        "external": "Мы поможем тебе почувствовать контроль над обучением",
        "balanced": "Ты видишь баланс между усилиями и обстоятельствами"
    }
    
    return descriptions.get(locus_type, "Сбалансированное восприятие")

def _describe_emotional(emotional_data):
    state = emotional_data.get("state", "good")
    
    descriptions = {
        "optimal": "Ты в отличной форме! Готов к сложным заданиям",
        "good": "Ты в хорошем состоянии для стандартного урока",
        "moderate": "Тебе подойдёт спокойный темп и поддержка",
        "low_energy": "Сегодня лучше взять лёгкий формат с играми"
    }
    
    return descriptions.get(state, "Нормальное состояние")

def _generate_recommendations(adaptations):
    recommendations = []
    
    content_format = adaptations.get("content_format", {})
    if content_format.get("primary") == "visual":
        recommendations.append("📊 Больше инфографики и схем")
    elif content_format.get("primary") == "auditory":
        recommendations.append("🎧 Включена полная озвучка")
    elif content_format.get("primary") == "interactive":
        recommendations.append("🎮 Добавлены интерактивные задания")
    
    pacing = adaptations.get("pacing", {})
    if pacing.get("segment_duration") == "short":
        recommendations.append("⚡ Быстрая смена активностей")
    elif pacing.get("segment_duration") == "long":
        recommendations.append("📚 Глубокое погружение в темы")
    
    gamification = adaptations.get("gamification", {})
    if gamification.get("points"):
        recommendations.append("🏆 Система баллов и достижений")
    else:
        recommendations.append("🎯 Фокус на понимании и мастерстве")
    
    return recommendations if recommendations else ["Стандартный подход к обучению"]
