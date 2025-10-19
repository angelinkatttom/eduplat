#!/usr/bin/env python3
"""
Скрипт для создания простых заглушек изображений уроков
Создает простые цветные квадраты как временные обложки
"""

import os

def create_simple_cover(lesson_id, title, colors, size=(400, 400)):
    """Создает простую обложку урока в формате SVG"""
    
    color1 = colors[0]
    color2 = colors[1]
    
    # Создаем SVG с градиентом
    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{size[0]}" height="{size[1]}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:{color1};stop-opacity:1" />
      <stop offset="100%" style="stop-color:{color2};stop-opacity:1" />
    </linearGradient>
  </defs>
  
  <!-- Фон с градиентом -->
  <rect width="100%" height="100%" fill="url(#gradient)" />
  
  <!-- Заголовок -->
  <text x="200" y="50" font-family="Arial, sans-serif" font-size="16" font-weight="bold" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="0.5">
    {title}
  </text>
  
  <!-- Декоративные элементы -->
  <circle cx="100" cy="150" r="30" fill="white" opacity="0.3" />
  <circle cx="300" cy="200" r="25" fill="white" opacity="0.2" />
  <circle cx="200" cy="300" r="35" fill="white" opacity="0.25" />
  
  <!-- Текст урока -->
  <text x="200" y="250" font-family="Arial, sans-serif" font-size="14" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="0.3">
    Урок {lesson_id.replace('lesson_', '')}
  </text>
</svg>'''
    
    return svg_content

# Цветовые схемы для разных тем
color_schemes = {
    "lesson_8": ["#FFD700", "#0064C8"],  # золотой и синий
    "lesson_9": ["#FFD700", "#8B4513"],  # золотой и коричневый
    "lesson_10": ["#FFD700", "#008000"],   # золотой и зеленый
    "lesson_11": ["#FFD700", "#C80000"],   # золотой и красный
    "lesson_12": ["#FFD700", "#800080"], # золотой и фиолетовый
    "lesson_13": ["#FFD700", "#0064C8"], # золотой и синий
    "lesson_14": ["#FFD700", "#FFA500"], # золотой и оранжевый
    "lesson_15": ["#8B4513", "#FFFF00"], # коричневый и желтый
    "lesson_16": ["#8B4513", "#0064C8"], # коричневый и синий
    "lesson_17": ["#8B4513", "#FFA500"], # коричневый и оранжевый
    "lesson_18": ["#0064C8", "#FFFFFF"], # синий и белый
    "lesson_19": ["#0064C8", "#FFD700"],  # синий и золотой
    "lesson_20": ["#0064C8", "#800080"],  # синий и фиолетовый
    "lesson_21": ["#C80000", "#000000"],        # красный и черный
    "lesson_22": ["#C80000", "#FFD700"],   # красный и золотой
    "lesson_23": ["#C80000", "#FFA500"],   # красный и оранжевый
    "lesson_24": ["#FFA500", "#008000"],   # оранжевый и зеленый
    "lesson_25": ["#C80000", "#FFD700"],   # красный и золотой
    "lesson_26": ["#FFA500", "#800080"], # оранжевый и фиолетовый
    "lesson_27": ["#FFA500", "#0064C8"], # оранжевый и синий
    "lesson_28": ["#FFD700", "#0064C8"]  # золотой и синий
}

# Названия уроков
lesson_titles = {
    "lesson_8": "Возникновение Древнеегипетского государства",
    "lesson_9": "Общество Древнего Египта",
    "lesson_10": "Общество Древнего Египта (продолжение)",
    "lesson_11": "Расцвет Древнеегипетского государства",
    "lesson_12": "Религия Древнего Египта",
    "lesson_13": "Наука и искусство в Древнем Египте",
    "lesson_14": "Повторение по теме «Древний Египет»",
    "lesson_15": "Возникновение первых государств в Древнем Междуречье",
    "lesson_16": "Вавилонское царство",
    "lesson_17": "Повторение по теме «Древние цивилизации Месопотамии»",
    "lesson_18": "Финикийские мореплаватели",
    "lesson_19": "Библейские сказания",
    "lesson_20": "Древнееврейское царство",
    "lesson_21": "Ассирийская держава",
    "lesson_22": "Персидское царство",
    "lesson_23": "Повторение по теме «Ассирия. Персидская держава»",
    "lesson_24": "Древняя Индия",
    "lesson_25": "Древний Китай",
    "lesson_26": "Религия и культура Древней Индии и Древнего Китая",
    "lesson_27": "Повторение по теме «Древняя Индия. Древний Китай»",
    "lesson_28": "Повторение по теме «Древний Восток»"
}

def main():
    """Создает все обложки уроков"""
    
    # Создаем папку для изображений, если её нет
    os.makedirs("static/images", exist_ok=True)
    
    for lesson_id, title in lesson_titles.items():
        if lesson_id in color_schemes:
            colors = color_schemes[lesson_id]
            svg_content = create_simple_cover(lesson_id, title, colors)
            
            filename = f"static/images/{lesson_id}_cover.svg"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(svg_content)
            print(f"Создана обложка: {filename}")
    
    print("\nВсе обложки созданы!")
    print("Файлы сохранены в формате SVG в папке static/images/")

if __name__ == "__main__":
    main()
