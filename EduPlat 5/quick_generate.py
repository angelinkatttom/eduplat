#!/usr/bin/env python3
"""
Быстрая генерация изображений для уроков истории
"""

import os
import json
from PIL import Image, ImageDraw, ImageFont
import random

def create_quick_covers():
    """Создает быстрые обложки для всех уроков"""
    print("🚀 Быстрая генерация обложек для уроков истории...")
    
    # Создаем папку
    os.makedirs("static/images", exist_ok=True)
    
    # Загружаем данные
    with open("colorful_covers_data.json", 'r', encoding='utf-8') as f:
        covers_data = json.load(f)
    
    # Цветовые палитры для разных цивилизаций
    color_palettes = {
        "египет": [(255, 215, 0), (0, 100, 200), (0, 128, 0)],  # золотой, синий, зеленый
        "месопотамия": [(139, 69, 19), (255, 255, 0), (0, 100, 200)],  # коричневый, желтый, синий
        "средиземноморье": [(0, 100, 200), (128, 0, 128), (255, 215, 0)],  # синий, фиолетовый, золотой
        "ассирия": [(200, 0, 0), (0, 0, 0), (255, 215, 0)],  # красный, черный, золотой
        "персия": [(200, 0, 0), (255, 215, 0), (0, 100, 200)],  # красный, золотой, синий
        "индия": [(255, 165, 0), (0, 128, 0), (128, 0, 128)],  # оранжевый, зеленый, фиолетовый
        "китай": [(200, 0, 0), (255, 215, 0), (0, 100, 200)],  # красный, золотой, синий
        "повторение": [(100, 100, 100), (255, 255, 255), (0, 100, 200)]  # серый, белый, синий
    }
    
    for lesson_id, data in covers_data.items():
        print(f"📝 Создание {lesson_id}: {data['title']}")
        
        # Определяем палитру по названию урока
        title_lower = data['title'].lower()
        if "египет" in title_lower:
            palette = color_palettes["египет"]
        elif "месопотамия" in title_lower or "междуречье" in title_lower:
            palette = color_palettes["месопотамия"]
        elif "финикия" in title_lower or "палестина" in title_lower or "еврей" in title_lower:
            palette = color_palettes["средиземноморье"]
        elif "ассирия" in title_lower:
            palette = color_palettes["ассирия"]
        elif "персия" in title_lower:
            palette = color_palettes["персия"]
        elif "индия" in title_lower:
            palette = color_palettes["индия"]
        elif "китай" in title_lower:
            palette = color_palettes["китай"]
        else:
            palette = color_palettes["повторение"]
        
        # Создаем изображение
        img = Image.new('RGB', (400, 400), palette[0])
        draw = ImageDraw.Draw(img)
        
        # Создаем сложный градиент
        for i in range(400):
            ratio = i / 400
            r = int(palette[0][0] * (1 - ratio) + palette[1][0] * ratio)
            g = int(palette[0][1] * (1 - ratio) + palette[1][1] * ratio)
            b = int(palette[0][2] * (1 - ratio) + palette[1][2] * ratio)
            draw.line([(0, i), (400, i)], fill=(r, g, b))
        
        # Добавляем декоративные элементы
        for _ in range(20):
            x = random.randint(0, 400)
            y = random.randint(0, 400)
            size = random.randint(5, 15)
            color = palette[2] if len(palette) > 2 else palette[1]
            draw.ellipse([x, y, x+size, y+size], fill=color, outline=None)
        
        # Добавляем текст
        try:
            title_font = ImageFont.truetype("arial.ttf", 18)
            subtitle_font = ImageFont.truetype("arial.ttf", 14)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        # Название урока (разбиваем на строки)
        title = data['title']
        words = title.split()
        lines = []
        current_line = []
        
        for word in words:
            current_line.append(word)
            if len(' '.join(current_line)) > 20:
                lines.append(' '.join(current_line[:-1]))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        # Рисуем текст
        y_start = 150
        for line in lines:
            draw.text((200, y_start), line, fill=(255, 255, 255), font=title_font, anchor="mm")
            y_start += 25
        
        # Номер урока
        lesson_num = lesson_id.replace('lesson_', '')
        draw.text((200, y_start + 20), f"Урок {lesson_num}", fill=(255, 255, 255), font=subtitle_font, anchor="mm")
        
        # Тематический символ
        if "египет" in title_lower:
            symbol = "𓂀"
        elif "месопотамия" in title_lower or "междуречье" in title_lower:
            symbol = "🏛️"
        elif "финикия" in title_lower:
            symbol = "⛵"
        elif "палестина" in title_lower or "еврей" in title_lower:
            symbol = "📜"
        elif "ассирия" in title_lower:
            symbol = "⚔️"
        elif "персия" in title_lower:
            symbol = "👑"
        elif "индия" in title_lower:
            symbol = "🐘"
        elif "китай" in title_lower:
            symbol = "🐉"
        else:
            symbol = "📚"
        
        draw.text((200, y_start + 50), symbol, fill=(255, 255, 255), font=title_font, anchor="mm")
        
        # Сохраняем
        filename = f"static/images/{lesson_id}_cover.png"
        img.save(filename, "PNG")
        print(f"✅ Создано: {filename}")
    
    print(f"\n🎉 Готово! Создано {len(covers_data)} обложек")

if __name__ == "__main__":
    create_quick_covers()
