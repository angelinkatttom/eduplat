#!/usr/bin/env python3
"""
Альтернативные методы генерации изображений для уроков истории
Поддерживает: DALL-E, Midjourney, Stable Diffusion, и другие
"""

import os
import json
import requests
import time
from PIL import Image, ImageDraw, ImageFont
import io

class ImageGenerator:
    """Универсальный генератор изображений"""
    
    def __init__(self, service="dalle", api_key=None):
        self.service = service
        self.api_key = api_key or os.getenv(f'{service.upper()}_API_KEY')
        self.base_urls = {
            "dalle": "https://api.openai.com/v1/images/generations",
            "replicate": "https://api.replicate.com/v1/predictions",
            "stability": "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
        }
    
    def generate_with_dalle(self, prompt, lesson_id, output_dir="static/images"):
        """Генерация через DALL-E API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "dall-e-3",
                "prompt": prompt,
                "size": "1024x1024",
                "quality": "hd",
                "n": 1
            }
            
            response = requests.post(
                self.base_urls["dalle"],
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_url = result['data'][0]['url']
                return self._download_and_save_image(image_url, lesson_id, output_dir)
            else:
                print(f"❌ DALL-E API ошибка: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка DALL-E: {str(e)}")
            return False
    
    def generate_with_stability(self, prompt, lesson_id, output_dir="static/images"):
        """Генерация через Stability AI API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "text_prompts": [{"text": prompt}],
                "cfg_scale": 7,
                "height": 1024,
                "width": 1024,
                "samples": 1,
                "steps": 30
            }
            
            response = requests.post(
                self.base_urls["stability"],
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_data = result['artifacts'][0]['base64']
                image_bytes = io.BytesIO(image_data)
                return self._save_image_from_bytes(image_bytes, lesson_id, output_dir)
            else:
                print(f"❌ Stability AI ошибка: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка Stability AI: {str(e)}")
            return False
    
    def _download_and_save_image(self, image_url, lesson_id, output_dir):
        """Скачивает и сохраняет изображение"""
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            # Скачиваем изображение
            img_response = requests.get(image_url, timeout=30)
            if img_response.status_code == 200:
                # Открываем и изменяем размер
                img = Image.open(io.BytesIO(img_response.content))
                img = img.resize((400, 400), Image.Resampling.LANCZOS)
                
                # Сохраняем
                filename = f"{lesson_id}_cover.png"
                filepath = os.path.join(output_dir, filename)
                img.save(filepath, "PNG")
                
                print(f"✅ Создано: {filename}")
                return True
            else:
                print(f"❌ Ошибка скачивания для {lesson_id}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка сохранения {lesson_id}: {str(e)}")
            return False
    
    def _save_image_from_bytes(self, image_bytes, lesson_id, output_dir):
        """Сохраняет изображение из байтов"""
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            img = Image.open(image_bytes)
            img = img.resize((400, 400), Image.Resampling.LANCZOS)
            
            filename = f"{lesson_id}_cover.png"
            filepath = os.path.join(output_dir, filename)
            img.save(filepath, "PNG")
            
            print(f"✅ Создано: {filename}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка сохранения {lesson_id}: {str(e)}")
            return False

def create_enhanced_demo_images():
    """Создает улучшенные демо-изображения с текстом"""
    print("🎨 Создание улучшенных демо-изображений...")
    
    os.makedirs("static/images", exist_ok=True)
    
    # Загружаем данные об уроках
    with open("colorful_covers_data.json", 'r', encoding='utf-8') as f:
        covers_data = json.load(f)
    
    for lesson_id, data in covers_data.items():
        # Создаем изображение с градиентом
        img = Image.new('RGB', (400, 400), (50, 50, 50))
        draw = ImageDraw.Draw(img)
        
        # Создаем градиентный фон
        for i in range(400):
            ratio = i / 400
            r = int(50 + (200 - 50) * ratio)
            g = int(50 + (100 - 50) * ratio)
            b = int(50 + (150 - 50) * ratio)
            draw.line([(0, i), (400, i)], fill=(r, g, b))
        
        # Добавляем декоративные элементы
        for i in range(0, 400, 50):
            draw.ellipse([i, i, i+20, i+20], fill=(255, 255, 255, 50))
        
        # Добавляем текст
        try:
            title_font = ImageFont.truetype("arial.ttf", 16)
            subtitle_font = ImageFont.truetype("arial.ttf", 12)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        # Название урока
        title = data['title']
        if len(title) > 25:
            title = title[:22] + "..."
        
        draw.text((200, 150), title, fill=(255, 255, 255), font=title_font, anchor="mm")
        
        # Номер урока
        lesson_num = lesson_id.replace('lesson_', '')
        draw.text((200, 200), f"Урок {lesson_num}", fill=(255, 255, 255), font=subtitle_font, anchor="mm")
        
        # Тематический символ
        if "египет" in title.lower():
            draw.text((200, 250), "𓂀", fill=(255, 215, 0), font=title_font, anchor="mm")
        elif "месопотамия" in title.lower():
            draw.text((200, 250), "🏛️", fill=(255, 255, 255), font=title_font, anchor="mm")
        elif "финикия" in title.lower():
            draw.text((200, 250), "⛵", fill=(255, 255, 255), font=title_font, anchor="mm")
        elif "индия" in title.lower():
            draw.text((200, 250), "🐘", fill=(255, 255, 255), font=title_font, anchor="mm")
        elif "китай" in title.lower():
            draw.text((200, 250), "🐉", fill=(255, 255, 255), font=title_font, anchor="mm")
        else:
            draw.text((200, 250), "📚", fill=(255, 255, 255), font=title_font, anchor="mm")
        
        # Сохраняем
        filename = f"static/images/{lesson_id}_cover.png"
        img.save(filename, "PNG")
        print(f"✅ Создано: {filename}")

def main():
    """Основная функция"""
    print("🎨 Альтернативный генератор изображений для уроков истории")
    print("=" * 60)
    
    # Проверяем доступные API
    apis = {
        "dalle": os.getenv('OPENAI_API_KEY'),
        "stability": os.getenv('STABILITY_API_KEY'),
        "replicate": os.getenv('REPLICATE_API_KEY')
    }
    
    available_apis = [api for api, key in apis.items() if key]
    
    if available_apis:
        print(f"🔑 Найдены API ключи: {', '.join(available_apis)}")
        
        # Используем первый доступный API
        service = available_apis[0]
        api_key = apis[service]
        
        print(f"🚀 Используем {service.upper()} API...")
        
        generator = ImageGenerator(service, api_key)
        
        # Загружаем данные
        with open("colorful_covers_data.json", 'r', encoding='utf-8') as f:
            covers_data = json.load(f)
        
        success_count = 0
        for lesson_id, data in covers_data.items():
            print(f"\n📝 Генерация {lesson_id}: {data['title']}")
            
            if service == "dalle":
                success = generator.generate_with_dalle(data['prompt'], lesson_id)
            elif service == "stability":
                success = generator.generate_with_stability(data['prompt'], lesson_id)
            
            if success:
                success_count += 1
            
            time.sleep(2)  # Пауза между запросами
        
        print(f"\n🎉 Готово! Успешно создано {success_count} из {len(covers_data)} изображений")
        
    else:
        print("⚠️  API ключи не найдены")
        print("Создаем улучшенные демо-изображения...")
        create_enhanced_demo_images()
        
        print("\n💡 Для использования реальной генерации:")
        print("1. Получите API ключи:")
        print("   - OpenAI (DALL-E): https://platform.openai.com/")
        print("   - Stability AI: https://platform.stability.ai/")
        print("   - Replicate: https://replicate.com/")
        print("2. Установите переменные окружения:")
        print("   export OPENAI_API_KEY='your_key'")
        print("   export STABILITY_API_KEY='your_key'")
        print("   export REPLICATE_API_KEY='your_key'")
        print("3. Запустите скрипт снова")

if __name__ == "__main__":
    main()
