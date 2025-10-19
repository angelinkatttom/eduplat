"""
Скрипт для обновления мини-уроков 5 класса с изображениями
"""

import sys
sys.path.append('.')

from data import TOPICS
from image_assignment import assign_image_to_mini_lesson
import json

def update_class_5_with_images():
    """Обновляет все мини-уроки 5 класса изображениями"""
    
    class_data = TOPICS.get('5', {})
    sections = class_data.get('sections', [])
    
    updated_count = 0
    
    for section in sections:
        lessons = section.get('lessons', [])
        for lesson in lessons:
            mini_lessons = lesson.get('mini_lessons', [])
            for mini_lesson in mini_lessons:
                # Назначаем изображение
                image_filename = assign_image_to_mini_lesson(
                    mini_lesson['title'],
                    mini_lesson['content'],
                    mini_lesson['type'],
                    section['name'],
                    lesson['name']
                )
                
                # Добавляем изображение к мини-уроку
                mini_lesson['image'] = image_filename
                updated_count += 1
                
                print(f"✓ {section['name']} - {lesson['name']}: {mini_lesson['title']}")
                print(f"  Изображение: {image_filename}")
                print()
    
    print(f"\\n🎉 Обновлено {updated_count} мини-уроков в 5 классе!")
    return updated_count

if __name__ == "__main__":
    update_class_5_with_images()