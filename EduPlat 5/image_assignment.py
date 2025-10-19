"""
Автоматическое назначение изображений мини-урокам на основе их содержимого
"""

# Список доступных изображений для мини-уроков 5 класса
MINI_LESSON_IMAGES = {
    # История и ее изучение
    "history_study": [
        "history_study_and_le_348ed59b.jpg",
        "ancient_historical_e_a4fea8bb.jpg",
        "ancient_historical_e_08aaa7e1.jpg"
    ],
    
    # Карты и хронология
    "timeline_maps": [
        "ancient_world_map_an_51d61582.jpg"
    ],
    
    # Семейная история
    "family_history": [
        "family_tree_genealog_bb72833e.jpg"
    ],
    
    # Первобытные люди
    "primitive_people": [
        "primitive_people_arc_9901506b.jpg",
        "stone_age_tools_preh_e698ad06.jpg"
    ],
    
    # Охотники и собиратели
    "hunters_gatherers": [
        "primitive_hunters_an_ce517281.jpg",
        "primitive_hunters_an_0d049e93.jpg"
    ],
    
    # Искусство и верования
    "art_beliefs": [
        "cave_paintings_prehi_fa5c0123.jpg",
        "cave_paintings_prehi_8f758b4b.jpg"
    ],
    
    # Земледелие и скотоводство
    "agriculture": [
        "neolithic_agricultur_34c63ed8.jpg",
        "neolithic_agricultur_74325040.jpg"
    ],
    
    # Древний Египет
    "ancient_egypt": [
        "ancient_egypt_civili_3efb0cb6.jpg",
        "ancient_egypt_civili_383da90b.jpg"
    ],
    
    # Месопотамия
    "mesopotamia": [
        "mesopotamian_civiliz_e66d11ca.jpg",
        "mesopotamian_civiliz_2f78204d.jpg"
    ],
    
    # Финикия
    "phoenicia": [
        "phoenician_traders_a_3d1ced0d.jpg",
        "phoenician_traders_a_08ec903b.jpg"
    ],
    
    # Древняя Палестина
    "palestine": [
        "ancient_palestine_bi_a35c248a.jpg",
        "ancient_palestine_bi_733ef979.jpg"
    ],
    
    # Ассирия
    "assyria": [
        "assyrian_empire_anci_ff1c9305.jpg",
        "assyrian_empire_anci_ade2aa3c.jpg"
    ],
    
    # Персия
    "persia": [
        "persian_empire_ancie_c67f504a.jpg",
        "persian_empire_ancie_6c69617d.jpg"
    ],
    
    # Древняя Индия
    "ancient_india": [
        "ancient_india_buddhi_6e18544c.jpg",
        "ancient_india_buddhi_9709a762.jpg"
    ],
    
    # Древний Китай
    "ancient_china": [
        "ancient_china_confuc_c45179c2.jpg",
        "ancient_china_confuc_59e697d0.jpg",
        "ancient_china_confuc_79dde95e.jpg"
    ],
    
    # Древняя Греция
    "ancient_greece": [
        "ancient_greece_democ_397066ca.jpg",
        "ancient_greece_democ_db65a0b9.jpg",
        "ancient_greece_democ_ce4398db.jpg"
    ],
    
    # Древний Рим
    "ancient_rome": [
        "ancient_rome_empire__2f24d17b.jpg",
        "ancient_rome_empire__e12efde9.jpg",
        "ancient_rome_empire__590c81a0.jpg"
    ],
    
    # Проекты и исследования
    "projects_research": [
        "historical_project_r_f288422f.jpg",
        "historical_project_r_6b3d4dcd.jpg"
    ]
}

def assign_image_to_mini_lesson(mini_lesson_title, mini_lesson_content, mini_lesson_type, section_name, lesson_name):
    """
    Подбирает подходящее изображение для мини-урока на основе его содержимого
    """
    # Приведем к нижнему регистру для поиска
    title_lower = mini_lesson_title.lower()
    content_lower = mini_lesson_content.lower()
    section_lower = section_name.lower()
    lesson_lower = lesson_name.lower()
    
    # Правила назначения изображений
    if any(word in title_lower or word in content_lower for word in ['история', 'источник', 'изучать']):
        return MINI_LESSON_IMAGES["history_study"][0]
    
    elif any(word in title_lower or word in content_lower for word in ['карта', 'лента времени', 'хронология']):
        return MINI_LESSON_IMAGES["timeline_maps"][0]
    
    elif any(word in title_lower or word in content_lower for word in ['семья', 'генеалогия', 'прошлое']):
        return MINI_LESSON_IMAGES["family_history"][0]
    
    elif any(word in title_lower or word in content_lower for word in ['орудия', 'археолог', 'находки', 'древнейшие']):
        return MINI_LESSON_IMAGES["primitive_people"][0] if 'орудия' in title_lower else MINI_LESSON_IMAGES["primitive_people"][1]
    
    elif any(word in title_lower or word in content_lower for word in ['охотники', 'собиратели', 'охота']):
        return MINI_LESSON_IMAGES["hunters_gatherers"][0]
    
    elif any(word in title_lower or word in content_lower for word in ['верования', 'искусство', 'живопись', 'религия', 'магия']):
        return MINI_LESSON_IMAGES["art_beliefs"][0]
    
    elif any(word in title_lower or word in content_lower for word in ['земледелие', 'скотоводство', 'ремесло', 'неолит']):
        return MINI_LESSON_IMAGES["agriculture"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['египет']):
        return MINI_LESSON_IMAGES["ancient_egypt"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['месопотами', 'междуречье', 'вавилон']):
        return MINI_LESSON_IMAGES["mesopotamia"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['финикий']):
        return MINI_LESSON_IMAGES["phoenicia"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['палестин', 'библей']):
        return MINI_LESSON_IMAGES["palestine"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['ассири']):
        return MINI_LESSON_IMAGES["assyria"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['перси']):
        return MINI_LESSON_IMAGES["persia"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['индия']):
        return MINI_LESSON_IMAGES["ancient_india"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['китай']):
        return MINI_LESSON_IMAGES["ancient_china"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['греци']):
        return MINI_LESSON_IMAGES["ancient_greece"][0]
    
    elif any(word in section_lower or word in lesson_lower for word in ['рим']):
        return MINI_LESSON_IMAGES["ancient_rome"][0]
    
    elif mini_lesson_type in ['project', 'creative']:
        return MINI_LESSON_IMAGES["projects_research"][0]
    
    # Дефолтное изображение для теоретических уроков
    elif mini_lesson_type == 'knowledge':
        return MINI_LESSON_IMAGES["history_study"][1]
    
    # Дефолтное изображение для практических уроков
    elif mini_lesson_type == 'practice':
        return MINI_LESSON_IMAGES["history_study"][2]
    
    # Если ничего не подошло - общее историческое изображение
    return MINI_LESSON_IMAGES["history_study"][0]