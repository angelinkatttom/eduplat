# Digital Avatar Service for Educational Platform
# D-ID for talking video generation from static images

import os
import json
from typing import Dict
from did_service import DIDService

class AvatarService:
    """Service for managing digital avatars with speech and visualization generation"""
    
    def __init__(self):
        self.did_service = DIDService()
        # Wikipedia/Wikimedia Commons изображения (реальные исторические фото)
        self.available_avatars = {
            # Урок 1: Зачем изучать историю?
            "lesson_1_herodotus": {
                "name": "Геродот",
                "description": "Отец истории, первый систематизировал прошлое",
                "image": "https://upload.wikimedia.org/wikipedia/commons/0/01/Herodotus-bust-noBG.png",
                "voice_style": "authoritative",
                "personality": "Мудрый исследователь, который изучал разные народы и культуры",
                "themes": ["история", "исторический источник", "древний мир"]
            },
            "lesson_1_thucydides": {
                "name": "Фукидид",
                "description": "Историк античной Греции",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/Thucydides-bust-cutout_ROM.jpg/330px-Thucydides-bust-cutout_ROM.jpg",
                "voice_style": "analytical",
                "personality": "Историк-аналитик, первый научный историк",
                "themes": ["история", "античная греция"]
            },
            "lesson_1_tacitus": {
                "name": "Тацит",
                "description": "Древнеримский историк",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c7/Gaius_Cornelius_Tacitus.jpg/330px-Gaius_Cornelius_Tacitus.jpg",
                "voice_style": "eloquent",
                "personality": "Великий историк Древнего Рима",
                "themes": ["история", "древний рим"]
            },
            "lesson_1_lomonosov": {
                "name": "Ломоносов",
                "description": "Первый русский историк и учёный",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Lomonosov_by_Miusov.jpg/330px-Lomonosov_by_Miusov.jpg",
                "voice_style": "scholarly",
                "personality": "Русский гений науки и истории",
                "themes": ["история", "русская наука", "всеобщая история"]
            },
            "lesson_1_archaeologist": {
                "name": "Археолог",
                "description": "Собиратель древних источников",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Flinders_Petrie.jpg/330px-Flinders_Petrie.jpg",
                "voice_style": "curious",
                "personality": "Исследователь прошлого через артефакты",
                "themes": ["археология", "раскопки", "находки"]
            },
            
            # Урок 2: Древнейшие люди
            "lesson_2_australopithecus": {
                "name": "Австралопитек",
                "description": "Один из первых человекообразных существ",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Australopithecus_afarensis_adult_male_-_head_model_-_Smithsonian_Museum_of_Natural_History_-_2012-05-17.jpg/330px-Australopithecus_afarensis_adult_male_-_head_model_-_Smithsonian_Museum_of_Natural_History_-_2012-05-17.jpg",
                "voice_style": "primitive",
                "personality": "Предок человека, начало эволюции",
                "themes": ["древнейшие люди", "эволюция"]
            },
            "lesson_2_pithecanthropus": {
                "name": "Питекантроп",
                "description": "Древнейший человек",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Homo_erectus_reconstruction.jpg/330px-Homo_erectus_reconstruction.jpg",
                "voice_style": "primitive",
                "personality": "Прямоходящий предок человека",
                "themes": ["древнейшие люди", "эволюция"]
            },
            "lesson_2_neanderthal": {
                "name": "Неандерталец",
                "description": "Следующий этап развития человека",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6c/Neanderthal_man.jpg/330px-Neanderthal_man.jpg",
                "voice_style": "primitive",
                "personality": "Близкий родственник современного человека",
                "themes": ["древнейшие люди", "эволюция"]
            },
            "lesson_2_primitive_hunter": {
                "name": "Первобытный охотник",
                "description": "Представитель племени",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "primitive",
                "personality": "Охотник и защитник рода",
                "themes": ["первобытное общество", "охота"]
            },
            "lesson_2_archaeologist": {
                "name": "Археолог",
                "description": "Исследователь стоянок древнего человека",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Flinders_Petrie.jpg/330px-Flinders_Petrie.jpg",
                "voice_style": "curious",
                "personality": "Исследователь прошлого через артефакты",
                "themes": ["археология", "раскопки", "находки"]
            },
            
            # Урок 3: Первобытные охотники и собиратели
            "lesson_3_primitive_hunter": {
                "name": "Первобытный охотник",
                "description": "Добытчик и защитник рода",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "primitive",
                "personality": "Охотник и защитник рода",
                "themes": ["первобытное общество", "охота"]
            },
            "lesson_3_gatherer": {
                "name": "Собиратель",
                "description": "Собиратель плодов и корней",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Paleolithic_art.jpg/330px-Paleolithic_art.jpg",
                "voice_style": "primitive",
                "personality": "Собиратель пищи для племени",
                "themes": ["первобытное общество", "собирательство"]
            },
            "lesson_3_stone_master": {
                "name": "Каменный мастер",
                "description": "Изготовитель орудий труда",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Stone_tools.jpg/330px-Stone_tools.jpg",
                "voice_style": "primitive",
                "personality": "Мастер по изготовлению орудий",
                "themes": ["первобытное общество", "ремесло"]
            },
            "lesson_3_primitive_artist": {
                "name": "Первобытный художник",
                "description": "Автор наскальных рисунков",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "primitive",
                "personality": "Художник и шаман племени",
                "themes": ["первобытное искусство", "наскальная живопись"]
            },
            "lesson_3_tribe_member": {
                "name": "Член племени",
                "description": "Участник общинной жизни",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Paleolithic_art.jpg/330px-Paleolithic_art.jpg",
                "voice_style": "primitive",
                "personality": "Участник общинной жизни",
                "themes": ["первобытное общество", "община"]
            },
            
            # Урок 4: Верования и искусство первобытных людей
            "lesson_4_shaman": {
                "name": "Шаман",
                "description": "Хранитель духовных традиций и верований",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "mystical",
                "personality": "Духовный лидер племени",
                "themes": ["первобытные верования", "шаманизм"]
            },
            "lesson_4_primitive_artist": {
                "name": "Первобытный художник",
                "description": "Создатель пещерных рисунков",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "artistic",
                "personality": "Художник и шаман племени",
                "themes": ["первобытное искусство", "наскальная живопись"]
            },
            "lesson_4_sculptor": {
                "name": "Скульптор",
                "description": "Автор фигурок «праматерей»",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Venus_of_Willendorf.jpg/330px-Venus_of_Willendorf.jpg",
                "voice_style": "artistic",
                "personality": "Создатель ритуальных фигурок",
                "themes": ["первобытное искусство", "скульптура"]
            },
            "lesson_4_cave_dweller": {
                "name": "Пещерный житель",
                "description": "Участник обрядов",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Paleolithic_art.jpg/330px-Paleolithic_art.jpg",
                "voice_style": "primitive",
                "personality": "Участник обрядов и церемоний",
                "themes": ["первобытные обряды", "пещерная жизнь"]
            },
            "lesson_4_ancient_priest": {
                "name": "Жрец древности",
                "description": "Прообраз духовных лидеров",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Cave_painting_at_Lascaux.jpg/330px-Cave_painting_at_Lascaux.jpg",
                "voice_style": "mystical",
                "personality": "Духовный лидер и хранитель традиций",
                "themes": ["первобытные верования", "духовность"]
            },
            
            # Урок 5: Возникновение земледелия, скотоводства и ремесла
            "lesson_5_farmer": {
                "name": "Земледелец",
                "description": "Основатель производящего хозяйства",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Neolithic_farmer.jpg/330px-Neolithic_farmer.jpg",
                "voice_style": "practical",
                "personality": "Основатель земледелия",
                "themes": ["земледелие", "неолит"]
            },
            "lesson_5_shepherd": {
                "name": "Пастух",
                "description": "Первый скотовод",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Shepherd_with_sheep.jpg/330px-Shepherd_with_sheep.jpg",
                "voice_style": "practical",
                "personality": "Первый скотовод",
                "themes": ["скотоводство", "неолит"]
            },
            "lesson_5_blacksmith": {
                "name": "Кузнец",
                "description": "Ремесленник древности",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Blacksmith_at_work.jpg/330px-Blacksmith_at_work.jpg",
                "voice_style": "practical",
                "personality": "Мастер по металлу",
                "themes": ["ремесло", "металлургия"]
            },
            "lesson_5_potter": {
                "name": "Гончар",
                "description": "Создатель первых сосудов",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Potter_at_work.jpg/330px-Potter_at_work.jpg",
                "voice_style": "practical",
                "personality": "Мастер по глине",
                "themes": ["ремесло", "гончарство"]
            },
            "lesson_5_gatherer": {
                "name": "Собиратель",
                "description": "Человек старого образа жизни",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Paleolithic_art.jpg/330px-Paleolithic_art.jpg",
                "voice_style": "primitive",
                "personality": "Собиратель пищи для племени",
                "themes": ["первобытное общество", "собирательство"]
            },
            
            # Урок 6: Повторение и обобщение по теме «История Древнего мира. Первобытное общество»
            "lesson_6_archaeologist": {
                "name": "Археолог",
                "description": "Исследователь древних стоянок",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Flinders_Petrie.jpg/330px-Flinders_Petrie.jpg",
                "voice_style": "curious",
                "personality": "Исследователь прошлого через артефакты",
                "themes": ["археология", "раскопки", "находки"]
            },
            "lesson_6_primitive_man": {
                "name": "Первобытный человек",
                "description": "Собиратель и охотник",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Paleolithic_art.jpg/330px-Paleolithic_art.jpg",
                "voice_style": "primitive",
                "personality": "Представитель первобытного общества",
                "themes": ["первобытное общество", "охота", "собирательство"]
            },
            "lesson_6_farmer": {
                "name": "Земледелец",
                "description": "Житель неолита",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Neolithic_farmer.jpg/330px-Neolithic_farmer.jpg",
                "voice_style": "practical",
                "personality": "Основатель земледелия",
                "themes": ["земледелие", "неолит"]
            },
            "lesson_6_blacksmith": {
                "name": "Кузнец",
                "description": "Символ ремесла",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Blacksmith_at_work.jpg/330px-Blacksmith_at_work.jpg",
                "voice_style": "practical",
                "personality": "Мастер по металлу",
                "themes": ["ремесло", "металлургия"]
            },
            "lesson_6_historian": {
                "name": "Историк",
                "description": "Толкователь древних находок",
                "image": "https://upload.wikimedia.org/wikipedia/commons/0/01/Herodotus-bust-noBG.png",
                "voice_style": "scholarly",
                "personality": "Исследователь прошлого",
                "themes": ["история", "исследования"]
            },
            
            # Урок 7: Древний мир: понятие, хронологические рамки, карта
            "lesson_7_ancient_scribe": {
                "name": "Летописец древности",
                "description": "Хранитель знаний о времени",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_scribe.jpg/330px-Ancient_scribe.jpg",
                "voice_style": "scholarly",
                "personality": "Хранитель знаний о времени",
                "themes": ["древний мир", "летописание"]
            },
            "lesson_7_herodotus": {
                "name": "Геродот",
                "description": "Систематизатор древнего мира",
                "image": "https://upload.wikimedia.org/wikipedia/commons/0/01/Herodotus-bust-noBG.png",
                "voice_style": "authoritative",
                "personality": "Мудрый исследователь, который изучал разные народы и культуры",
                "themes": ["история", "исторический источник", "древний мир"]
            },
            "lesson_7_manetho": {
                "name": "Манефон",
                "description": "Египетский жрец-летописец",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_priest.jpg/330px-Ancient_Egyptian_priest.jpg",
                "voice_style": "mystical",
                "personality": "Египетский жрец и историк",
                "themes": ["древний египет", "летописание"]
            },
            "lesson_7_varro": {
                "name": "Варрон",
                "description": "Римский учёный",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Roman_scholar.jpg/330px-Ancient_Roman_scholar.jpg",
                "voice_style": "scholarly",
                "personality": "Римский учёный и энциклопедист",
                "themes": ["древний рим", "наука"]
            },
            "lesson_7_lomonosov": {
                "name": "Ломоносов",
                "description": "Создатель первых трудов по всеобщей истории в России",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Lomonosov_by_Miusov.jpg/330px-Lomonosov_by_Miusov.jpg",
                "voice_style": "scholarly",
                "personality": "Русский гений науки и истории",
                "themes": ["история", "русская наука", "всеобщая история"]
            },
            
            # Урок 8: Возникновение Древнеегипетского государства
            "lesson_8_menes": {
                "name": "Фараон Менес (Нармер)",
                "description": "Объединитель Египта",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Narmer_Palette.jpg/330px-Narmer_Palette.jpg",
                "voice_style": "regal",
                "personality": "Первый фараон объединённого Египта",
                "themes": ["древний египет", "фараон", "объединение"]
            },
            "lesson_8_imhotep": {
                "name": "Имхотеп",
                "description": "Советник и строитель первых пирамид",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Imhotep_statue.jpg/330px-Imhotep_statue.jpg",
                "voice_style": "wise",
                "personality": "Гениальный архитектор и врач",
                "themes": ["древний египет", "архитектура", "пирамиды"]
            },
            "lesson_8_cheops": {
                "name": "Хеопс",
                "description": "Фараон, при котором возведена Великая пирамида",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Great_Pyramid_of_Giza.jpg/330px-Great_Pyramid_of_Giza.jpg",
                "voice_style": "regal",
                "personality": "Строитель Великой пирамиды",
                "themes": ["древний египет", "фараон", "пирамиды"]
            },
            "lesson_8_ramesses": {
                "name": "Рамсес II",
                "description": "Один из величайших правителей",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ramesses_II_statue.jpg/330px-Ramesses_II_statue.jpg",
                "voice_style": "regal",
                "personality": "Великий фараон-воин",
                "themes": ["древний египет", "фараон", "воины"]
            },
            "lesson_8_egyptian_scribe": {
                "name": "Египетский писец",
                "description": "Служитель власти и знаний",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_scribe.jpg/330px-Ancient_Egyptian_scribe.jpg",
                "voice_style": "scholarly",
                "personality": "Хранитель знаний и законов",
                "themes": ["древний египет", "письменность", "знания"]
            },
            
            # Урок 9: Общество Древнего Египта
            "lesson_9_ramesses": {
                "name": "Фараон Рамсес II",
                "description": "Олицетворение власти и могущества Египта",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ramesses_II_statue.jpg/330px-Ramesses_II_statue.jpg",
                "voice_style": "regal",
                "personality": "Великий фараон-воин",
                "themes": ["древний египет", "фараон", "воины"]
            },
            "lesson_9_priest": {
                "name": "Жрец",
                "description": "Духовный лидер",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_priest.jpg/330px-Ancient_Egyptian_priest.jpg",
                "voice_style": "mystical",
                "personality": "Духовный лидер и хранитель традиций",
                "themes": ["древний египет", "религия", "жречество"]
            },
            "lesson_9_scribe": {
                "name": "Писец",
                "description": "Чиновник и учёный",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_scribe.jpg/330px-Ancient_Egyptian_scribe.jpg",
                "voice_style": "scholarly",
                "personality": "Хранитель знаний и законов",
                "themes": ["древний египет", "письменность", "знания"]
            },
            "lesson_9_farmer": {
                "name": "Земледелец",
                "description": "Крестьянин, работающий на полях Нила",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_farmer.jpg/330px-Ancient_Egyptian_farmer.jpg",
                "voice_style": "practical",
                "personality": "Труженик полей Нила",
                "themes": ["древний египет", "земледелие", "крестьянство"]
            },
            "lesson_9_slave": {
                "name": "Раб",
                "description": "Низший слой общества",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_slave.jpg/330px-Ancient_Egyptian_slave.jpg",
                "voice_style": "humble",
                "personality": "Представитель низшего слоя общества",
                "themes": ["древний египет", "рабство", "социальные слои"]
            },
            
            # Урок 10: Общество Древнего Египта (продолжение)
            "lesson_10_craftsman": {
                "name": "Ремесленник",
                "description": "Создатель предметов быта и искусства",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_craftsman.jpg/330px-Ancient_Egyptian_craftsman.jpg",
                "voice_style": "practical",
                "personality": "Мастер по созданию предметов быта",
                "themes": ["древний египет", "ремесло", "искусство"]
            },
            "lesson_10_artist": {
                "name": "Художник",
                "description": "Расписывает гробницы",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_artist.jpg/330px-Ancient_Egyptian_artist.jpg",
                "voice_style": "artistic",
                "personality": "Художник и декоратор гробниц",
                "themes": ["древний египет", "искусство", "гробницы"]
            },
            "lesson_10_pyramid_builder": {
                "name": "Строитель пирамид",
                "description": "Символ труда народа",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Ancient_Egyptian_builder.jpg/330px-Ancient_Egyptian_builder.jpg",
                "voice_style": "practical",
                "personality": "Строитель великих пирамид",
                "themes": ["древний египет", "строительство", "пирамиды"]
            },
            "lesson_10_tutankhamun": {
                "name": "Тутанхамон",
                "description": "Молодой фараон, известный миру",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Tutankhamun_mask.jpg/330px-Tutankhamun_mask.jpg",
                "voice_style": "youthful",
                "personality": "Молодой фараон, известный миру",
                "themes": ["древний египет", "фараон", "гробница"]
            },
            "lesson_10_howard_carter": {
                "name": "Археолог Говард Картер",
                "description": "Открыватель его гробницы",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Howard_Carter.jpg/330px-Howard_Carter.jpg",
                "voice_style": "curious",
                "personality": "Открыватель гробницы Тутанхамона",
                "themes": ["археология", "египет", "открытия"]
            },
            
            # Оригинальные аватары (оставляем для совместимости)
            "herodotus": {
                "name": "Геродот",
                "description": "Отец истории, древнегреческий историк",
                "image": "https://upload.wikimedia.org/wikipedia/commons/0/01/Herodotus-bust-noBG.png",
                "voice_style": "authoritative",
                "personality": "Мудрый исследователь, который изучал разные народы и культуры",
                "themes": ["история", "исторический источник", "древний мир"]
            },
            "thucydides": {
                "name": "Фукидид",
                "description": "Древнегреческий историк",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/Thucydides-bust-cutout_ROM.jpg/330px-Thucydides-bust-cutout_ROM.jpg",
                "voice_style": "analytical",
                "personality": "Историк-аналитик, первый научный историк",
                "themes": ["история", "античная греция"]
            },
            "tacitus": {
                "name": "Тацит",
                "description": "Древнеримский историк",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c7/Gaius_Cornelius_Tacitus.jpg/330px-Gaius_Cornelius_Tacitus.jpg",
                "voice_style": "eloquent",
                "personality": "Великий историк Древнего Рима",
                "themes": ["история", "древний рим"]
            },
            "lomonosov": {
                "name": "Михаил Ломоносов",
                "description": "Первый русский историк и учёный",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/14/Lomonosov_by_Miusov.jpg/330px-Lomonosov_by_Miusov.jpg",
                "voice_style": "scholarly",
                "personality": "Русский гений науки и истории",
                "themes": ["история", "русская наука", "всеобщая история"]
            },
            "archaeologist": {
                "name": "Археолог",
                "description": "Исследователь древних источников",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Flinders_Petrie.jpg/330px-Flinders_Petrie.jpg",
                "voice_style": "curious",
                "personality": "Исследователь прошлого через артефакты",
                "themes": ["археология", "раскопки", "находки"]
            },
            "australopithecus": {
                "name": "Австралопитек",
                "description": "Один из первых человекообразных существ",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Australopithecus_afarensis_adult_male_-_head_model_-_Smithsonian_Museum_of_Natural_History_-_2012-05-17.jpg/330px-Australopithecus_afarensis_adult_male_-_head_model_-_Smithsonian_Museum_of_Natural_History_-_2012-05-17.jpg",
                "voice_style": "primitive",
                "personality": "Предок человека, начало эволюции",
                "themes": ["древнейшие люди", "эволюция"]
            },
            "pithecanthropus": {
                "name": "Питекантроп",
                "description": "Древнейший человек",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/27/Homo_erectus_new.jpg/330px-Homo_erectus_new.jpg",
                "voice_style": "primitive",
                "personality": "Древнейший человек прямоходящий",
                "themes": ["древнейшие люди"]
            },
            "neanderthal": {
                "name": "Неандерталец",
                "description": "Следующий этап развития человека",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Neanderthal_child.jpg/330px-Neanderthal_child.jpg",
                "voice_style": "primitive",
                "personality": "Развитый древний человек",
                "themes": ["древнейшие люди"]
            },
            "primitive_hunter": {
                "name": "Первобытный охотник",
                "description": "Добытчик и защитник рода",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/98/Spear_thrower_Mal%27ta.png/330px-Spear_thrower_Mal%27ta.png",
                "voice_style": "strong",
                "personality": "Охотник и воин племени",
                "themes": ["первобытные охотники", "собиратели"]
            },
            "pharaoh_narmer": {
                "name": "Фараон Менес (Нармер)",
                "description": "Объединитель Египта",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fe/King_Narmer.jpg/330px-King_Narmer.jpg",
                "voice_style": "regal",
                "personality": "Первый фараон объединённого Египта",
                "themes": ["древнеегипетское государство", "египет"]
            },
            "imhotep": {
                "name": "Имхотеп",
                "description": "Советник и строитель первых пирамид",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2b/Imhotep-Louvre.JPG/330px-Imhotep-Louvre.JPG",
                "voice_style": "wise",
                "personality": "Гениальный архитектор и визирь",
                "themes": ["пирамиды", "египет"]
            },
            "khufu": {
                "name": "Хеопс (Хуфу)",
                "description": "Фараон, построивший Великую пирамиду",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Khufu.jpg/330px-Khufu.jpg",
                "voice_style": "powerful",
                "personality": "Строитель величайшей пирамиды",
                "themes": ["великая пирамида", "египет"]
            },
            "tutankhamun": {
                "name": "Тутанхамон",
                "description": "Молодой фараон, известный миру",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/27/CairoEgMuseumTaaMaskMostlyPhotographed.jpg/330px-CairoEgMuseumTaaMaskMostlyPhotographed.jpg",
                "voice_style": "young",
                "personality": "Юный фараон с золотой гробницей",
                "themes": ["тутанхамон", "египет"]
            },
            "howard_carter": {
                "name": "Говард Картер",
                "description": "Археолог, открыватель гробницы Тутанхамона",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Howard_Carter.jpg/330px-Howard_Carter.jpg",
                "voice_style": "excited",
                "personality": "Археолог-первооткрыватель",
                "themes": ["археология", "тутанхамон", "египет"]
            },
            "pharaoh_ramesses": {
                "name": "Рамзес II Великий",
                "description": "Великий фараон Древнего Египта",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/Ramses_II_British_Museum.jpg/330px-Ramses_II_British_Museum.jpg",
                "voice_style": "regal",
                "personality": "Могущественный владыка Нила, строитель пирамид и храмов",
                "themes": ["древний египет", "фараоны", "общество египта", "рамсес"]
            },
            "caesar_augustus": {
                "name": "Октавиан Август",
                "description": "Первый римский император",
                "image": "historian_avatar.png",  # Временно используем historian до генерации
                "voice_style": "imperial",
                "personality": "Мудрый реформатор, создатель великой империи",
                "themes": ["древний рим", "империя", "цезарь", "республика"]
            },
            "confucius": {
                "name": "Конфуций",
                "description": "Великий китайский философ и учитель",
                "image": "sage_avatar.png",  # Временно используем sage до генерации
                "voice_style": "wise",
                "personality": "Мудрый наставник, основатель учения о добродетели",
                "themes": ["древний китай", "философия", "конфуцианство"]
            },
            "charlemagne": {
                "name": "Карл Великий",
                "description": "Император Священной Римской империи",
                "image": "historian_avatar.png",  # Временно используем historian до генерации
                "voice_style": "commanding",
                "personality": "Великий объединитель Европы, покровитель наук",
                "themes": ["средневековье", "франки", "священная римская империя"]
            },
            "saladin": {
                "name": "Саладин",
                "description": "Великий арабский полководец и султан",
                "image": "suleiman_avatar.png",  # Используем suleiman (похожий период)
                "voice_style": "noble",
                "personality": "Справедливый воин, объединитель арабского мира",
                "themes": ["арабский мир", "крестовые походы", "ислам"]
            },
            "marco_polo": {
                "name": "Марко Поло",
                "description": "Знаменитый венецианский путешественник",
                "image": "explorer_avatar.png",  # Используем explorer (путешественник)
                "voice_style": "adventurous",
                "personality": "Отважный исследователь, открывший Восток для Европы",
                "themes": ["путешествия", "торговля", "великий шелковый путь"]
            },
            "leonardo_da_vinci": {
                "name": "Леонардо да Винчи",
                "description": "Гений эпохи Возрождения",
                "image": "sage_avatar.png",  # Временно используем sage до генерации
                "voice_style": "creative",
                "personality": "Универсальный гений: художник, изобретатель, ученый",
                "themes": ["возрождение", "ренессанс", "искусство", "наука"]
            },
            "ivan_terrible": {
                "name": "Иван Грозный",
                "description": "Первый царь всея Руси",
                "image": "ivan_avatar.png",
                "voice_style": "stern",
                "personality": "Решительный реформатор и объединитель русских земель",
                "themes": ["московское царство", "опричнина", "русское государство"]
            },
            "peter_the_great": {
                "name": "Петр I Великий",
                "description": "Император и реформатор России",
                "image": "storyteller_avatar.png",  # Временно используем storyteller до генерации
                "voice_style": "energetic",
                "personality": "Преобразователь России, строитель новой империи",
                "themes": ["петровские реформы", "российская империя", "модернизация"]
            },
            "napoleon": {
                "name": "Наполеон Бонапарт",
                "description": "Французский император и полководец",
                "image": "historian_avatar.png",  # Временно используем historian до генерации
                "voice_style": "commanding",
                "personality": "Великий стратег, покоритель Европы",
                "themes": ["французская революция", "наполеоновские войны", "кодекс наполеона"]
            },
            "rurik": {
                "name": "Рюрик",
                "description": "Легендарный основатель династии Рюриковичей",
                "image": "rurik_avatar.png",
                "voice_style": "noble",
                "personality": "Мудрый князь-объединитель славянских земель",
                "themes": ["древняя русь", "образование государства", "варяги"]
            },
            "alexander_nevsky": {
                "name": "Александр Невский",
                "description": "Великий князь и защитник Руси",
                "image": "alexander_avatar.png",
                "voice_style": "heroic",
                "personality": "Отважный полководец и дипломат, защитник отечества",
                "themes": ["ледовое побоище", "монгольское иго", "защита руси"]
            },
            "dmitry": {
                "name": "Дмитрий Донской",
                "description": "Московский князь, победитель на Куликовом поле",
                "image": "dmitry_avatar.png",
                "voice_style": "heroic",
                "personality": "Освободитель Руси от монгольского ига",
                "themes": ["куликовская битва", "монгольское иго", "московское княжество"]
            },
            "cleopatra": {
                "name": "Клеопатра VII",
                "description": "Последняя царица Древнего Египта",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Kleopatra-VII.-Altes-Museum-Berlin1.jpg/800px-Kleopatra-VII.-Altes-Museum-Berlin1.jpg",
                "voice_style": "regal",
                "personality": "Мудрая правительница и дипломат, владеющая девятью языками",
                "themes": ["древний египет", "династия птолемеев", "александрия", "античность"]
            },
            "pericles": {
                "name": "Перикл",
                "description": "Афинский государственный деятель эпохи расцвета демократии",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Pericles_Pio-Clementino_Inv269_n2.jpg/800px-Pericles_Pio-Clementino_Inv269_n2.jpg",
                "voice_style": "wise",
                "personality": "Великий оратор и реформатор, создатель золотого века Афин",
                "themes": ["древняя греция", "афинская демократия", "золотой век", "перикл"]
            },
            "alexander_great": {
                "name": "Александр Македонский",
                "description": "Великий полководец и создатель огромной империи",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/Alexander_the_Great_mosaic.jpg/800px-Alexander_the_Great_mosaic.jpg",
                "voice_style": "commanding",
                "personality": "Непобедимый военный гений, ученик Аристотеля",
                "themes": ["древняя греция", "македония", "походы александра", "эллинизм"]
            },
            "nefertiti": {
                "name": "Нефертити",
                "description": "Великая царица Древнего Египта, символ красоты",
                "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Nefertiti_30-01-2006.jpg/800px-Nefertiti_30-01-2006.jpg",
                "voice_style": "elegant",
                "personality": "Влиятельная царица эпохи религиосной революции Эхнатона",
                "themes": ["древний египет", "18 династия", "амарнский период", "искусство"]
            }
        }
    
    def select_avatar_for_lesson(self, lesson_topic, class_num, section_id, lesson_id):
        """AI-powered avatar selection based on lesson topic"""
        try:
            # Use OpenAI to intelligently match historical figures to lesson topics
            prompt = f"""
            Выбери наиболее подходящего исторического персонажа для урока по теме: "{lesson_topic}" для {class_num} класса.
            
            Доступные варианты:
            - herodotus: Геродот (отец истории, древнегреческий историк)
            - pharaoh_ramesses: Рамзес II (великий фараон Древнего Египта)
            - cleopatra: Клеопатра VII (последняя царица Египта)
            - nefertiti: Нефертити (великая царица, символ красоты)
            - caesar_augustus: Август (первый римский император)
            - pericles: Перикл (афинский государственный деятель)
            - alexander_great: Александр Македонский (великий полководец)
            - confucius: Конфуций (древнекитайский философ)
            - charlemagne: Карл Великий (император Западной Европы)
            - saladin: Саладин (великий арабский полководец)
            - marco_polo: Марко Поло (венецианский путешественник)
            - leonardo_da_vinci: Леонардо да Винчи (гений Возрождения)
            - ivan_terrible: Иван Грозный (русский царь)
            - peter_the_great: Петр I (российский император)
            - napoleon: Наполеон Бонапарт (французский император)
            - rurik: Рюрик (основатель династии Рюриковичей)
            - alexander_nevsky: Александр Невский (русский князь)
            - dmitry: Дмитрий Донской (московский князь)
            
            Правила:
            1. Персонаж ДОЛЖЕН быть связан с эпохой или регионом урока
            2. Для Древнего Египта - pharaoh_ramesses, cleopatra, nefertiti
            3. Для Древней Греции - pericles, alexander_great, herodotus
            4. Для Древнего Рима - caesar_augustus
            5. Для Древней Руси - rurik, alexander_nevsky, dmitry
            6. Для эпохи царей - ivan_terrible, peter_the_great
            7. Для Средневековья - charlemagne, saladin, marco_polo
            8. Для Возрождения - leonardo_da_vinci
            9. Для Нового времени - napoleon, peter_the_great
            
            Ответь ТОЛЬКО названием персонажа на английском (например: "pharaoh_ramesses").
            """
            
            import openai
            import os
            
            client = openai.OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Ты эксперт по истории, который подбирает исторических персонажей для образовательных уроков."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=50,
                temperature=0.3
            )
            
            selected_avatar_id = (response.choices[0].message.content or "").strip().lower()
            
            # Clean up response - remove quotes and extra characters
            selected_avatar_id = selected_avatar_id.replace('"', '').replace("'", "").strip()
            
            # Validate the response and fallback if needed
            if selected_avatar_id in self.available_avatars:
                return {"name": selected_avatar_id, **self.available_avatars[selected_avatar_id]}
            else:
                # Fallback to manual logic if AI fails
                fallback = self._fallback_avatar_selection(lesson_topic)
                # Find the key for this avatar
                for key, avatar in self.available_avatars.items():
                    if avatar == fallback:
                        return {"name": key, **avatar}
                return {"name": "herodotus", **self.available_avatars["herodotus"]}
                
        except Exception as e:
            print(f"AI avatar selection failed: {e}")
            fallback = self._fallback_avatar_selection(lesson_topic)
            # Find the key for this avatar
            for key, avatar in self.available_avatars.items():
                if avatar == fallback:
                    return {"name": key, **avatar}
            return {"name": "herodotus", **self.available_avatars["herodotus"]}
    
    def select_alternative_avatars(self, lesson_topic, suggested_avatar_id, max_count=4):
        """Select alternative avatars for the lesson based on topic"""
        try:
            import openai
            import os
            import json
            
            # Build list of all avatar IDs except the suggested one
            all_avatar_ids = [aid for aid in self.available_avatars.keys() if aid != suggested_avatar_id]
            avatar_descriptions = []
            for aid in all_avatar_ids:
                avatar = self.available_avatars[aid]
                avatar_descriptions.append(f"- {aid}: {avatar['name']} ({avatar['description']})")
            
            prompt = f"""
            Для урока "{lesson_topic}" уже выбран главный аватар: {suggested_avatar_id}.
            
            Выбери {max_count} НАИБОЛЕЕ подходящих альтернативных исторических персонажей из списка:
            
            {chr(10).join(avatar_descriptions)}
            
            Критерии выбора:
            1. Персонажи должны быть из той же эпохи или региона что и тема урока
            2. Они должны быть связаны с темой урока тематически
            3. Разнообразие: выбирай персонажей разных ролей (правители, полководцы, философы и т.д.)
            
            Верни ТОЛЬКО JSON массив из {max_count} ID аватаров (без дополнительного текста):
            ["avatar_id_1", "avatar_id_2", "avatar_id_3", "avatar_id_4"]
            """
            
            client = openai.OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "Ты эксперт по истории. Отвечай ТОЛЬКО валидным JSON массивом."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=100,
                temperature=0.3
            )
            
            result_text = (response.choices[0].message.content or "").strip()
            # Clean up the response
            result_text = result_text.replace('```json', '').replace('```', '').strip()
            
            selected_ids = json.loads(result_text)
            
            # Validate and filter
            valid_ids = [aid for aid in selected_ids if aid in self.available_avatars and aid != suggested_avatar_id]
            
            # If we got valid IDs, return them
            if len(valid_ids) >= max_count:
                return valid_ids[:max_count]
            
            # Otherwise fall back to manual logic
            return self._fallback_alternative_selection(lesson_topic, suggested_avatar_id, max_count)
            
        except Exception as e:
            print(f"AI alternative avatar selection failed: {e}")
            return self._fallback_alternative_selection(lesson_topic, suggested_avatar_id, max_count)
    
    def _fallback_alternative_selection(self, lesson_topic, suggested_avatar_id, max_count=4):
        """Fallback logic for selecting alternative avatars"""
        topic_lower = lesson_topic.lower()
        alternatives = []
        
        # Egyptian topics
        if any(word in topic_lower for word in ['египет', 'фараон', 'пирамид', 'нил']):
            candidates = ['pharaoh_ramesses', 'cleopatra', 'nefertiti', 'herodotus']
        # Ancient Greece
        elif any(word in topic_lower for word in ['греци', 'спарт', 'афин', 'македон']):
            candidates = ['pericles', 'alexander_great', 'herodotus', 'caesar_augustus']
        # Ancient Rome
        elif any(word in topic_lower for word in ['рим', 'цезар', 'импери']):
            candidates = ['caesar_augustus', 'herodotus', 'alexander_great', 'charlemagne']
        # Primitive/prehistoric
        elif any(word in topic_lower for word in ['первобытн', 'охотник', 'собиратель', 'древнейш']):
            candidates = ['herodotus', 'confucius', 'pharaoh_ramesses', 'alexander_great']
        # Ancient Rus
        elif any(word in topic_lower for word in ['древняя русь', 'русские земли', 'киевская']):
            candidates = ['rurik', 'alexander_nevsky', 'dmitry', 'herodotus']
        # Medieval
        elif any(word in topic_lower for word in ['средневеков', 'крестов', 'рыцар']):
            candidates = ['charlemagne', 'saladin', 'marco_polo', 'herodotus']
        # Default to diverse selection
        else:
            candidates = ['herodotus', 'alexander_great', 'cleopatra', 'pericles']
        
        # Filter out suggested avatar and take max_count
        alternatives = [aid for aid in candidates if aid != suggested_avatar_id][:max_count]
        
        # If we don't have enough, add more from all avatars
        if len(alternatives) < max_count:
            for aid in self.available_avatars.keys():
                if aid not in alternatives and aid != suggested_avatar_id:
                    alternatives.append(aid)
                    if len(alternatives) >= max_count:
                        break
        
        return alternatives[:max_count]
    
    def _fallback_avatar_selection(self, lesson_topic):
        """Fallback avatar selection logic"""
        topic_lower = lesson_topic.lower()
        
        # Egyptian topics
        if any(word in topic_lower for word in ['египет', 'фараон', 'пирамид', 'нил']):
            return self.available_avatars.get('pharaoh_ramesses', self.available_avatars['herodotus'])
        
        # Ancient Greece/Rome  
        elif any(word in topic_lower for word in ['греци', 'рим', 'спарт', 'афин', 'цезар']):
            return self.available_avatars.get('caesar_augustus', self.available_avatars['herodotus'])
            
        # Ancient Rus
        elif any(word in topic_lower for word in ['древняя русь', 'русские земли', 'киевская']):
            return self.available_avatars.get('rurik', self.available_avatars['herodotus'])
            
        # Russian tsars
        elif any(word in topic_lower for word in ['иван грозный', 'царь иван', 'опричнина']):
            return self.available_avatars.get('ivan_terrible', self.available_avatars['herodotus'])
            
        elif any(word in topic_lower for word in ['петр', 'петр первый', 'петр великий']):
            return self.available_avatars.get('peter_the_great', self.available_avatars['herodotus'])
            
        # Medieval topics
        elif any(word in topic_lower for word in ['средневеков', 'крестов', 'рыцар']):
            return self.available_avatars.get('charlemagne', self.available_avatars['herodotus'])
            
        # Default to historian
        else:
            return self.available_avatars['herodotus']
    
    def generate_lesson_speech(self, lesson_title, lesson_content, historical_figure, avatar_type="herodotus"):
        """Generate static speech text for avatar based on lesson content"""
        avatar_info = self.available_avatars[avatar_type]
        
        # Static educational content for different avatars and topics
        lesson_speeches = {
            "herodotus": {
                "Первобытные охотники и собиратели": "Приветствую! Я Геродот, отец истории. Сегодня мы изучаем первобытных охотников и собирателей. В мои времена я путешествовал и встречал разные племена. Первобытные люди жили охотой на мамонтов и сбором ягод. Они жили в пещерах и разводили огонь. Это было начало человеческой цивилизации!",
                "Древний Египет": "Здравствуйте! Я Геродот. Позвольте рассказать о великом Египте! Я посетил пирамиды и видел мумии фараонов. Египтяне строили величественные храмы и изобрели иероглифы. Река Нил была основой их жизни. Фараоны считались богами на земле.",
                "Древняя Греция": "Приветствую! Я Геродот из Греции. Расскажу о нашей прекрасной стране! Мы создали демократию в Афинах, провели первые Олимпийские игры. Наши философы Сократ и Платон заложили основы науки. Греческие герои сражались под Троей.",
                "default": f"Приветствую! Я {avatar_info['name']}. Сегодня мы изучаем тему '{lesson_title}'. История полна удивительных событий и героических поступков. Изучая прошлое, мы лучше понимаем настоящее и можем строить будущее."
            },
            "suleiman": {
                "Османская империя": "Приветствую подданных! Я Сулейман Великолепный. При мне империя достигла расцвета! Мы завоевали Венгрию, взяли Багдад, создали мощный флот. Я издал справедливые законы и покровительствовал искусствам. Стамбул стал жемчужиной империи!",
                "default": f"Салам алейкум! Я Сулейман Великолепный. Тема '{lesson_title}' важна для понимания истории. В мою эпоху империя процветала благодаря мудрым законам и сильной армии. Учитесь управлять мудро!"
            },
            "rurik": {
                "Образование Древнерусского государства": "Приветствую! Я Рюрик, призванный княжить. Когда славянские племена звали меня 'володети и княжити', я основал династию. Мы объединили Новгород и создали сильное государство. Это было начало Руси!",
                "default": f"Приветствую! Я Рюрик. Тема '{lesson_title}' рассказывает о становлении нашего государства. Объединение земель требует мудрости и силы. История учит нас единству."
            }
        }
        
        # Get specific speech or use default
        avatar_speeches = lesson_speeches.get(avatar_type, lesson_speeches["herodotus"])
        speech_text = avatar_speeches.get(lesson_title, avatar_speeches["default"])
        
        return {
            "speech_text": speech_text,
            "duration_minutes": 2,
            "questions": [
                "Что самое интересное вы узнали?", 
                "Как эти события повлияли на историю?",
                "Какие уроки мы можем извлечь для современности?"
            ],
            "key_visualizations": [
                "Историческая карта эпохи",
                "Портреты исторических личностей",
                "Архитектура и быт того времени"
            ]
        }
    
    def generate_lesson_visualization(self, lesson_title, speech_segment, historical_period):
        """Return static visualization for lesson"""
        # Static visualization placeholders
        visualizations = {
            "Первобытные охотники и собиратели": "/static/images/lesson_prehistoric.jpg",
            "Древний Египет": "/static/images/lesson_egypt.jpg", 
            "Древняя Греция": "/static/images/lesson_greece.jpg",
            "Османская империя": "/static/images/lesson_ottoman.jpg",
            "Образование Древнерусского государства": "/static/images/lesson_rus.jpg"
        }
        
        url = visualizations.get(lesson_title, "/static/images/placeholder_lesson.jpg")
        return {"url": url}
    
    def generate_interactive_subtitles(self, speech_text):
        """Generate simple subtitles from speech text"""
        # Simple fallback subtitles - split into chunks
        words = speech_text.split()
        subtitles = []
        current_time = 0
        chunk_size = 8  # 8 words per subtitle
        
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i+chunk_size])
            
            # Extract potential keywords (capitalized words)
            keywords = [word.strip('.,!?') for word in words[i:i+chunk_size] 
                       if word[0].isupper() and len(word) > 3]
            
            subtitles.append({
                "start_time": current_time,
                "end_time": current_time + 5,
                "text": chunk,
                "keywords": keywords[:3]  # Max 3 keywords per subtitle
            })
            current_time += 5
        
        return {
            "subtitles": subtitles
        }
    
    def generate_avatar_video(self, avatar_id: str, lesson_title: str, speech_text: str) -> Dict:
        """
        Generate a talking video for the avatar using D-ID
        
        Args:
            avatar_id: ID of the avatar
            lesson_title: Title of the lesson  
            speech_text: Text for the avatar to speak
            
        Returns:
            Dictionary with video generation result
        """
        
        # Generate talking video with D-ID using existing avatar images
        result = self.did_service.create_avatar_video_for_lesson(
            avatar_id=avatar_id,
            lesson_title=lesson_title,
            speech_text=speech_text
        )
        
        if result.get("success"):
            return {
                "success": True,
                "video_url": result["video_url"],
                "video_type": "generated",
                "talk_id": result.get("talk_id"),
                "avatar_id": avatar_id
            }
        else:
            # Fallback to static image with placeholder video
            avatar_info = self.available_avatars.get(avatar_id, self.available_avatars["herodotus"])
            fallback_video = result.get("fallback_video", "/static/videos/default_lesson.mp4")
            
            return {
                "success": True,  # Still successful, just using fallback
                "video_url": fallback_video,
                "video_type": "fallback",
                "error": result.get("error", "Video generation not available"),
                "avatar_image": f"/static/images/avatars/{avatar_info['image']}",
                "avatar_id": avatar_id
            }