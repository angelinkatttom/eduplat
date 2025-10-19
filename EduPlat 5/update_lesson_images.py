#!/usr/bin/env python3
"""
Скрипт для обновления изображений уроков в data.py
Заменяет существующие изображения на новые обложки
"""

import re
import json

def update_lesson_images():
    """Обновляет изображения уроков в data.py"""
    
    # Маппинг новых изображений для уроков
    lesson_image_mapping = {
        # Древний Египет (уроки 8-14)
        "lesson_8": "lesson_8_cover.png",
        "lesson_9": "lesson_9_cover.png", 
        "lesson_10": "lesson_10_cover.png",
        "lesson_11": "lesson_11_cover.png",
        "lesson_12": "lesson_12_cover.png",
        "lesson_13": "lesson_13_cover.png",
        "lesson_14": "lesson_14_cover.png",
        
        # Месопотамия (уроки 15-17)
        "lesson_15": "lesson_15_cover.png",
        "lesson_16": "lesson_16_cover.png",
        "lesson_17": "lesson_17_cover.png",
        
        # Восточное Средиземноморье (уроки 18-20)
        "lesson_18": "lesson_18_cover.png",
        "lesson_19": "lesson_19_cover.png",
        "lesson_20": "lesson_20_cover.png",
        
        # Ассирия и Персия (уроки 21-23)
        "lesson_21": "lesson_21_cover.png",
        "lesson_22": "lesson_22_cover.png",
        "lesson_23": "lesson_23_cover.png",
        
        # Древняя Индия и Китай (уроки 24-28)
        "lesson_24": "lesson_24_cover.png",
        "lesson_25": "lesson_25_cover.png",
        "lesson_26": "lesson_26_cover.png",
        "lesson_27": "lesson_27_cover.png",
        "lesson_28": "lesson_28_cover.png"
    }
    
    # Читаем файл data.py
    with open("data.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # Обновляем изображения для каждого урока
    for lesson_id, new_image in lesson_image_mapping.items():
        # Паттерн для поиска строки с изображением урока
        pattern = rf'("id": "{lesson_id}"[^}}]*"image": ")[^"]*(")'
        replacement = rf'\1{new_image}\2'
        
        # Заменяем изображение
        content = re.sub(pattern, replacement, content)
        print(f"Обновлено изображение для {lesson_id}: {new_image}")
    
    # Сохраняем обновленный файл
    with open("data.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("\nВсе изображения уроков обновлены в data.py")
    print("Не забудьте добавить новые файлы изображений в папку static/images/")

def create_image_placeholder_script():
    """Создает скрипт для создания заглушек изображений"""
    
    placeholder_script = '''#!/usr/bin/env python3
"""
Скрипт для создания заглушек изображений уроков
Создает простые цветные квадраты как временные обложки
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_lesson_cover(lesson_id, title, colors, size=(400, 400)):
    """Создает обложку урока"""
    
    # Создаем изображение
    img = Image.new('RGB', size, colors[0])
    draw = ImageDraw.Draw(img)
    
    # Добавляем градиент
    for i in range(size[1]):
        ratio = i / size[1]
        r = int(colors[0][0] * (1 - ratio) + colors[1][0] * ratio)
        g = int(colors[0][1] * (1 - ratio) + colors[1][1] * ratio)
        b = int(colors[0][2] * (1 - ratio) + colors[1][2] * ratio)
        draw.line([(0, i), (size[0], i)], fill=(r, g, b))
    
    # Добавляем текст
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Разбиваем заголовок на строки
    words = title.split()
    lines = []
    current_line = []
    
    for word in words:
        current_line.append(word)
        if len(' '.join(current_line)) > 25:  # Примерно 25 символов на строку
            lines.append(' '.join(current_line[:-1]))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # Рисуем текст
    y_offset = 50
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (size[0] - text_width) // 2
        draw.text((x, y_offset), line, fill=(255, 255, 255), font=font)
        y_offset += 30
    
    return img

# Цветовые схемы для разных тем
color_schemes = {
    "lesson_8": [(255, 215, 0), (0, 100, 200)],  # золотой и синий
    "lesson_9": [(255, 215, 0), (139, 69, 19)],  # золотой и коричневый
    "lesson_10": [(255, 215, 0), (0, 128, 0)],   # золотой и зеленый
    "lesson_11": [(255, 215, 0), (200, 0, 0)],   # золотой и красный
    "lesson_12": [(255, 215, 0), (128, 0, 128)], # золотой и фиолетовый
    "lesson_13": [(255, 215, 0), (0, 100, 200)], # золотой и синий
    "lesson_14": [(255, 215, 0), (255, 165, 0)], # золотой и оранжевый
    "lesson_15": [(139, 69, 19), (255, 255, 0)], # коричневый и желтый
    "lesson_16": [(139, 69, 19), (0, 100, 200)], # коричневый и синий
    "lesson_17": [(139, 69, 19), (255, 165, 0)], # коричневый и оранжевый
    "lesson_18": [(0, 100, 200), (255, 255, 255)], # синий и белый
    "lesson_19": [(0, 100, 200), (255, 215, 0)],  # синий и золотой
    "lesson_20": [(0, 100, 200), (128, 0, 128)],  # синий и фиолетовый
    "lesson_21": [(200, 0, 0), (0, 0, 0)],        # красный и черный
    "lesson_22": [(200, 0, 0), (255, 215, 0)],   # красный и золотой
    "lesson_23": [(200, 0, 0), (255, 165, 0)],   # красный и оранжевый
    "lesson_24": [(255, 165, 0), (0, 128, 0)],   # оранжевый и зеленый
    "lesson_25": [(200, 0, 0), (255, 215, 0)],   # красный и золотой
    "lesson_26": [(255, 165, 0), (128, 0, 128)], # оранжевый и фиолетовый
    "lesson_27": [(255, 165, 0), (0, 100, 200)], # оранжевый и синий
    "lesson_28": [(255, 215, 0), (0, 100, 200)]  # золотой и синий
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
            img = create_lesson_cover(lesson_id, title, colors)
            
            filename = f"static/images/{lesson_id}_cover.png"
            img.save(filename)
            print(f"Создана обложка: {filename}")
    
    print("\\nВсе обложки созданы!")

if __name__ == "__main__":
    main()
'''
    
    with open("create_lesson_covers.py", "w", encoding="utf-8") as f:
        f.write(placeholder_script)
    
    print("Создан скрипт create_lesson_covers.py для создания заглушек изображений")

if __name__ == "__main__":
    update_lesson_images()
    create_image_placeholder_script()
