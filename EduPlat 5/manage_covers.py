#!/usr/bin/env python3
"""
Управление обложками для уроков истории
Удобный интерфейс для генерации и управления изображениями
"""

import os
import json
import sys
import subprocess

class CoverManager:
    """Менеджер обложек для уроков истории"""
    
    def __init__(self):
        self.covers_data_file = "colorful_covers_data.json"
        self.images_dir = "static/images"
        
    def show_menu(self):
        """Показывает главное меню"""
        print("\n" + "="*60)
        print("🎨 МЕНЕДЖЕР ОБЛОЖЕК ДЛЯ УРОКОВ ИСТОРИИ")
        print("="*60)
        print("1. 📝 Создать SVG-обложки (быстро, без API)")
        print("2. 🤖 Генерация с AI (требует API ключи)")
        print("3. 🔄 Заменить SVG на PNG (если есть AI-изображения)")
        print("4. 📊 Показать статистику обложек")
        print("5. 🧹 Очистить временные файлы")
        print("6. 🚀 Запустить приложение")
        print("7. ❌ Выход")
        print("="*60)
        
    def create_svg_covers(self):
        """Создает SVG-обложки"""
        print("\n🎨 Создание SVG-обложек...")
        try:
            subprocess.run([sys.executable, "create_svg_covers.py"], check=True)
            print("✅ SVG-обложки созданы успешно!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка создания SVG-обложек: {e}")
        except FileNotFoundError:
            print("❌ Файл create_svg_covers.py не найден!")
    
    def generate_with_ai(self):
        """Генерирует обложки с помощью AI"""
        print("\n🤖 Генерация с помощью AI...")
        
        # Проверяем API ключи
        api_keys = {
            "OPENAI_API_KEY": os.getenv('OPENAI_API_KEY'),
            "STABILITY_API_KEY": os.getenv('STABILITY_API_KEY'),
            "REPLICATE_API_KEY": os.getenv('REPLICATE_API_KEY'),
            "PERPLEXITY_API_KEY": os.getenv('PERPLEXITY_API_KEY')
        }
        
        available_apis = [api for api, key in api_keys.items() if key]
        
        if not available_apis:
            print("❌ API ключи не найдены!")
            print("Установите переменные окружения:")
            for api in api_keys:
                print(f"   export {api}='your_key'")
            return
        
        print(f"✅ Найдены API ключи: {', '.join(available_apis)}")
        
        try:
            subprocess.run([sys.executable, "auto_generate_images.py"], check=True)
            print("✅ AI-генерация завершена!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка AI-генерации: {e}")
        except FileNotFoundError:
            print("❌ Файл auto_generate_images.py не найден!")
    
    def replace_svg_with_png(self):
        """Заменяет SVG на PNG в data.py"""
        print("\n🔄 Замена SVG на PNG...")
        
        try:
            with open("data.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            # Заменяем .svg на .png
            content = content.replace("_cover.svg", "_cover.png")
            
            with open("data.py", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ data.py обновлен для использования PNG файлов")
            
        except Exception as e:
            print(f"❌ Ошибка обновления data.py: {e}")
    
    def show_statistics(self):
        """Показывает статистику обложек"""
        print("\n📊 СТАТИСТИКА ОБЛОЖЕК")
        print("-" * 40)
        
        # Подсчитываем файлы
        svg_count = 0
        png_count = 0
        
        if os.path.exists(self.images_dir):
            for file in os.listdir(self.images_dir):
                if file.endswith("_cover.svg"):
                    svg_count += 1
                elif file.endswith("_cover.png"):
                    png_count += 1
        
        print(f"📁 SVG-обложки: {svg_count}")
        print(f"📁 PNG-обложки: {png_count}")
        print(f"📁 Всего обложек: {svg_count + png_count}")
        
        # Проверяем data.py
        try:
            with open("data.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            if "_cover.svg" in content:
                print("📄 data.py использует: SVG")
            elif "_cover.png" in content:
                print("📄 data.py использует: PNG")
            else:
                print("📄 data.py: формат не определен")
                
        except Exception as e:
            print(f"❌ Ошибка чтения data.py: {e}")
    
    def clean_temp_files(self):
        """Очищает временные файлы"""
        print("\n🧹 Очистка временных файлов...")
        
        temp_files = [
            "lesson_covers_data.json",
            "colorful_covers_data.json",
            "generate_lesson_covers.py",
            "update_lesson_images.py",
            "create_lesson_covers.py",
            "create_simple_covers.py",
            "quick_generate.py"
        ]
        
        cleaned = 0
        for file in temp_files:
            if os.path.exists(file):
                try:
                    os.remove(file)
                    print(f"🗑️  Удален: {file}")
                    cleaned += 1
                except Exception as e:
                    print(f"❌ Ошибка удаления {file}: {e}")
        
        print(f"✅ Очищено {cleaned} временных файлов")
    
    def run_app(self):
        """Запускает приложение"""
        print("\n🚀 Запуск приложения...")
        try:
            subprocess.run([sys.executable, "app.py"], check=True)
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка запуска приложения: {e}")
        except KeyboardInterrupt:
            print("\n⏹️  Приложение остановлено")
    
    def run(self):
        """Основной цикл программы"""
        while True:
            self.show_menu()
            
            try:
                choice = input("\nВыберите действие (1-7): ").strip()
                
                if choice == "1":
                    self.create_svg_covers()
                elif choice == "2":
                    self.generate_with_ai()
                elif choice == "3":
                    self.replace_svg_with_png()
                elif choice == "4":
                    self.show_statistics()
                elif choice == "5":
                    self.clean_temp_files()
                elif choice == "6":
                    self.run_app()
                elif choice == "7":
                    print("\n👋 До свидания!")
                    break
                else:
                    print("❌ Неверный выбор! Попробуйте снова.")
                
                input("\nНажмите Enter для продолжения...")
                
            except KeyboardInterrupt:
                print("\n\n👋 До свидания!")
                break
            except Exception as e:
                print(f"\n❌ Ошибка: {e}")
                input("Нажмите Enter для продолжения...")

def main():
    """Главная функция"""
    print("🎨 Менеджер обложек для уроков истории")
    print("Версия 1.0")
    
    manager = CoverManager()
    manager.run()

if __name__ == "__main__":
    main()
