#!/usr/bin/env python3
"""
Автоматическая генерация изображений для уроков истории
Поддерживает различные AI-сервисы
"""

import os
import json
import requests
import time
import subprocess
import sys

class AutoImageGenerator:
    """Автоматический генератор изображений"""
    
    def __init__(self):
        self.api_keys = {
            "openai": os.getenv('OPENAI_API_KEY'),
            "stability": os.getenv('STABILITY_API_KEY'),
            "replicate": os.getenv('REPLICATE_API_KEY'),
            "perplexity": os.getenv('PERPLEXITY_API_KEY')
        }
        
        self.available_services = [service for service, key in self.api_keys.items() if key]
        
    def check_services(self):
        """Проверяет доступные сервисы"""
        print("🔍 Проверка доступных AI-сервисов...")
        
        for service, key in self.api_keys.items():
            if key:
                print(f"✅ {service.upper()}: API ключ найден")
            else:
                print(f"❌ {service.upper()}: API ключ не найден")
        
        return self.available_services
    
    def generate_with_openai(self, prompt, lesson_id):
        """Генерация через OpenAI DALL-E"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_keys['openai']}",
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
                "https://api.openai.com/v1/images/generations",
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_url = result['data'][0]['url']
                return self._download_image(image_url, lesson_id)
            else:
                print(f"❌ OpenAI API ошибка: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка OpenAI: {str(e)}")
            return False
    
    def generate_with_stability(self, prompt, lesson_id):
        """Генерация через Stability AI"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_keys['stability']}",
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
                "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
                headers=headers,
                json=data,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_data = result['artifacts'][0]['base64']
                return self._save_base64_image(image_data, lesson_id)
            else:
                print(f"❌ Stability AI ошибка: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка Stability AI: {str(e)}")
            return False
    
    def _download_image(self, image_url, lesson_id):
        """Скачивает изображение по URL"""
        try:
            os.makedirs("static/images", exist_ok=True)
            
            response = requests.get(image_url, timeout=30)
            if response.status_code == 200:
                filename = f"static/images/{lesson_id}_cover.png"
                with open(filename, "wb") as f:
                    f.write(response.content)
                print(f"✅ Создано: {filename}")
                return True
            else:
                print(f"❌ Ошибка скачивания для {lesson_id}")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка сохранения {lesson_id}: {str(e)}")
            return False
    
    def _save_base64_image(self, image_data, lesson_id):
        """Сохраняет изображение из base64"""
        try:
            import base64
            os.makedirs("static/images", exist_ok=True)
            
            image_bytes = base64.b64decode(image_data)
            filename = f"static/images/{lesson_id}_cover.png"
            with open(filename, "wb") as f:
                f.write(image_bytes)
            print(f"✅ Создано: {filename}")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка сохранения {lesson_id}: {str(e)}")
            return False
    
    def generate_all_images(self):
        """Генерирует все изображения"""
        if not self.available_services:
            print("❌ Нет доступных AI-сервисов!")
            print("Установите API ключи:")
            print("export OPENAI_API_KEY='your_key'")
            print("export STABILITY_API_KEY='your_key'")
            print("export REPLICATE_API_KEY='your_key'")
            return
        
        # Загружаем данные
        with open("colorful_covers_data.json", 'r', encoding='utf-8') as f:
            covers_data = json.load(f)
        
        print(f"🚀 Начинаем генерацию {len(covers_data)} изображений...")
        print(f"Используем сервис: {self.available_services[0].upper()}")
        
        success_count = 0
        for lesson_id, data in covers_data.items():
            print(f"\n📝 Генерация {lesson_id}: {data['title']}")
            
            # Выбираем первый доступный сервис
            service = self.available_services[0]
            
            if service == "openai":
                success = self.generate_with_openai(data['prompt'], lesson_id)
            elif service == "stability":
                success = self.generate_with_stability(data['prompt'], lesson_id)
            else:
                print(f"❌ Сервис {service} пока не поддерживается")
                success = False
            
            if success:
                success_count += 1
            
            # Пауза между запросами
            time.sleep(3)
        
        print(f"\n🎉 Готово! Успешно создано {success_count} из {len(covers_data)} изображений")
        
        # Обновляем data.py для использования PNG
        if success_count > 0:
            self._update_data_file()
    
    def _update_data_file(self):
        """Обновляет data.py для использования PNG файлов"""
        try:
            with open("data.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            # Заменяем .svg на .png
            content = content.replace("_cover.svg", "_cover.png")
            
            with open("data.py", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ Обновлен data.py для использования PNG файлов")
            
        except Exception as e:
            print(f"❌ Ошибка обновления data.py: {str(e)}")

def install_requirements():
    """Устанавливает необходимые зависимости"""
    print("📦 Установка зависимостей...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "requests", "pillow"])
        print("✅ Зависимости установлены")
    except Exception as e:
        print(f"❌ Ошибка установки зависимостей: {str(e)}")

def main():
    """Основная функция"""
    print("🤖 Автоматический генератор изображений для уроков истории")
    print("=" * 60)
    
    # Устанавливаем зависимости
    install_requirements()
    
    # Создаем генератор
    generator = AutoImageGenerator()
    
    # Проверяем сервисы
    available_services = generator.check_services()
    
    if available_services:
        print(f"\n🚀 Найдены доступные сервисы: {', '.join(available_services)}")
        generator.generate_all_images()
    else:
        print("\n⚠️  Нет доступных AI-сервисов")
        print("Создаем SVG-обложки как альтернативу...")
        
        # Запускаем создание SVG
        subprocess.run([sys.executable, "create_svg_covers.py"])

if __name__ == "__main__":
    main()
