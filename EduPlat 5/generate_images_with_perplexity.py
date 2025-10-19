#!/usr/bin/env python3
"""
Автоматическая генерация изображений для уроков истории с помощью Perplexity API
"""

import os
import json
import requests
import time
from PIL import Image
import io

class PerplexityImageGenerator:
    """Класс для генерации изображений через Perplexity API"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('PERPLEXITY_API_KEY')
        if not self.api_key:
            print("⚠️  API ключ Perplexity не найден!")
            print("Установите переменную окружения: export PERPLEXITY_API_KEY='your_api_key'")
            self.api_key = None
        
        self.base_url = "https://api.perplexity.ai"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def generate_image(self, prompt, lesson_id, output_dir="static/images"):
        """Генерирует изображение по промпту"""
        if not self.api_key:
            print(f"❌ Пропуск {lesson_id}: API ключ не настроен")
            return False
        
        try:
            # Создаем папку для изображений
            os.makedirs(output_dir, exist_ok=True)
            
            # Подготавливаем промпт для Perplexity
            enhanced_prompt = f"""
            Create a colorful educational illustration for a history lesson for children aged 10-12.
            
            Requirements:
            - Style: Bright, detailed illustration in educational encyclopedia style
            - Size: 400x400 pixels
            - Format: PNG with transparency
            - Colors: Vibrant and child-friendly
            - Composition: Central figure with thematic background
            - Details: Realistic but friendly for children
            
            Prompt: {prompt}
            """
            
            # Отправляем запрос к Perplexity API
            response = requests.post(
                f"{self.base_url}/images/generations",
                headers=self.headers,
                json={
                    "model": "dall-e-3",
                    "prompt": enhanced_prompt,
                    "size": "1024x1024",
                    "quality": "hd",
                    "n": 1
                },
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_url = result['data'][0]['url']
                
                # Скачиваем изображение
                img_response = requests.get(image_url, timeout=30)
                if img_response.status_code == 200:
                    # Открываем изображение и изменяем размер
                    img = Image.open(io.BytesIO(img_response.content))
                    img = img.resize((400, 400), Image.Resampling.LANCZOS)
                    
                    # Сохраняем изображение
                    filename = f"{lesson_id}_cover.png"
                    filepath = os.path.join(output_dir, filename)
                    img.save(filepath, "PNG")
                    
                    print(f"✅ Создано: {filename}")
                    return True
                else:
                    print(f"❌ Ошибка скачивания изображения для {lesson_id}")
                    return False
            else:
                print(f"❌ Ошибка API для {lesson_id}: {response.status_code}")
                print(f"Ответ: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка при генерации {lesson_id}: {str(e)}")
            return False
    
    def generate_all_images(self, covers_data_file="colorful_covers_data.json"):
        """Генерирует все изображения из файла данных"""
        if not os.path.exists(covers_data_file):
            print(f"❌ Файл {covers_data_file} не найден!")
            return
        
        with open(covers_data_file, 'r', encoding='utf-8') as f:
            covers_data = json.load(f)
        
        print(f"🚀 Начинаем генерацию {len(covers_data)} изображений...")
        
        success_count = 0
        for lesson_id, data in covers_data.items():
            print(f"\n📝 Генерация {lesson_id}: {data['title']}")
            
            # Генерируем изображение
            if self.generate_image(data['prompt'], lesson_id):
                success_count += 1
            
            # Пауза между запросами
            time.sleep(2)
        
        print(f"\n🎉 Готово! Успешно создано {success_count} из {len(covers_data)} изображений")

def create_demo_images():
    """Создает демо-изображения без API"""
    print("🎨 Создание демо-изображений...")
    
    # Создаем простые цветные квадраты как заглушки
    from PIL import Image, ImageDraw, ImageFont
    
    os.makedirs("static/images", exist_ok=True)
    
    # Цветовые схемы для разных уроков
    demo_colors = {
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
    
    for lesson_id, colors in demo_colors.items():
        # Создаем изображение с градиентом
        img = Image.new('RGB', (400, 400), colors[0])
        draw = ImageDraw.Draw(img)
        
        # Создаем градиент
        for i in range(400):
            ratio = i / 400
            r = int(colors[0][0] * (1 - ratio) + colors[1][0] * ratio)
            g = int(colors[0][1] * (1 - ratio) + colors[1][1] * ratio)
            b = int(colors[0][2] * (1 - ratio) + colors[1][2] * ratio)
            draw.line([(0, i), (400, i)], fill=(r, g, b))
        
        # Добавляем текст
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            font = ImageFont.load_default()
        
        # Название урока
        title = lesson_id.replace('lesson_', 'Урок ')
        draw.text((200, 180), title, fill=(255, 255, 255), font=font, anchor="mm")
        
        # Сохраняем
        filename = f"static/images/{lesson_id}_cover.png"
        img.save(filename, "PNG")
        print(f"✅ Создано: {filename}")

def main():
    """Основная функция"""
    print("🎨 Генератор изображений для уроков истории")
    print("=" * 50)
    
    # Проверяем наличие API ключа
    api_key = os.getenv('PERPLEXITY_API_KEY')
    
    if api_key:
        print("🔑 API ключ Perplexity найден!")
        generator = PerplexityImageGenerator(api_key)
        generator.generate_all_images()
    else:
        print("⚠️  API ключ Perplexity не найден")
        print("Создаем демо-изображения...")
        create_demo_images()
        print("\n💡 Для использования реальной генерации:")
        print("1. Получите API ключ на https://www.perplexity.ai/")
        print("2. Установите переменную окружения:")
        print("   export PERPLEXITY_API_KEY='your_api_key'")
        print("3. Запустите скрипт снова")

if __name__ == "__main__":
    main()
