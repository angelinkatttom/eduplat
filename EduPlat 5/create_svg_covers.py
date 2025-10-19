#!/usr/bin/env python3
"""
Создание SVG-обложек для уроков истории
"""

import os
import json
import random

def create_svg_covers():
    """Создает SVG-обложки для всех уроков"""
    print("🎨 Создание SVG-обложек для уроков истории...")
    
    # Создаем папку
    os.makedirs("static/images", exist_ok=True)
    
    # Загружаем данные
    with open("colorful_covers_data.json", 'r', encoding='utf-8') as f:
        covers_data = json.load(f)
    
    # Цветовые палитры для разных цивилизаций
    color_palettes = {
        "египет": ["#FFD700", "#0064C8", "#008000"],  # золотой, синий, зеленый
        "месопотамия": ["#8B4513", "#FFFF00", "#0064C8"],  # коричневый, желтый, синий
        "средиземноморье": ["#0064C8", "#800080", "#FFD700"],  # синий, фиолетовый, золотой
        "ассирия": ["#C80000", "#000000", "#FFD700"],  # красный, черный, золотой
        "персия": ["#C80000", "#FFD700", "#0064C8"],  # красный, золотой, синий
        "индия": ["#FFA500", "#008000", "#800080"],  # оранжевый, зеленый, фиолетовый
        "китай": ["#C80000", "#FFD700", "#0064C8"],  # красный, золотой, синий
        "повторение": ["#646464", "#FFFFFF", "#0064C8"]  # серый, белый, синий
    }
    
    for lesson_id, data in covers_data.items():
        print(f"📝 Создание {lesson_id}: {data['title']}")
        
        # Определяем палитру по названию урока
        title_lower = data['title'].lower()
        if "египет" in title_lower:
            palette = color_palettes["египет"]
            symbol = "𓂀"
        elif "месопотамия" in title_lower or "междуречье" in title_lower:
            palette = color_palettes["месопотамия"]
            symbol = "🏛️"
        elif "финикия" in title_lower:
            palette = color_palettes["средиземноморье"]
            symbol = "⛵"
        elif "палестина" in title_lower or "еврей" in title_lower:
            palette = color_palettes["средиземноморье"]
            symbol = "📜"
        elif "ассирия" in title_lower:
            palette = color_palettes["ассирия"]
            symbol = "⚔️"
        elif "персия" in title_lower:
            palette = color_palettes["персия"]
            symbol = "👑"
        elif "индия" in title_lower:
            palette = color_palettes["индия"]
            symbol = "🐘"
        elif "китай" in title_lower:
            palette = color_palettes["китай"]
            symbol = "🐉"
        else:
            palette = color_palettes["повторение"]
            symbol = "📚"
        
        # Создаем SVG
        svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:{palette[0]};stop-opacity:1" />
      <stop offset="50%" style="stop-color:{palette[1]};stop-opacity:1" />
      <stop offset="100%" style="stop-color:{palette[2] if len(palette) > 2 else palette[1]};stop-opacity:1" />
    </linearGradient>
    <pattern id="dots" x="0" y="0" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="2" fill="white" opacity="0.3"/>
    </pattern>
  </defs>
  
  <!-- Фон с градиентом -->
  <rect width="100%" height="100%" fill="url(#gradient)" />
  
  <!-- Декоративные элементы -->
  <rect width="100%" height="100%" fill="url(#dots)" />
  
  <!-- Центральный круг -->
  <circle cx="200" cy="200" r="80" fill="white" opacity="0.2" />
  
  <!-- Заголовок -->
  <text x="200" y="120" font-family="Arial, sans-serif" font-size="18" font-weight="bold" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="0.5">
    {data['title'][:30]}{'...' if len(data['title']) > 30 else ''}
  </text>
  
  <!-- Номер урока -->
  <text x="200" y="150" font-family="Arial, sans-serif" font-size="14" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="0.3">
    Урок {lesson_id.replace('lesson_', '')}
  </text>
  
  <!-- Тематический символ -->
  <text x="200" y="200" font-family="Arial, sans-serif" font-size="48" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="1">
    {symbol}
  </text>
  
  <!-- Описание -->
  <text x="200" y="250" font-family="Arial, sans-serif" font-size="12" 
        text-anchor="middle" fill="white" stroke="black" stroke-width="0.3">
    {data['description'][:40]}{'...' if len(data['description']) > 40 else ''}
  </text>
  
  <!-- Декоративные линии -->
  <line x1="50" y1="50" x2="350" y2="50" stroke="white" stroke-width="2" opacity="0.5"/>
  <line x1="50" y1="350" x2="350" y2="350" stroke="white" stroke-width="2" opacity="0.5"/>
  <line x1="50" y1="50" x2="50" y2="350" stroke="white" stroke-width="2" opacity="0.5"/>
  <line x1="350" y1="50" x2="350" y2="350" stroke="white" stroke-width="2" opacity="0.5"/>
  
  <!-- Угловые украшения -->
  <circle cx="80" cy="80" r="15" fill="white" opacity="0.3"/>
  <circle cx="320" cy="80" r="15" fill="white" opacity="0.3"/>
  <circle cx="80" cy="320" r="15" fill="white" opacity="0.3"/>
  <circle cx="320" cy="320" r="15" fill="white" opacity="0.3"/>
</svg>'''
        
        # Сохраняем SVG
        filename = f"static/images/{lesson_id}_cover.svg"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(svg_content)
        print(f"✅ Создано: {filename}")
    
    print(f"\n🎉 Готово! Создано {len(covers_data)} SVG-обложек")

if __name__ == "__main__":
    create_svg_covers()
