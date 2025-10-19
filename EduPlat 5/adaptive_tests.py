"""
Научно-обоснованные психологические тесты для адаптивного обучения
Based on:
- Teacher-student rapport & Instructional style preference
- Fleming VARK model (Visual, Auditory, Reading/Writing, Kinesthetic)
- Sohlberg & Mateer attention model
- Working Memory & Processing Speed assessment
- Jung/Eysenck personality dimensions
- Self-Determination Theory (Ryan & Deci)
- Rotter Locus of Control Scale
- PANAS (Positive and Negative Affect Schedule)
- Cognitive Load Theory
"""

# 1. Teaching Style Preference Test - какой учитель нравится
TEACHING_STYLE_TEST = {
    "id": "teaching_style",
    "title": "Какой учитель тебе больше нравится? 💬",
    "description": "Узнай, с каким стилем преподавания ты учишься лучше всего!",
    "duration": "2 мин",
    "scientific_basis": "Teacher Rapport",
    "icon": "fas fa-chalkboard-teacher",
    "questions": [
        {
            "question": "Представь, что учитель объясняет сложную тему. Тебе было бы круче, если он:",
            "answers": [
                {
                    "text": "⚡ Говорит быстро, энергично, с кучей примеров и шуток",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 0, "humorous": 2}
                },
                {
                    "text": "🧘 Объясняет спокойно, медленно, чётко и по порядку",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 1, "strict": 0, "humorous": 0}
                },
                {
                    "text": "💪 Поддерживает, хвалит, помогает поверить в себя",
                    "scores": {"energetic": 0, "calm": 0, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "📏 Строгий, требовательный, с чёткими правилами",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 0, "strict": 3, "humorous": 0}
                }
            ]
        },
        {
            "question": "Ты не понял тему. Идеальный учитель:",
            "answers": [
                {
                    "text": "😄 Пошутит, расскажет мем про эту тему, и ты всё поймёшь",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                },
                {
                    "text": "📝 Покажет пошаговую схему, таблицу или алгоритм",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 1, "strict": 1, "humorous": 0}
                },
                {
                    "text": "🤝 Сядет рядом, объяснит персонально, поможет разобраться",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "🎯 Даст дополнительное задание, чтобы ты сам разобрался",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 0, "strict": 2, "humorous": 0}
                }
            ]
        },
        {
            "question": "На уроке тебе нравится, когда:",
            "answers": [
                {
                    "text": "🎪 Весело, динамично, учитель постоянно меняет активности",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 0, "humorous": 2}
                },
                {
                    "text": "📚 Тихо, спокойно, можно сосредоточиться на учёбе",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 0, "strict": 1, "humorous": 0}
                },
                {
                    "text": "🌟 Учитель замечает твои успехи и хвалит",
                    "scores": {"energetic": 0, "calm": 0, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "⏰ Всё по расписанию, чёткие дедлайны, никакой воды",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 0, "strict": 3, "humorous": 0}
                }
            ]
        },
        {
            "question": "Если бы ты мог выбрать учителя для истории, это был бы:",
            "answers": [
                {
                    "text": "🎬 Учитель-актёр, который разыгрывает исторические сцены",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 1, "strict": 0, "humorous": 2}
                },
                {
                    "text": "🎓 Учитель-эксперт, который знает каждую деталь",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 0, "strict": 2, "humorous": 0}
                },
                {
                    "text": "❤️ Учитель-друг, который понимает и поддерживает",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 1}
                },
                {
                    "text": "😂 Учитель-комик, который превращает историю в стендап",
                    "scores": {"energetic": 2, "calm": 0, "supportive": 0, "strict": 0, "humorous": 3}
                }
            ]
        },
        {
            "question": "Тебе сделали замечание. Лучше, если учитель:",
            "answers": [
                {
                    "text": "🤗 Скажет это мягко и предложит, как исправить",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "📢 Скажет прямо и чётко, что не так",
                    "scores": {"energetic": 1, "calm": 1, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "😎 Пошутит, чтобы не было стыдно",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                },
                {
                    "text": "🤔 Объяснит спокойно, почему это важно",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 1, "strict": 1, "humorous": 0}
                }
            ]
        },
        {
            "question": "Как тебе удобнее получать обратную связь о домашке?",
            "answers": [
                {
                    "text": "🎉 Прилюдно похвалит за успехи перед всем классом",
                    "scores": {"energetic": 2, "calm": 0, "supportive": 2, "strict": 0, "humorous": 1}
                },
                {
                    "text": "📋 Напишет подробный комментарий, что сделано хорошо и что улучшить",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 1, "strict": 2, "humorous": 0}
                },
                {
                    "text": "💬 Поговорит лично, поддержит и направит",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "✨ Поставит оценку с эмодзи и мемом",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                }
            ]
        },
        {
            "question": "Во время объяснения новой темы идеальный учитель:",
            "answers": [
                {
                    "text": "🎬 Использует видео, анимации, интерактивные презентации",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 0, "humorous": 1}
                },
                {
                    "text": "📖 Диктует определения, даёт чёткую структуру материала",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "🤲 Спрашивает, что непонятно, готов повторить несколько раз",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "🎭 Рассказывает как историю со смешными деталями",
                    "scores": {"energetic": 2, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                }
            ]
        },
        {
            "question": "Какой темп урока тебе комфортен?",
            "answers": [
                {
                    "text": "⚡ Быстрый, много информации, сменяются активности",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 1, "humorous": 0}
                },
                {
                    "text": "🐢 Медленный, всё разжёвывают, никуда не торопятся",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 2, "strict": 0, "humorous": 0}
                },
                {
                    "text": "⏱️ Размеренный, чёткие временные блоки на каждую тему",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "🎪 Разный: то быстро и весело, то спокойно",
                    "scores": {"energetic": 2, "calm": 0, "supportive": 0, "strict": 0, "humorous": 2}
                }
            ]
        },
        {
            "question": "Если ты получил плохую оценку, учитель должен:",
            "answers": [
                {
                    "text": "💪 Поддержать, сказать что в следующий раз получится",
                    "scores": {"energetic": 0, "calm": 0, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "📊 Показать ошибки, дать план как улучшить результат",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 1, "strict": 2, "humorous": 0}
                },
                {
                    "text": "😄 Пошутить, чтобы не расстраиваться",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                },
                {
                    "text": "🎯 Дать дополнительные задания для отработки",
                    "scores": {"energetic": 1, "calm": 1, "supportive": 0, "strict": 3, "humorous": 0}
                }
            ]
        },
        {
            "question": "Какая атмосфера на уроке тебе нравится?",
            "answers": [
                {
                    "text": "🎊 Весёлая, живая, можно пошутить и посмеяться",
                    "scores": {"energetic": 2, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                },
                {
                    "text": "📚 Серьёзная, деловая, все сосредоточены на учёбе",
                    "scores": {"energetic": 0, "calm": 2, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "🤝 Дружелюбная, тёплая, как в семье",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 1}
                },
                {
                    "text": "⚡ Динамичная, активная, всегда что-то происходит",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 0, "humorous": 1}
                }
            ]
        },
        {
            "question": "Когда учитель объясняет сложное, тебе важно чтобы он:",
            "answers": [
                {
                    "text": "🎨 Показывал схемы, рисунки, графики",
                    "scores": {"energetic": 1, "calm": 2, "supportive": 1, "strict": 1, "humorous": 0}
                },
                {
                    "text": "💡 Приводил примеры из жизни, к которым можно прийти",
                    "scores": {"energetic": 2, "calm": 1, "supportive": 2, "strict": 0, "humorous": 1}
                },
                {
                    "text": "📝 Давал чёткий алгоритм действий пошагово",
                    "scores": {"energetic": 0, "calm": 3, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "😂 Придумывал смешные ассоциации и мнемоники",
                    "scores": {"energetic": 1, "calm": 0, "supportive": 1, "strict": 0, "humorous": 3}
                }
            ]
        },
        {
            "question": "Лучший способ мотивировать тебя учиться:",
            "answers": [
                {
                    "text": "⭐ Хвалить, отмечать даже маленькие успехи",
                    "scores": {"energetic": 0, "calm": 0, "supportive": 3, "strict": 0, "humorous": 0}
                },
                {
                    "text": "🏆 Ставить чёткие цели и награждать за достижения",
                    "scores": {"energetic": 1, "calm": 1, "supportive": 0, "strict": 3, "humorous": 0}
                },
                {
                    "text": "🎮 Делать обучение как игру с уровнями",
                    "scores": {"energetic": 3, "calm": 0, "supportive": 0, "strict": 0, "humorous": 2}
                },
                {
                    "text": "🤗 Верить в меня и показывать, что я могу больше",
                    "scores": {"energetic": 0, "calm": 1, "supportive": 3, "strict": 0, "humorous": 0}
                }
            ]
        }
    ]
}

# 2. VARK Learning Style Test - процентное распределение стилей
VARK_TEST = {
    "id": "vark_learning_style",
    "title": "Как ты лучше всего учишься? 🎯",
    "description": "Узнай свой уникальный стиль обучения за 2 минуты",
    "duration": "2 мин",
    "icon": "fas fa-lightbulb",
    "questions": [
        {
            "question": "Как тебе удобнее запоминать исторические даты?",
            "visual_text": "Представь, что завтра важная контрольная по истории...",
            "answers": [
                {
                    "text": "📊 Создаю яркую временную ленту с картинками",
                    "emoji": "🎨",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎧 Слушаю аудиолекции или проговариваю даты вслух",
                    "emoji": "🔊",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📝 Переписываю даты в тетрадь несколько раз",
                    "emoji": "✍️",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎮 Создаю карточки и играю в историческую викторину",
                    "emoji": "🎯",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Как ты изучаешь новый исторический период?",
            "visual_text": "Перед тобой тема 'Древний Египет'...",
            "answers": [
                {
                    "text": "🗺️ Смотрю карты, схемы пирамид, фотографии артефактов",
                    "emoji": "👁️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎙️ Слушаю документальные фильмы или подкасты об Египте",
                    "emoji": "🎧",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📚 Читаю учебник и делаю подробные конспекты",
                    "emoji": "📖",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🏗️ Строю макет пирамиды или разыгрываю сценку из жизни фараона",
                    "emoji": "🎭",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "На уроке учитель объясняет новую тему. Ты:",
            "visual_text": "Идёт урок истории...",
            "answers": [
                {
                    "text": "👀 Смотрю на доску, презентацию, графики",
                    "emoji": "📺",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "👂 Внимательно слушаю объяснения учителя",
                    "emoji": "🔉",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "✏️ Быстро записываю всё в тетрадь",
                    "emoji": "📝",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🙋 Участвую в обсуждении, задаю вопросы, двигаюсь",
                    "emoji": "💪",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Готовишься к экзамену. Что работает лучше всего?",
            "visual_text": "До экзамена 2 дня...",
            "answers": [
                {
                    "text": "🎨 Рисую mind-карты с цветными маркерами и стикерами",
                    "emoji": "🖍️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🗣️ Объясняю тему вслух другу или самому себе",
                    "emoji": "💬",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📋 Делаю шпаргалки с ключевыми фактами",
                    "emoji": "📄",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🚶 Хожу по комнате, жестикулирую, разыгрываю сценки",
                    "emoji": "🏃",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Как ты понимаешь сложные исторические концепции?",
            "visual_text": "Тема кажется сложной...",
            "answers": [
                {
                    "text": "📊 Ищу инфографику, схемы, визуальные объяснения",
                    "emoji": "📈",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎬 Смотрю видео-объяснения или слушаю лекции",
                    "emoji": "🎥",
                    "scores": {"V": 1, "A": 2, "R": 0, "K": 0}
                },
                {
                    "text": "📖 Читаю несколько источников и делаю выписки",
                    "emoji": "📚",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎯 Применяю на практике: создаю проект, модель, презентацию",
                    "emoji": "⚡",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Как ты запоминаешь имена исторических личностей?",
            "visual_text": "Нужно запомнить много имён...",
            "answers": [
                {
                    "text": "🖼️ Смотрю на портреты, связываю лицо и имя",
                    "emoji": "👑",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🔊 Произношу имена вслух несколько раз",
                    "emoji": "📢",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "✍️ Пишу список с кратким описанием каждого",
                    "emoji": "📃",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎭 Придумываю истории или ассоциации с движениями",
                    "emoji": "🎪",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Когда нужно выучить последовательность событий:",
            "visual_text": "Череда исторических событий...",
            "answers": [
                {
                    "text": "📅 Создаю визуальную временную шкалу с иллюстрациями",
                    "emoji": "🗓️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎵 Придумываю рифму или песенку с датами",
                    "emoji": "🎶",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📝 Пишу краткий план событий по пунктам",
                    "emoji": "📋",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎬 Разыгрываю сценку, показываю события руками",
                    "emoji": "🤚",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Как ты предпочитаешь получать инструкции к заданию?",
            "visual_text": "Учитель дает задание...",
            "answers": [
                {
                    "text": "📺 Показать на примере, схеме или видео",
                    "emoji": "🎬",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🗣️ Объяснить устно, можно задать уточняющие вопросы",
                    "emoji": "💬",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📄 Дать письменную инструкцию, которую можно перечитать",
                    "emoji": "📝",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🛠️ Сразу начать делать под руководством",
                    "emoji": "👐",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Если нужно запомнить географию (карты, страны):",
            "visual_text": "Изучаем историческую географию...",
            "answers": [
                {
                    "text": "🗺️ Смотрю на карты, атласы, выделяю цветами",
                    "emoji": "🌍",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎙️ Слушаю названия, проговариваю их",
                    "emoji": "📻",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📚 Записываю названия стран и столиц списком",
                    "emoji": "✍️",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "✂️ Вырезаю контуры стран, собираю пазлы",
                    "emoji": "🧩",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Лучший способ повторить материал перед уроком:",
            "visual_text": "Повторяем пройденное...",
            "answers": [
                {
                    "text": "👁️ Просматриваю свои яркие схемы и рисунки",
                    "emoji": "🖼️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🎧 Слушаю аудио-конспекты или пересказываю",
                    "emoji": "🔊",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📖 Перечитываю свои записи и конспекты",
                    "emoji": "📚",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎯 Решаю практические задачи, делаю упражнения",
                    "emoji": "💪",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Когда объясняют причинно-следственные связи:",
            "visual_text": "Почему произошло восстание?",
            "answers": [
                {
                    "text": "📊 Хочу увидеть схему 'причина → следствие' со стрелками",
                    "emoji": "➡️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "💬 Предпочитаю услышать объяснение и обсудить",
                    "emoji": "🗨️",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📝 Лучше прочитать описание и выписать главное",
                    "emoji": "📄",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎭 Разобрать на ролевой игре или симуляции",
                    "emoji": "🎪",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        },
        {
            "question": "Как ты лучше всего запоминаешь термины и определения?",
            "visual_text": "Новые исторические термины...",
            "answers": [
                {
                    "text": "🎨 Рисую символы или иконки для каждого термина",
                    "emoji": "🖍️",
                    "scores": {"V": 3, "A": 0, "R": 0, "K": 0}
                },
                {
                    "text": "🗣️ Проговариваю определения вслух много раз",
                    "emoji": "📣",
                    "scores": {"V": 0, "A": 3, "R": 0, "K": 0}
                },
                {
                    "text": "📚 Переписываю термины и их значения в словарик",
                    "emoji": "📓",
                    "scores": {"V": 0, "A": 0, "R": 3, "K": 0}
                },
                {
                    "text": "🎮 Создаю карточки и играю в угадайку с движениями",
                    "emoji": "🃏",
                    "scores": {"V": 0, "A": 0, "R": 0, "K": 3}
                }
            ]
        }
    ],
    "scoring_method": "percentage_distribution"
}

# 2. Attention Concentration Test - Sohlberg & Mateer model
ATTENTION_TEST = {
    "id": "attention_focus",
    "title": "Как ты концентрируешься? 🎯",
    "description": "Узнай свой тип внимания и концентрации",
    "duration": "2 мин",
    "icon": "fas fa-eye",
    "questions": [
        {
            "question": "Как тебе комфортнее работать с материалом?",
            "visual_text": "Представь идеальный урок...",
            "answers": [
                {
                    "text": "⚡ Быстрая смена коротких заданий (5-7 минут каждое)",
                    "scores": {"alternating": 3, "selective": 1, "sustained": 0, "divided": 1}
                },
                {
                    "text": "🎯 Фокус на одной теме 15-20 минут без переключений",
                    "scores": {"alternating": 0, "selective": 3, "sustained": 3, "divided": 0}
                },
                {
                    "text": "🔄 Могу делать несколько дел одновременно (слушать и писать)",
                    "scores": {"alternating": 1, "selective": 0, "sustained": 0, "divided": 3}
                },
                {
                    "text": "📚 Долгий сюжетный формат с постепенным погружением (30+ минут)",
                    "scores": {"alternating": 0, "selective": 2, "sustained": 3, "divided": 0}
                }
            ]
        },
        {
            "question": "Когда вокруг шумно, ты:",
            "visual_text": "В классе немного шумно...",
            "answers": [
                {
                    "text": "😵 Сильно отвлекаюсь, нужна тишина",
                    "scores": {"alternating": 0, "selective": 0, "sustained": 1, "divided": 0}
                },
                {
                    "text": "🎧 Могу сконцентрироваться, если очень постараюсь",
                    "scores": {"alternating": 1, "selective": 2, "sustained": 2, "divided": 1}
                },
                {
                    "text": "😎 Легко игнорирую шум и фокусируюсь на задаче",
                    "scores": {"alternating": 1, "selective": 3, "sustained": 2, "divided": 1}
                },
                {
                    "text": "🎵 Мне даже помогает фоновый шум",
                    "scores": {"alternating": 2, "selective": 1, "sustained": 0, "divided": 3}
                }
            ]
        },
        {
            "question": "Длинное видео или статья - как смотришь/читаешь?",
            "visual_text": "30-минутный документальный фильм...",
            "answers": [
                {
                    "text": "⏸️ Разбиваю на части, делаю паузы каждые 5-10 минут",
                    "scores": {"alternating": 3, "selective": 1, "sustained": 0, "divided": 0}
                },
                {
                    "text": "▶️ Смотрю/читаю до конца без перерывов",
                    "scores": {"alternating": 0, "selective": 2, "sustained": 3, "divided": 0}
                },
                {
                    "text": "⏩ Ускоряю или пролистываю, выбираю главное",
                    "scores": {"alternating": 2, "selective": 3, "sustained": 0, "divided": 1}
                },
                {
                    "text": "📱 Смотрю и одновременно делаю заметки или рисую",
                    "scores": {"alternating": 0, "selective": 0, "sustained": 1, "divided": 3}
                }
            ]
        },
        {
            "question": "Как ты реагируешь на новые задания?",
            "visual_text": "Учитель даёт новое задание...",
            "answers": [
                {
                    "text": "🚀 Быстро переключаюсь, люблю разнообразие",
                    "scores": {"alternating": 3, "selective": 1, "sustained": 0, "divided": 2}
                },
                {
                    "text": "🔍 Сначала заканчиваю предыдущее, потом начинаю новое",
                    "scores": {"alternating": 0, "selective": 3, "sustained": 3, "divided": 0}
                },
                {
                    "text": "⏱️ Мне нужно время, чтобы настроиться на новую задачу",
                    "scores": {"alternating": 0, "selective": 1, "sustained": 2, "divided": 0}
                },
                {
                    "text": "🎯 Могу держать в голове несколько заданий сразу",
                    "scores": {"alternating": 1, "selective": 0, "sustained": 0, "divided": 3}
                }
            ]
        },
        {
            "question": "Твой идеальный темп урока:",
            "visual_text": "Какой урок тебе нравится больше?",
            "answers": [
                {
                    "text": "⚡ Динамичный, с частой сменой активностей",
                    "scores": {"alternating": 3, "selective": 0, "sustained": 0, "divided": 2}
                },
                {
                    "text": "📖 Спокойный, последовательный, без спешки",
                    "scores": {"alternating": 0, "selective": 2, "sustained": 3, "divided": 0}
                },
                {
                    "text": "🎢 Средний темп с периодическими ускорениями",
                    "scores": {"alternating": 2, "selective": 2, "sustained": 1, "divided": 1}
                },
                {
                    "text": "🌪️ Интенсивный, много информации и задач одновременно",
                    "scores": {"alternating": 1, "selective": 0, "sustained": 0, "divided": 3}
                }
            ]
        },
        {
            "question": "Когда выполняешь домашку, ты обычно:",
            "visual_text": "Сел делать уроки...",
            "answers": [
                {
                    "text": "📝 Делаю каждый предмет отдельно, с перерывами между ними",
                    "scores": {"alternating": 3, "selective": 2, "sustained": 1, "divided": 0}
                },
                {
                    "text": "🎯 Начинаю с одного предмета и делаю до конца",
                    "scores": {"alternating": 0, "selective": 3, "sustained": 3, "divided": 0}
                },
                {
                    "text": "🔄 Переключаюсь между предметами, когда надоест",
                    "scores": {"alternating": 3, "selective": 0, "sustained": 0, "divided": 1}
                },
                {
                    "text": "⚙️ Делаю несколько заданий параллельно",
                    "scores": {"alternating": 1, "selective": 0, "sustained": 0, "divided": 3}
                }
            ]
        },
        {
            "question": "Как долго ты можешь фокусироваться на одной задаче?",
            "visual_text": "Сложное задание по истории...",
            "answers": [
                {
                    "text": "⏱️ 5-10 минут, потом нужна смена активности",
                    "scores": {"alternating": 3, "selective": 0, "sustained": 0, "divided": 1}
                },
                {
                    "text": "⏰ 15-30 минут, если задача интересная",
                    "scores": {"alternating": 1, "selective": 3, "sustained": 2, "divided": 0}
                },
                {
                    "text": "⏳ Больше 30 минут, могу погрузиться надолго",
                    "scores": {"alternating": 0, "selective": 2, "sustained": 3, "divided": 0}
                },
                {
                    "text": "🔀 Зависит от задачи, могу и параллельно работать",
                    "scores": {"alternating": 2, "selective": 0, "sustained": 0, "divided": 3}
                }
            ]
        },
        {
            "question": "Как ты воспринимаешь информацию на уроке?",
            "visual_text": "Идёт объяснение новой темы...",
            "answers": [
                {
                    "text": "👂 Внимательно слушаю, но только ключевые моменты",
                    "scores": {"alternating": 2, "selective": 3, "sustained": 1, "divided": 0}
                },
                {
                    "text": "📝 Слушаю всё от начала до конца и записываю",
                    "scores": {"alternating": 0, "selective": 2, "sustained": 3, "divided": 0}
                },
                {
                    "text": "🎯 Слушаю и одновременно думаю о своих примерах",
                    "scores": {"alternating": 1, "selective": 1, "sustained": 1, "divided": 3}
                },
                {
                    "text": "⚡ Быстро схватываю суть и переключаюсь на своё",
                    "scores": {"alternating": 3, "selective": 1, "sustained": 0, "divided": 2}
                }
            ]
        }
    ],
    "scoring_method": "dominant_type"
}

# 3. Jung/Eysenck Personality Test - игровой формат
PERSONALITY_DIMENSIONS_TEST = {
    "id": "personality_traits",
    "title": "Кто ты в истории? 👑",
    "description": "Узнай свой психологический тип через историческую призму",
    "duration": "2 мин",
    "icon": "fas fa-crown",
    "questions": [
        {
            "question": "Если бы ты был героем истории, ты бы скорее:",
            "visual_text": "Представь себя в древнем мире...",
            "answers": [
                {
                    "text": "⚔️ Собрал большую армию и завоевал новые земли",
                    "scores": {"E": 3, "S": 2, "T": 2, "J": 2}
                },
                {
                    "text": "📚 Создал великую библиотеку и изучал науки",
                    "scores": {"E": 0, "S": 1, "T": 3, "J": 2}
                },
                {
                    "text": "🎨 Построил прекрасные храмы и памятники",
                    "scores": {"E": 1, "S": 3, "T": 0, "J": 3}
                },
                {
                    "text": "🌍 Отправился в опасное путешествие за открытиями",
                    "scores": {"E": 2, "S": 0, "T": 1, "J": 0}
                }
            ]
        },
        {
            "question": "В важном историческом событии ты:",
            "visual_text": "Решается судьба твоей страны...",
            "answers": [
                {
                    "text": "🗣️ Вдохновляешь людей речами и ведёшь за собой",
                    "scores": {"E": 3, "S": 1, "T": 0, "J": 2}
                },
                {
                    "text": "🤔 Анализируешь ситуацию и разрабатываешь план",
                    "scores": {"E": 0, "S": 1, "T": 3, "J": 3}
                },
                {
                    "text": "❤️ Помогаешь людям и поддерживаешь их",
                    "scores": {"E": 1, "S": 3, "T": 0, "J": 1}
                },
                {
                    "text": "💡 Придумываешь неожиданное креативное решение",
                    "scores": {"E": 1, "S": 0, "T": 2, "J": 0}
                }
            ]
        },
        {
            "question": "Как ты принимаешь важные решения?",
            "visual_text": "Тебе нужно сделать выбор...",
            "answers": [
                {
                    "text": "🎲 Полагаюсь на интуицию и предчувствия",
                    "scores": {"E": 1, "S": 0, "T": 0, "J": 0}
                },
                {
                    "text": "📊 Изучаю факты и делаю логические выводы",
                    "scores": {"E": 0, "S": 1, "T": 3, "J": 3}
                },
                {
                    "text": "💭 Думаю о том, как это повлияет на людей",
                    "scores": {"E": 1, "S": 3, "T": 0, "J": 1}
                },
                {
                    "text": "👥 Советуюсь с другими и ищу компромисс",
                    "scores": {"E": 3, "S": 2, "T": 1, "J": 2}
                }
            ]
        },
        {
            "question": "Твой стиль работы над проектом:",
            "visual_text": "Групповой исторический проект...",
            "answers": [
                {
                    "text": "📋 Составляю чёткий план и следую ему",
                    "scores": {"E": 1, "S": 2, "T": 2, "J": 3}
                },
                {
                    "text": "🎨 Импровизирую и адаптируюсь по ходу дела",
                    "scores": {"E": 2, "S": 0, "T": 0, "J": 0}
                },
                {
                    "text": "🤝 Координирую команду и делегирую задачи",
                    "scores": {"E": 3, "S": 1, "T": 1, "J": 2}
                },
                {
                    "text": "🔬 Углубляюсь в исследование самостоятельно",
                    "scores": {"E": 0, "S": 1, "T": 3, "J": 1}
                }
            ]
        },
        {
            "question": "Откуда ты черпаешь энергию для учёбы?",
            "visual_text": "Что тебя заряжает?",
            "answers": [
                {
                    "text": "👥 От общения с одноклассниками и обсуждений",
                    "scores": {"E": 3, "S": 2, "T": 0, "J": 1}
                },
                {
                    "text": "📖 От спокойного изучения материала в одиночестве",
                    "scores": {"E": 0, "S": 1, "T": 2, "J": 2}
                },
                {
                    "text": "🎯 От решения интересных задач и головоломок",
                    "scores": {"E": 0, "S": 0, "T": 3, "J": 1}
                },
                {
                    "text": "✨ От новых открытий и неожиданных фактов",
                    "scores": {"E": 1, "S": 0, "T": 1, "J": 0}
                }
            ]
        }
    ],
    "scoring_method": "dimension_scores",
    "dimensions": ["E-I", "N-S", "T-F", "J-P"]
}

# 4. Self-Determination Theory Motivation Test
MOTIVATION_TEST = {
    "id": "motivation_type",
    "title": "Что тебя мотивирует? 🔥",
    "description": "Узнай свой тип мотивации к обучению",
    "duration": "2 мин",
    "icon": "fas fa-rocket",
    "questions": [
        {
            "question": "Почему ты учишь историю?",
            "visual_text": "Подумай честно...",
            "answers": [
                {
                    "text": "🏆 Хочу получать хорошие оценки и похвалу",
                    "scores": {"intrinsic": 0, "extrinsic": 3, "autonomy": 0, "competence": 1, "relatedness": 1}
                },
                {
                    "text": "💡 Мне искренне интересно узнавать о прошлом",
                    "scores": {"intrinsic": 3, "extrinsic": 0, "autonomy": 2, "competence": 1, "relatedness": 0}
                },
                {
                    "text": "🎯 Хочу стать экспертом и чувствовать себя компетентным",
                    "scores": {"intrinsic": 2, "extrinsic": 0, "autonomy": 1, "competence": 3, "relatedness": 0}
                },
                {
                    "text": "👥 Нравится обсуждать исторические темы с друзьями",
                    "scores": {"intrinsic": 1, "extrinsic": 0, "autonomy": 0, "competence": 0, "relatedness": 3}
                }
            ]
        },
        {
            "question": "Когда ты доволен своим обучением?",
            "visual_text": "Что приносит удовлетворение?",
            "answers": [
                {
                    "text": "⭐ Когда получаю высокую оценку или приз",
                    "scores": {"intrinsic": 0, "extrinsic": 3, "autonomy": 0, "competence": 1, "relatedness": 0}
                },
                {
                    "text": "🧩 Когда понимаю сложную тему или делаю открытие",
                    "scores": {"intrinsic": 3, "extrinsic": 0, "autonomy": 1, "competence": 3, "relatedness": 0}
                },
                {
                    "text": "🗝️ Когда могу учиться по своему плану и выбирать темы",
                    "scores": {"intrinsic": 2, "extrinsic": 0, "autonomy": 3, "competence": 1, "relatedness": 0}
                },
                {
                    "text": "🤝 Когда меня признают одноклассники и учитель",
                    "scores": {"intrinsic": 0, "extrinsic": 2, "autonomy": 0, "competence": 1, "relatedness": 3}
                }
            ]
        },
        {
            "question": "Что помогает тебе продолжать учиться, когда трудно?",
            "visual_text": "Материал кажется сложным...",
            "answers": [
                {
                    "text": "📊 Думаю о том, что это повлияет на мои оценки",
                    "scores": {"intrinsic": 0, "extrinsic": 3, "autonomy": 0, "competence": 0, "relatedness": 0}
                },
                {
                    "text": "🎯 Чувствую, что становлюсь умнее и способнее",
                    "scores": {"intrinsic": 2, "extrinsic": 0, "autonomy": 1, "competence": 3, "relatedness": 0}
                },
                {
                    "text": "🔍 Интересно разобраться и найти ответ",
                    "scores": {"intrinsic": 3, "extrinsic": 0, "autonomy": 2, "competence": 2, "relatedness": 0}
                },
                {
                    "text": "💪 Не хочу подвести команду или учителя",
                    "scores": {"intrinsic": 0, "extrinsic": 1, "autonomy": 0, "competence": 0, "relatedness": 3}
                }
            ]
        },
        {
            "question": "Твой идеальный формат обучения:",
            "visual_text": "Как тебе комфортнее?",
            "answers": [
                {
                    "text": "🏅 С чёткими целями, уровнями и наградами",
                    "scores": {"intrinsic": 0, "extrinsic": 3, "autonomy": 0, "competence": 2, "relatedness": 0}
                },
                {
                    "text": "🗺️ Исследовать темы по своему интересу",
                    "scores": {"intrinsic": 3, "extrinsic": 0, "autonomy": 3, "competence": 1, "relatedness": 0}
                },
                {
                    "text": "📈 С возможностью видеть свой прогресс и рост",
                    "scores": {"intrinsic": 1, "extrinsic": 1, "autonomy": 1, "competence": 3, "relatedness": 0}
                },
                {
                    "text": "👫 В группе с друзьями и общими проектами",
                    "scores": {"intrinsic": 1, "extrinsic": 0, "autonomy": 0, "competence": 0, "relatedness": 3}
                }
            ]
        },
        {
            "question": "Когда ты выбираешь задание:",
            "visual_text": "Есть выбор между заданиями...",
            "answers": [
                {
                    "text": "✅ Выбираю то, за которое дают больше баллов",
                    "scores": {"intrinsic": 0, "extrinsic": 3, "autonomy": 1, "competence": 0, "relatedness": 0}
                },
                {
                    "text": "💫 Выбираю самое интересное и необычное",
                    "scores": {"intrinsic": 3, "extrinsic": 0, "autonomy": 3, "competence": 0, "relatedness": 0}
                },
                {
                    "text": "🎯 Выбираю то, что поможет мне вырасти",
                    "scores": {"intrinsic": 2, "extrinsic": 0, "autonomy": 2, "competence": 3, "relatedness": 0}
                },
                {
                    "text": "👥 Выбираю то же, что и мои друзья",
                    "scores": {"intrinsic": 0, "extrinsic": 0, "autonomy": 0, "competence": 0, "relatedness": 3}
                }
            ]
        }
    ],
    "scoring_method": "multi_dimension"
}

# 5. Locus of Control Test - Rotter adapted for teens
LOCUS_CONTROL_TEST = {
    "id": "locus_of_control",
    "title": "Кто управляет твоим успехом? 🎮",
    "description": "Узнай, как ты воспринимаешь контроль над учёбой",
    "duration": "2 мин",
    "icon": "fas fa-gamepad",
    "questions": [
        {
            "question": "Если ты получил плохую оценку, это потому что:",
            "visual_text": "Контрольная работа...",
            "answers": [
                {
                    "text": "📚 Я недостаточно подготовился",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "😕 Задания были слишком сложными",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "🤔 Нужно изменить свой метод подготовки",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "😤 Мне просто не повезло",
                    "scores": {"internal": 0, "external": 3}
                }
            ]
        },
        {
            "question": "Твой успех в учёбе зависит от:",
            "visual_text": "Что важнее всего?",
            "answers": [
                {
                    "text": "💪 Моих усилий и старания",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "🍀 Удачи и обстоятельств",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "👨‍🏫 Качества учителя и его отношения ко мне",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "🧠 Моих способностей и навыков",
                    "scores": {"internal": 3, "external": 0}
                }
            ]
        },
        {
            "question": "Когда не получается понять тему:",
            "visual_text": "Материал непонятен...",
            "answers": [
                {
                    "text": "🔄 Пробую другие способы объяснения сам",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "🤷 Значит, это не для меня",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "✊ Занимаюсь больше, пока не пойму",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "⏰ Жду, когда учитель объяснит по-другому",
                    "scores": {"internal": 0, "external": 3}
                }
            ]
        },
        {
            "question": "Хорошие оценки - это результат:",
            "visual_text": "Отлично написал работу!",
            "answers": [
                {
                    "text": "📖 Моей качественной подготовки",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "🎲 Удачно подобранных вопросов",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "🎯 Моего понимания материала",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "😊 Хорошего настроения учителя",
                    "scores": {"internal": 0, "external": 3}
                }
            ]
        },
        {
            "question": "Чтобы стать лучше в истории, нужно:",
            "visual_text": "Как улучшить результаты?",
            "answers": [
                {
                    "text": "💡 Найти свой эффективный метод обучения",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "🤞 Надеяться на более лёгкие темы",
                    "scores": {"internal": 0, "external": 3}
                },
                {
                    "text": "📊 Анализировать ошибки и работать над ними",
                    "scores": {"internal": 3, "external": 0}
                },
                {
                    "text": "🎁 Найти хорошего репетитора",
                    "scores": {"internal": 1, "external": 2}
                }
            ]
        }
    ],
    "scoring_method": "balance_scale"
}

# 6. Emotional State & Cognitive Energy Test - PANAS + Cognitive Load (МОЛОДЁЖНЫЙ СТИЛЬ)
EMOTIONAL_ENERGY_TEST = {
    "id": "emotional_state",
    "title": "Как ты себя чувствуешь? 😊",
    "description": "Проверь своё эмоциональное состояние перед уроком",
    "duration": "1 мин",
    "icon": "fas fa-heart",
    "questions": [
        {
            "question": "Как ты себя чувствуешь прямо сейчас?",
            "type": "horizontal_emoji",
            "answers": [
                {
                    "text": "😃",
                    "key_word": "Заряженный",
                    "emoji": "😃",
                    "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}
                },
                {
                    "text": "🙂",
                    "key_word": "Вайбово",
                    "emoji": "🙂",
                    "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}
                },
                {
                    "text": "😐",
                    "key_word": "Норм",
                    "emoji": "😐",
                    "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}
                },
                {
                    "text": "😔",
                    "key_word": "На минусе",
                    "emoji": "😔",
                    "scores": {"positive_affect": 1, "negative_affect": 3, "energy": 2, "cognitive_load": 4}
                },
                {
                    "text": "😫",
                    "key_word": "Слил вайб",
                    "emoji": "😫",
                    "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}
                }
            ]
        },
        {
            "question": "Твоя концентрация:",
            "type": "horizontal_scale",
            "answers": [
                {
                    "text": "🎯",
                    "key_word": "Сигма-фокус",
                    "emoji": "🎯",
                    "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 5, "cognitive_load": 1}
                },
                {
                    "text": "✅",
                    "key_word": "Зашло",
                    "emoji": "✅",
                    "scores": {"positive_affect": 3, "negative_affect": 0, "energy": 4, "cognitive_load": 2}
                },
                {
                    "text": "🤔",
                    "key_word": "Так себе",
                    "emoji": "🤔",
                    "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}
                },
                {
                    "text": "😵‍💫",
                    "key_word": "Уплыл",
                    "emoji": "😵‍💫",
                    "scores": {"positive_affect": 1, "negative_affect": 3, "energy": 2, "cognitive_load": 4}
                },
                {
                    "text": "🌀",
                    "key_word": "Не вдупляю",
                    "emoji": "🌀",
                    "scores": {"positive_affect": 0, "negative_affect": 4, "energy": 1, "cognitive_load": 5}
                }
            ]
        },
        {
            "question": "Какое у тебя сейчас настроение?",
            "type": "horizontal_mood",
            "answers": [
                {
                    "text": "🎉",
                    "key_word": "Хайпово",
                    "emoji": "🎉",
                    "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}
                },
                {
                    "text": "😌",
                    "key_word": "Чиллово",
                    "emoji": "😌",
                    "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}
                },
                {
                    "text": "😶",
                    "key_word": "Пофиг",
                    "emoji": "😶",
                    "scores": {"positive_affect": 2, "negative_affect": 1, "energy": 3, "cognitive_load": 3}
                },
                {
                    "text": "😰",
                    "key_word": "Стремно",
                    "emoji": "😰",
                    "scores": {"positive_affect": 1, "negative_affect": 4, "energy": 2, "cognitive_load": 4}
                },
                {
                    "text": "😣",
                    "key_word": "Кринж",
                    "emoji": "😣",
                    "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}
                }
            ]
        },
        {
            "question": "Насколько сейчас вайб учиться?",
            "type": "scale_0_10",
            "answers": [
                {"text": "0", "key_word": "0", "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}},
                {"text": "1", "key_word": "1", "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}},
                {"text": "2", "key_word": "2", "scores": {"positive_affect": 1, "negative_affect": 4, "energy": 2, "cognitive_load": 4}},
                {"text": "3", "key_word": "3", "scores": {"positive_affect": 1, "negative_affect": 4, "energy": 2, "cognitive_load": 4}},
                {"text": "4", "key_word": "4", "scores": {"positive_affect": 2, "negative_affect": 3, "energy": 2, "cognitive_load": 4}},
                {"text": "5", "key_word": "5", "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}},
                {"text": "6", "key_word": "6", "scores": {"positive_affect": 3, "negative_affect": 1, "energy": 3, "cognitive_load": 3}},
                {"text": "7", "key_word": "7", "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}},
                {"text": "8", "key_word": "8", "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}},
                {"text": "9", "key_word": "9", "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}},
                {"text": "10", "key_word": "10", "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}}
            ]
        },
        {
            "question": "Что у тебя сейчас в голове?",
            "type": "horizontal_clarity",
            "answers": [
                {
                    "text": "💡",
                    "key_word": "Всё ясно",
                    "emoji": "💡",
                    "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 5, "cognitive_load": 1}
                },
                {
                    "text": "✨",
                    "key_word": "Катит",
                    "emoji": "✨",
                    "scores": {"positive_affect": 3, "negative_affect": 0, "energy": 4, "cognitive_load": 2}
                },
                {
                    "text": "🌫️",
                    "key_word": "Мутно",
                    "emoji": "🌫️",
                    "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}
                },
                {
                    "text": "😵",
                    "key_word": "Запутался",
                    "emoji": "😵",
                    "scores": {"positive_affect": 1, "negative_affect": 3, "energy": 2, "cognitive_load": 4}
                },
                {
                    "text": "🌀",
                    "key_word": "Каша",
                    "emoji": "🌀",
                    "scores": {"positive_affect": 0, "negative_affect": 4, "energy": 1, "cognitive_load": 5}
                }
            ]
        },
        {
            "question": "Оцени тревожность от 1 до 10",
            "type": "scale_1_10",
            "answers": [
                {"text": "1", "key_word": "1", "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}},
                {"text": "2", "key_word": "2", "scores": {"positive_affect": 4, "negative_affect": 1, "energy": 4, "cognitive_load": 2}},
                {"text": "3", "key_word": "3", "scores": {"positive_affect": 4, "negative_affect": 1, "energy": 4, "cognitive_load": 2}},
                {"text": "4", "key_word": "4", "scores": {"positive_affect": 3, "negative_affect": 2, "energy": 3, "cognitive_load": 3}},
                {"text": "5", "key_word": "5", "scores": {"positive_affect": 2, "negative_affect": 3, "energy": 3, "cognitive_load": 3}},
                {"text": "6", "key_word": "6", "scores": {"positive_affect": 2, "negative_affect": 3, "energy": 3, "cognitive_load": 3}},
                {"text": "7", "key_word": "7", "scores": {"positive_affect": 1, "negative_affect": 4, "energy": 2, "cognitive_load": 4}},
                {"text": "8", "key_word": "8", "scores": {"positive_affect": 1, "negative_affect": 4, "energy": 2, "cognitive_load": 4}},
                {"text": "9", "key_word": "9", "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}},
                {"text": "10", "key_word": "10", "scores": {"positive_affect": 0, "negative_affect": 5, "energy": 1, "cognitive_load": 5}}
            ]
        },
        {
            "question": "Насколько ты бодр?",
            "type": "scale_1_10_energy",
            "answers": [
                {"text": "1", "key_word": "1", "scores": {"positive_affect": 0, "negative_affect": 4, "energy": 1, "cognitive_load": 5}},
                {"text": "2", "key_word": "2", "scores": {"positive_affect": 1, "negative_affect": 3, "energy": 2, "cognitive_load": 4}},
                {"text": "3", "key_word": "3", "scores": {"positive_affect": 1, "negative_affect": 3, "energy": 2, "cognitive_load": 4}},
                {"text": "4", "key_word": "4", "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}},
                {"text": "5", "key_word": "5", "scores": {"positive_affect": 2, "negative_affect": 2, "energy": 3, "cognitive_load": 3}},
                {"text": "6", "key_word": "6", "scores": {"positive_affect": 3, "negative_affect": 1, "energy": 3, "cognitive_load": 3}},
                {"text": "7", "key_word": "7", "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}},
                {"text": "8", "key_word": "8", "scores": {"positive_affect": 4, "negative_affect": 0, "energy": 4, "cognitive_load": 2}},
                {"text": "9", "key_word": "9", "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}},
                {"text": "10", "key_word": "10", "scores": {"positive_affect": 5, "negative_affect": 0, "energy": 5, "cognitive_load": 1}}
            ]
        }
    ],
    "scoring_method": "state_assessment"
}

# Все тесты в одном словаре для удобного доступа
# 7. Cognitive Abilities Test - память, логика, скорость
COGNITIVE_ABILITIES_TEST = {
    "id": "cognitive_abilities",
    "title": "Как работает твой мозг? 🧠",
    "description": "Проверь свою память, логику и скорость мышления в игровой форме!",
    "duration": "2 мин",
    "scientific_basis": "Working Memory & Processing",
    "icon": "fas fa-brain",
    "questions": [
        {
            "question": "Учитель быстро диктует: 'Египет, Греция, Рим, Персия, Вавилон'. Что ты делаешь?",
            "answers": [
                {
                    "text": "✅ Легко запомнил все пять, готов повторить",
                    "scores": {"memory": 3, "logic": 1, "speed": 2}
                },
                {
                    "text": "🤔 Запомнил 3-4, остальное смутно помню",
                    "scores": {"memory": 2, "logic": 1, "speed": 1}
                },
                {
                    "text": "📝 Записываю, иначе забуду",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                },
                {
                    "text": "😅 Запомнил только первое и последнее",
                    "scores": {"memory": 1, "logic": 1, "speed": 1}
                }
            ]
        },
        {
            "question": "Задачка: Если Цезарь родился раньше Августа, а Нерон позже Августа, кто самый старший?",
            "answers": [
                {
                    "text": "⚡ Сразу понял - Цезарь!",
                    "scores": {"memory": 1, "logic": 3, "speed": 3}
                },
                {
                    "text": "🤓 Нарисовал схему, понял - Цезарь",
                    "scores": {"memory": 1, "logic": 3, "speed": 1}
                },
                {
                    "text": "🤔 Подумал минуту - вроде Цезарь",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                },
                {
                    "text": "😵 Запутался, надо перечитать",
                    "scores": {"memory": 1, "logic": 1, "speed": 1}
                }
            ]
        },
        {
            "question": "Игра 'Найди лишнее': Пирамида, Сфинкс, Колизей, Мумия. Что лишнее?",
            "answers": [
                {
                    "text": "🚀 Колизей! Это Рим, остальное Египет",
                    "scores": {"memory": 2, "logic": 3, "speed": 3}
                },
                {
                    "text": "📚 Погуглил - точно Колизей",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                },
                {
                    "text": "🤷 Не уверен, может Мумия?",
                    "scores": {"memory": 1, "logic": 1, "speed": 1}
                },
                {
                    "text": "⏰ Нужно время подумать",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                }
            ]
        },
        {
            "question": "Тест на скорость: быстро посчитай сколько букв 'А' в слове 'КЛЕОПАТРА'",
            "answers": [
                {
                    "text": "💨 Две! Считал на автомате",
                    "scores": {"memory": 1, "logic": 1, "speed": 3}
                },
                {
                    "text": "✋ Две, но пересчитал пальцами",
                    "scores": {"memory": 1, "logic": 2, "speed": 2}
                },
                {
                    "text": "📝 Записал слово, потом посчитал",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                },
                {
                    "text": "😅 Сбился, начал сначала",
                    "scores": {"memory": 1, "logic": 1, "speed": 1}
                }
            ]
        },
        {
            "question": "Закономерность: 1900, 1910, 1920, ?. Какое число дальше?",
            "answers": [
                {
                    "text": "⚡ 1930! Прибавляем по 10",
                    "scores": {"memory": 1, "logic": 3, "speed": 3}
                },
                {
                    "text": "🎯 1930, но подумал немного",
                    "scores": {"memory": 1, "logic": 3, "speed": 2}
                },
                {
                    "text": "🤔 Вроде 1930... или 1940?",
                    "scores": {"memory": 1, "logic": 2, "speed": 1}
                },
                {
                    "text": "❓ Не вижу закономерности",
                    "scores": {"memory": 1, "logic": 1, "speed": 1}
                }
            ]
        }
    ]
}

# 8. Smeshariki Character Test - игровой психотип через персонажей
SMESHARIKI_TEST = {
    "id": "smeshariki",
    "title": "Кто ты из Смешариков? 🎈",
    "description": "Узнай, какой персонаж Смешариков больше всего похож на тебя!",
    "duration": "2 мин",
    "scientific_basis": "Игровая психотипология через архетипы персонажей",
    "icon": "fas fa-smile-beam",
    "questions": [
        {
            "question": "Как ты обычно проводишь свободное время?",
            "visual_text": "Представь, что у тебя выходной день...",
            "answers": [
                {
                    "text": "🏃 Бегаю, прыгаю, придумываю приключения!",
                    "scores": {"krosh": 3, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "💅 Забочусь о себе, навожу красоту, общаюсь с друзьями",
                    "scores": {"krosh": 0, "nyusha": 3, "losyash": 0, "sovunya": 1, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "📚 Читаю книги, узнаю что-то новое, провожу эксперименты",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 1, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🧹 Навожу порядок, делаю полезные дела, помогаю близким",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 3, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🎨 Рисую, пишу стихи, мечтаю о красивом",
                    "scores": {"krosh": 0, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 3}
                }
            ]
        },
        {
            "question": "Что ты делаешь, если возникла проблема?",
            "visual_text": "Сложная ситуация...",
            "answers": [
                {
                    "text": "⚡ Действую сразу! Пробую разные варианты, не сижу на месте",
                    "scores": {"krosh": 3, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "😢 Переживаю, иногда плачу, но потом беру себя в руки",
                    "scores": {"krosh": 0, "nyusha": 3, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 1}
                },
                {
                    "text": "🔬 Анализирую ситуацию, ищу логическое решение",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 1, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "📋 Составляю план действий, действую по порядку",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 1, "sovunya": 3, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "💭 Думаю, переживаю в себе, ищу поддержку у друзей",
                    "scores": {"krosh": 0, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 3, "barash": 2}
                }
            ]
        },
        {
            "question": "Твои друзья говорят, что ты:",
            "visual_text": "Какой ты в глазах друзей?",
            "answers": [
                {
                    "text": "😄 Весёлый и энергичный, с тобой всегда интересно!",
                    "scores": {"krosh": 3, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "✨ Яркий и обаятельный, любишь внимание",
                    "scores": {"krosh": 1, "nyusha": 3, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🧠 Умный и эрудированный, знаешь ответы на все вопросы",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 1, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🤝 Надёжный и заботливый, всегда поможешь",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 3, "ezhik": 1, "barash": 0}
                },
                {
                    "text": "🎭 Чувствительный и творческий, понимаешь других",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 3}
                }
            ]
        },
        {
            "question": "Что тебя больше всего радует?",
            "visual_text": "Что делает тебя счастливым?",
            "answers": [
                {
                    "text": "🎢 Новые приключения и активные игры!",
                    "scores": {"krosh": 3, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "💖 Комплименты, подарки, внимание от друзей",
                    "scores": {"krosh": 0, "nyusha": 3, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 1}
                },
                {
                    "text": "🔍 Открытия, новые знания, разгаданные загадки",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "✅ Когда всё сделано, всё на своих местах и все довольны",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 3, "ezhik": 1, "barash": 0}
                },
                {
                    "text": "🌅 Красота природы, музыка, искусство, мечты",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 3}
                }
            ]
        },
        {
            "question": "Как ты относишься к новым людям?",
            "visual_text": "В классе новенький...",
            "answers": [
                {
                    "text": "🤗 Сразу подхожу, знакомлюсь, зову играть!",
                    "scores": {"krosh": 3, "nyusha": 2, "losyash": 0, "sovunya": 1, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "💃 Жду, когда заметят меня, потом начинаю общаться",
                    "scores": {"krosh": 1, "nyusha": 3, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🤔 Наблюдаю, изучаю, потом решаю — подходить или нет",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 1, "ezhik": 1, "barash": 0}
                },
                {
                    "text": "😊 Помогаю освоиться, показываю где что, рассказываю правила",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 3, "ezhik": 1, "barash": 0}
                },
                {
                    "text": "😳 Стесняюсь, жду пока сам подойдёт или друзья познакомят",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 3, "barash": 2}
                }
            ]
        },
        {
            "question": "Твоё любимое занятие на уроках:",
            "visual_text": "Что нравится в школе?",
            "answers": [
                {
                    "text": "🎯 Активные игры, викторины, соревнования!",
                    "scores": {"krosh": 3, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "🎨 Творческие проекты, презентации, выступления",
                    "scores": {"krosh": 0, "nyusha": 3, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 1}
                },
                {
                    "text": "🧪 Эксперименты, сложные задачи, исследования",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 3, "sovunya": 0, "ezhik": 0, "barash": 0}
                },
                {
                    "text": "📝 Когда всё понятно объяснено и есть чёткий план работы",
                    "scores": {"krosh": 0, "nyusha": 0, "losyash": 1, "sovunya": 3, "ezhik": 1, "barash": 0}
                },
                {
                    "text": "📖 Литература, музыка, рисование — всё красивое и душевное",
                    "scores": {"krosh": 0, "nyusha": 1, "losyash": 0, "sovunya": 0, "ezhik": 2, "barash": 3}
                }
            ]
        }
    ],
    "scoring_method": "character_archetype"
}

# 9. Temperament Test - Eysenck model (детская адаптация через сюжеты)
TEMPERAMENT_TEST = {
    "id": "temperament",
    "title": "Какой у тебя темперамент? 🎭",
    "description": "Узнай свой тип характера через весёлые ситуации!",
    "duration": "2 мин",
    "scientific_basis": "Eysenck Temperament Model",
    "icon": "fas fa-theater-masks",
    "questions": [
        {
            "question": "На перемене друзья зовут играть в футбол. Ты:",
            "visual_text": "Что ты делаешь на перемене?",
            "answers": [
                {
                    "text": "⚽ Ура! Первый бегу на поле, кричу 'Я капитан!'",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "😊 Да, пойду, но сначала дам другим выбрать команды",
                    "scores": {"extraversion": 2, "stability": 3}
                },
                {
                    "text": "📚 Нет, лучше дочитаю книгу в классе",
                    "scores": {"extraversion": 0, "stability": 3}
                },
                {
                    "text": "😰 Хотел бы, но вдруг не попаду по мячу... лучше посмотрю",
                    "scores": {"extraversion": 0, "stability": 0}
                }
            ]
        },
        {
            "question": "Учитель вызвал к доске. Твоя реакция:",
            "visual_text": "Ты у доски перед всем классом...",
            "answers": [
                {
                    "text": "🎤 Классно! Люблю отвечать перед всеми",
                    "scores": {"extraversion": 3, "stability": 3}
                },
                {
                    "text": "⚡ Выхожу быстро, отвечаю энергично, но немного волнуюсь",
                    "scores": {"extraversion": 3, "stability": 1}
                },
                {
                    "text": "🤔 Иду спокойно, отвечаю по делу без эмоций",
                    "scores": {"extraversion": 1, "stability": 3}
                },
                {
                    "text": "😨 Сердце колотится, ноги трясутся, голос дрожит",
                    "scores": {"extraversion": 0, "stability": 0}
                }
            ]
        },
        {
            "question": "Ты получил двойку по контрольной. Что делаешь?",
            "visual_text": "Неожиданная двойка...",
            "answers": [
                {
                    "text": "🔥 Злюсь! Сразу иду к учителю спорить и доказывать",
                    "scores": {"extraversion": 3, "stability": 0}
                },
                {
                    "text": "😎 Ну и ладно, исправлю! Позову друзей гулять, отвлекусь",
                    "scores": {"extraversion": 3, "stability": 3}
                },
                {
                    "text": "😔 Расстроюсь, но тихо... буду переживать весь день",
                    "scores": {"extraversion": 0, "stability": 0}
                },
                {
                    "text": "📝 Спокойно проанализирую ошибки и подготовлюсь лучше",
                    "scores": {"extraversion": 1, "stability": 3}
                }
            ]
        },
        {
            "question": "Новый ученик пришёл в класс. Ты:",
            "visual_text": "В вашем классе новенький...",
            "answers": [
                {
                    "text": "🤗 Первый подхожу, знакомлюсь, показываю школу",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "😬 Хочу подойти, но стесняюсь... вдруг он не захочет общаться?",
                    "scores": {"extraversion": 1, "stability": 0}
                },
                {
                    "text": "🙂 Улыбнусь, скажу 'привет', но близко знакомиться не буду",
                    "scores": {"extraversion": 1, "stability": 3}
                },
                {
                    "text": "🎉 Сразу зову его в свою компанию, весело рассказываю про всех",
                    "scores": {"extraversion": 3, "stability": 2}
                }
            ]
        },
        {
            "question": "Твой любимый день рождения — это когда:",
            "visual_text": "Как ты празднуешь день рождения?",
            "answers": [
                {
                    "text": "🎊 Огромная вечеринка! Музыка, игры, куча гостей, веселье до упаду",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "🍕 Позову друзей, но немного — 3-4 человека, спокойно посидим",
                    "scores": {"extraversion": 1, "stability": 3}
                },
                {
                    "text": "🏠 Лучше дома с семьёй, тихо, без шума и большого количества людей",
                    "scores": {"extraversion": 0, "stability": 3}
                },
                {
                    "text": "😰 Не люблю дни рождения... столько внимания, неловко как-то",
                    "scores": {"extraversion": 0, "stability": 0}
                }
            ]
        },
        {
            "question": "Экскурсия в музей. Как ты себя ведёшь?",
            "visual_text": "Ты в музее с классом...",
            "answers": [
                {
                    "text": "💬 Активно обсуждаю с друзьями, задаю вопросы гиду, шучу",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "🔥 Быстро надоедает! Хочу быстрее уйти, начинаю баловаться",
                    "scores": {"extraversion": 3, "stability": 0}
                },
                {
                    "text": "🎧 Тихо слушаю аудиогид, рассматриваю экспонаты сам по себе",
                    "scores": {"extraversion": 0, "stability": 3}
                },
                {
                    "text": "😞 Устал быстро, хочу домой, но боюсь сказать учителю",
                    "scores": {"extraversion": 0, "stability": 0}
                }
            ]
        },
        {
            "question": "Как ты реагируешь на неожиданные изменения планов?",
            "visual_text": "Планы внезапно поменялись...",
            "answers": [
                {
                    "text": "😄 Отлично! Люблю сюрпризы и новые приключения",
                    "scores": {"extraversion": 3, "stability": 3}
                },
                {
                    "text": "😬 Не нравится... я уже настроился на другое",
                    "scores": {"extraversion": 1, "stability": 0}
                },
                {
                    "text": "🤷 Ну ладно, адаптируюсь спокойно",
                    "scores": {"extraversion": 1, "stability": 3}
                },
                {
                    "text": "🔥 Взрываюсь! Почему нельзя было предупредить заранее?",
                    "scores": {"extraversion": 2, "stability": 0}
                }
            ]
        },
        {
            "question": "Ты остался один дома на весь день. Что делаешь?",
            "visual_text": "Целый день в одиночестве...",
            "answers": [
                {
                    "text": "📱 Сразу звоню друзьям, зову к себе или иду к ним",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "😰 Скучно и немного страшно... весь день жду когда вернутся",
                    "scores": {"extraversion": 1, "stability": 0}
                },
                {
                    "text": "😊 Кайф! Наконец-то можно заняться своими делами в тишине",
                    "scores": {"extraversion": 0, "stability": 3}
                },
                {
                    "text": "🎮 Играю, смотрю видео, потом всё-таки позвоню кому-нибудь",
                    "scores": {"extraversion": 2, "stability": 2}
                }
            ]
        },
        {
            "question": "Как ты справляешься со стрессом перед важным событием?",
            "visual_text": "Завтра важный день...",
            "answers": [
                {
                    "text": "😎 Не парюсь! Как-нибудь будет, всё получится",
                    "scores": {"extraversion": 2, "stability": 3}
                },
                {
                    "text": "💪 Беспокоюсь, но активно готовлюсь, делаю, общаюсь",
                    "scores": {"extraversion": 3, "stability": 1}
                },
                {
                    "text": "😰 Очень переживаю, не могу уснуть, всё время думаю об этом",
                    "scores": {"extraversion": 0, "stability": 0}
                },
                {
                    "text": "📋 Спокойно планирую, проверяю всё по списку",
                    "scores": {"extraversion": 1, "stability": 3}
                }
            ]
        },
        {
            "question": "На уроке физкультуры нужно выбрать вид спорта:",
            "visual_text": "Выбираем активность...",
            "answers": [
                {
                    "text": "⚽ Командные игры! Футбол, баскетбол — с друзьями веселее",
                    "scores": {"extraversion": 3, "stability": 2}
                },
                {
                    "text": "🏃 Бег или плавание — сам за себя, никто не подведёт",
                    "scores": {"extraversion": 0, "stability": 3}
                },
                {
                    "text": "🎯 Активные игры интересны, но боюсь не справиться",
                    "scores": {"extraversion": 2, "stability": 0}
                },
                {
                    "text": "🧘 Йога или растяжка — спокойно и без суеты",
                    "scores": {"extraversion": 0, "stability": 3}
                }
            ]
        },
        {
            "question": "Как ты ведёшь себя в конфликте с одноклассником?",
            "visual_text": "Возник спор...",
            "answers": [
                {
                    "text": "🗣️ Сразу высказываю всё что думаю, активно отстаиваю свою позицию",
                    "scores": {"extraversion": 3, "stability": 0}
                },
                {
                    "text": "🤝 Спокойно объясняю свою точку зрения, ищу компромисс",
                    "scores": {"extraversion": 2, "stability": 3}
                },
                {
                    "text": "😔 Молчу, переживаю внутри, потом долго думаю об этом",
                    "scores": {"extraversion": 0, "stability": 0}
                },
                {
                    "text": "😤 Обижаюсь и не разговариваю... пусть первый подойдёт",
                    "scores": {"extraversion": 1, "stability": 0}
                }
            ]
        }
    ],
    "scoring_method": "eysenck_dimensions"
}

# Порядок тестов согласно оригинальному промпту:
# 1. Teaching Style → 2. VARK → 3. Attention → 4. Cognitive → 5. Smeshariki
# 6. Temperament → 7. Personality → 8. Motivation → 9. Locus of Control
# 10. Emotional State (recurring)
from collections import OrderedDict

ADAPTIVE_TESTS = OrderedDict([
    ("teaching_style", TEACHING_STYLE_TEST),
    ("vark_learning_style", VARK_TEST),
    ("attention_focus", ATTENTION_TEST),
    ("cognitive_abilities", COGNITIVE_ABILITIES_TEST),
    ("smeshariki", SMESHARIKI_TEST),
    ("temperament", TEMPERAMENT_TEST),
    ("personality_traits", PERSONALITY_DIMENSIONS_TEST),
    ("motivation_type", MOTIVATION_TEST),
    ("locus_of_control", LOCUS_CONTROL_TEST),
    ("emotional_state", EMOTIONAL_ENERGY_TEST)
])

def calculate_vark_scores(answers):
    """Calculate VARK percentage distribution"""
    scores = {"V": 0, "A": 0, "R": 0, "K": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    total = sum(scores.values())
    if total == 0:
        return {"V": 25, "A": 25, "R": 25, "K": 25}
    
    percentages = {key: round((value / total) * 100) for key, value in scores.items()}
    
    # Adjust to ensure sum is exactly 100%
    diff = 100 - sum(percentages.values())
    if diff != 0:
        max_key = max(percentages, key=percentages.get)
        percentages[max_key] += diff
    
    return percentages

def calculate_attention_type(answers):
    """Calculate dominant attention type"""
    scores = {"alternating": 0, "selective": 0, "sustained": 0, "divided": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    dominant = max(scores, key=scores.get)
    return {
        "type": dominant,
        "scores": scores,
        "percentage": round((scores[dominant] / sum(scores.values())) * 100) if sum(scores.values()) > 0 else 25
    }

def calculate_personality_dimensions(answers):
    """Calculate Jung/Eysenck dimensions"""
    scores = {"E": 0, "S": 0, "T": 0, "J": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    # Determine position on each dimension
    dimensions = {
        "EI": "E" if scores["E"] >= 8 else "I",  # Extroversion vs Introversion
        "NS": "S" if scores["S"] >= 8 else "N",  # Sensing vs Intuition
        "TF": "T" if scores["T"] >= 8 else "F",  # Thinking vs Feeling
        "JP": "J" if scores["J"] >= 8 else "P"   # Judging vs Perceiving
    }
    
    personality_type = dimensions["EI"] + dimensions["NS"] + dimensions["TF"] + dimensions["JP"]
    
    return {
        "type": personality_type,
        "dimensions": dimensions,
        "scores": scores
    }

def calculate_motivation_profile(answers):
    """Calculate motivation profile"""
    scores = {"intrinsic": 0, "extrinsic": 0, "autonomy": 0, "competence": 0, "relatedness": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    dominant_motivation = "intrinsic" if scores["intrinsic"] > scores["extrinsic"] else "extrinsic"
    
    return {
        "type": dominant_motivation,
        "needs": {
            "autonomy": scores["autonomy"],
            "competence": scores["competence"],
            "relatedness": scores["relatedness"]
        },
        "scores": scores
    }

def calculate_locus_of_control(answers):
    """Calculate locus of control balance"""
    scores = {"internal": 0, "external": 0}
    
    for answer in answers:
        scores["internal"] += answer.get("internal", 0)
        scores["external"] += answer.get("external", 0)
    
    total = scores["internal"] + scores["external"]
    internal_percentage = round((scores["internal"] / total) * 100) if total > 0 else 50
    
    if internal_percentage >= 70:
        locus_type = "internal"
    elif internal_percentage <= 30:
        locus_type = "external"
    else:
        locus_type = "balanced"
    
    return {
        "type": locus_type,
        "internal_percentage": internal_percentage,
        "external_percentage": 100 - internal_percentage
    }

def calculate_emotional_state(answers):
    """Calculate emotional state and cognitive capacity"""
    scores = {"positive_affect": 0, "negative_affect": 0, "energy": 0, "cognitive_load": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    # Average scores
    count = len(answers)
    avg_scores = {key: round(value / count, 1) for key, value in scores.items()}
    
    # Determine state
    if avg_scores["energy"] >= 4 and avg_scores["cognitive_load"] <= 2:
        state = "optimal"
    elif avg_scores["energy"] >= 3 and avg_scores["cognitive_load"] <= 3:
        state = "good"
    elif avg_scores["energy"] >= 2:
        state = "moderate"
    else:
        state = "low_energy"
    
    return {
        "state": state,
        "energy_level": avg_scores["energy"],
        "cognitive_load": avg_scores["cognitive_load"],
        "positive_affect": avg_scores["positive_affect"],
        "negative_affect": avg_scores["negative_affect"]
    }

def calculate_teaching_style(answers):
    """Calculate preferred teaching style"""
    scores = {"energetic": 0, "calm": 0, "supportive": 0, "strict": 0, "humorous": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    # Find dominant style
    max_score = max(scores.values())
    dominant_styles = [style for style, score in scores.items() if score == max_score]
    
    # Map styles to readable labels
    style_labels = {
        "energetic": "Энергичный и динамичный",
        "calm": "Спокойный и структурированный",
        "supportive": "Поддерживающий и мотивирующий",
        "strict": "Строгий и требовательный",
        "humorous": "С юмором и легкостью"
    }
    
    return {
        "dominant_style": dominant_styles[0],
        "label": style_labels[dominant_styles[0]],
        "scores": scores
    }

def calculate_cognitive_abilities(answers):
    """Calculate cognitive abilities profile"""
    scores = {"memory": 0, "logic": 0, "speed": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    # Normalize to percentage
    total = sum(scores.values())
    if total == 0:
        return {"memory": 33, "logic": 33, "speed": 33, "profile": "balanced"}
    
    percentages = {key: round((value / total) * 100) for key, value in scores.items()}
    
    # Determine profile
    max_score = max(percentages.values())
    if percentages["memory"] == max_score:
        profile = "memory_strong"
    elif percentages["logic"] == max_score:
        profile = "logic_strong"
    elif percentages["speed"] == max_score:
        profile = "speed_strong"
    else:
        profile = "balanced"
    
    return {
        "memory": percentages["memory"],
        "logic": percentages["logic"],
        "speed": percentages["speed"],
        "profile": profile
    }

def calculate_temperament(answers):
    """Calculate temperament using Eysenck dimensions (Extraversion + Stability)"""
    scores = {"extraversion": 0, "stability": 0}
    
    for answer in answers:
        scores["extraversion"] += answer.get("extraversion", 0)
        scores["stability"] += answer.get("stability", 0)
    
    # Максимальные баллы: 6 вопросов * 3 балла = 18
    # Определяем тип темперамента
    extraversion_high = scores["extraversion"] >= 9  # больше половины
    stability_high = scores["stability"] >= 9
    
    if extraversion_high and stability_high:
        temperament_type = "Сангвиник"  # Экстраверт + Стабильный
        icon = "😊"
        description = "Весёлый, общительный, оптимистичный"
    elif extraversion_high and not stability_high:
        temperament_type = "Холерик"  # Экстраверт + Нестабильный
        icon = "🔥"
        description = "Энергичный, импульсивный, эмоциональный"
    elif not extraversion_high and stability_high:
        temperament_type = "Флегматик"  # Интроверт + Стабильный
        icon = "🧘"
        description = "Спокойный, уравновешенный, вдумчивый"
    else:
        temperament_type = "Меланхолик"  # Интроверт + Нестабильный
        icon = "🎨"
        description = "Чувствительный, глубокий, осторожный"
    
    return {
        "type": temperament_type,
        "icon": icon,
        "description": description,
        "extraversion": scores["extraversion"],
        "stability": scores["stability"],
        "extraversion_percentage": round((scores["extraversion"] / 18) * 100),
        "stability_percentage": round((scores["stability"] / 18) * 100)
    }

def calculate_smeshariki(answers):
    """Calculate Smeshariki character match"""
    scores = {"krosh": 0, "nyusha": 0, "losyash": 0, "sovunya": 0, "ezhik": 0, "barash": 0}
    
    for answer in answers:
        for key in scores:
            scores[key] += answer.get(key, 0)
    
    # Определяем доминирующего персонажа
    max_score = max(scores.values())
    dominant_character = max(scores, key=scores.get)
    
    # Описания персонажей
    character_profiles = {
        "krosh": {
            "name": "Крош",
            "icon": "🐰",
            "description": "Энергичный и веселый! Любишь приключения и активные игры",
            "traits": "Энергия, оптимизм, любопытство"
        },
        "nyusha": {
            "name": "Нюша",
            "icon": "🐷",
            "description": "Яркая и обаятельная! Любишь быть в центре внимания",
            "traits": "Эмоциональность, общительность, стиль"
        },
        "losyash": {
            "name": "Лосяш",
            "icon": "🦌",
            "description": "Умный и любознательный! Обожаешь науку и эксперименты",
            "traits": "Интеллект, аналитика, эрудиция"
        },
        "sovunya": {
            "name": "Совунья",
            "icon": "🦉",
            "description": "Заботливая и организованная! Всегда готова помочь",
            "traits": "Ответственность, забота, порядок"
        },
        "ezhik": {
            "name": "Ёжик",
            "icon": "🦔",
            "description": "Чувствительный и творческий! Тонко чувствуешь красоту",
            "traits": "Чувствительность, скромность, творчество"
        },
        "barash": {
            "name": "Бараш",
            "icon": "🐏",
            "description": "Мечтательный и поэтичный! Видишь мир по-особенному",
            "traits": "Мечтательность, романтика, глубина"
        }
    }
    
    profile = character_profiles[dominant_character]
    
    return {
        "character": dominant_character,
        "name": profile["name"],
        "icon": profile["icon"],
        "description": profile["description"],
        "traits": profile["traits"],
        "scores": scores,
        "max_score": max_score
    }
