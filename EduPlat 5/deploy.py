#!/usr/bin/env python3
"""
Скрипт для развертывания EduPlat на различных платформах
"""

import os
import subprocess
import sys
import json

class EduPlatDeployer:
    """Класс для развертывания EduPlat"""
    
    def __init__(self):
        self.project_name = "eduplat-history"
        self.platforms = {
            "1": "Heroku",
            "2": "Railway", 
            "3": "Render",
            "4": "Vercel",
            "5": "Netlify",
            "6": "Replit"
        }
    
    def show_menu(self):
        """Показывает меню платформ"""
        print("\n" + "="*60)
        print("🚀 РАЗВЕРТЫВАНИЕ EDUPLAT")
        print("="*60)
        print("Выберите платформу для развертывания:")
        print("1. 🌟 Heroku (рекомендуется)")
        print("2. 🚂 Railway")
        print("3. 🎨 Render")
        print("4. ⚡ Vercel")
        print("5. 🌐 Netlify")
        print("6. 🔧 Replit")
        print("7. 📋 Показать инструкции для всех платформ")
        print("8. ❌ Выход")
        print("="*60)
    
    def check_requirements(self):
        """Проверяет готовность к развертыванию"""
        print("\n🔍 Проверка готовности к развертыванию...")
        
        required_files = [
            "app.py",
            "requirements.txt", 
            "Procfile",
            "runtime.txt",
            "data.py",
            "models.py",
            "routes.py",
            "static",
            "templates"
        ]
        
        missing_files = []
        for file in required_files:
            if not os.path.exists(file):
                missing_files.append(file)
        
        if missing_files:
            print(f"❌ Отсутствуют файлы: {', '.join(missing_files)}")
            return False
        
        print("✅ Все необходимые файлы найдены")
        return True
    
    def deploy_to_heroku(self):
        """Развертывание на Heroku"""
        print("\n🌟 Развертывание на Heroku...")
        
        # Проверяем наличие Heroku CLI
        try:
            subprocess.run(["heroku", "--version"], check=True, capture_output=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("❌ Heroku CLI не установлен!")
            print("Установите: https://devcenter.heroku.com/articles/heroku-cli")
            return False
        
        try:
            # Создаем приложение
            print("📱 Создание Heroku приложения...")
            subprocess.run(["heroku", "create", self.project_name], check=True)
            
            # Добавляем переменные окружения
            print("🔧 Настройка переменных окружения...")
            subprocess.run(["heroku", "config:set", "FLASK_ENV=production"], check=True)
            subprocess.run(["heroku", "config:set", "SESSION_SECRET=your_secret_key_here"], check=True)
            
            # Развертываем
            print("🚀 Развертывание...")
            subprocess.run(["git", "add", "."], check=True)
            subprocess.run(["git", "commit", "-m", "Deploy EduPlat"], check=True)
            subprocess.run(["git", "push", "heroku", "main"], check=True)
            
            print("✅ Развертывание завершено!")
            print(f"🌐 Ваше приложение: https://{self.project_name}.herokuapp.com")
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка развертывания: {e}")
            return False
        
        return True
    
    def deploy_to_railway(self):
        """Развертывание на Railway"""
        print("\n🚂 Развертывание на Railway...")
        
        print("📋 Инструкции для Railway:")
        print("1. Зайдите на https://railway.app/")
        print("2. Нажмите 'New Project'")
        print("3. Выберите 'Deploy from GitHub repo'")
        print("4. Подключите ваш репозиторий")
        print("5. Railway автоматически определит Flask приложение")
        print("6. Установите переменные окружения:")
        print("   - FLASK_ENV=production")
        print("   - SESSION_SECRET=your_secret_key_here")
        print("7. Нажмите 'Deploy'")
        
        return True
    
    def deploy_to_render(self):
        """Развертывание на Render"""
        print("\n🎨 Развертывание на Render...")
        
        print("📋 Инструкции для Render:")
        print("1. Зайдите на https://render.com/")
        print("2. Нажмите 'New +' -> 'Web Service'")
        print("3. Подключите ваш GitHub репозиторий")
        print("4. Настройки:")
        print("   - Build Command: pip install -r requirements.txt")
        print("   - Start Command: gunicorn app:app")
        print("   - Environment: Python 3")
        print("5. Добавьте переменные окружения:")
        print("   - FLASK_ENV=production")
        print("   - SESSION_SECRET=your_secret_key_here")
        print("6. Нажмите 'Create Web Service'")
        
        return True
    
    def deploy_to_vercel(self):
        """Развертывание на Vercel"""
        print("\n⚡ Развертывание на Vercel...")
        
        # Создаем vercel.json
        vercel_config = {
            "version": 2,
            "builds": [
                {
                    "src": "app.py",
                    "use": "@vercel/python"
                }
            ],
            "routes": [
                {
                    "src": "/(.*)",
                    "dest": "app.py"
                }
            ]
        }
        
        with open("vercel.json", "w") as f:
            json.dump(vercel_config, f, indent=2)
        
        print("📋 Инструкции для Vercel:")
        print("1. Установите Vercel CLI: npm i -g vercel")
        print("2. Запустите: vercel")
        print("3. Следуйте инструкциям")
        print("4. Файл vercel.json создан автоматически")
        
        return True
    
    def deploy_to_netlify(self):
        """Развертывание на Netlify"""
        print("\n🌐 Развертывание на Netlify...")
        
        print("📋 Инструкции для Netlify:")
        print("1. Зайдите на https://netlify.com/")
        print("2. Нажмите 'New site from Git'")
        print("3. Подключите ваш репозиторий")
        print("4. Настройки сборки:")
        print("   - Build command: pip install -r requirements.txt && python app.py")
        print("   - Publish directory: /")
        print("5. Добавьте переменные окружения в настройках")
        print("6. Нажмите 'Deploy site'")
        
        return True
    
    def deploy_to_replit(self):
        """Развертывание на Replit"""
        print("\n🔧 Развертывание на Replit...")
        
        print("📋 Инструкции для Replit:")
        print("1. Зайдите на https://replit.com/")
        print("2. Нажмите 'Create Repl'")
        print("3. Выберите 'Import from GitHub'")
        print("4. Вставьте URL вашего репозитория")
        print("5. Replit автоматически определит Python проект")
        print("6. Установите переменные окружения в Secrets")
        print("7. Нажмите 'Run' для запуска")
        
        return True
    
    def show_all_instructions(self):
        """Показывает инструкции для всех платформ"""
        print("\n📋 ИНСТРУКЦИИ ДЛЯ ВСЕХ ПЛАТФОРМ")
        print("="*60)
        
        platforms_info = {
            "Heroku": {
                "url": "https://heroku.com/",
                "pros": "Простота, автоматическое развертывание",
                "cons": "Ограниченное время работы на бесплатном плане"
            },
            "Railway": {
                "url": "https://railway.app/",
                "pros": "Быстрое развертывание, хорошая производительность",
                "cons": "Новая платформа"
            },
            "Render": {
                "url": "https://render.com/",
                "pros": "Бесплатный хостинг, простота",
                "cons": "Медленный старт приложений"
            },
            "Vercel": {
                "url": "https://vercel.com/",
                "pros": "Отличная производительность, CDN",
                "cons": "Больше подходит для статических сайтов"
            },
            "Netlify": {
                "url": "https://netlify.com/",
                "pros": "Простота, хорошая интеграция с Git",
                "cons": "Больше подходит для статических сайтов"
            },
            "Replit": {
                "url": "https://replit.com/",
                "pros": "Встроенная IDE, простота",
                "cons": "Ограничения на бесплатном плане"
            }
        }
        
        for platform, info in platforms_info.items():
            print(f"\n🌟 {platform}")
            print(f"   URL: {info['url']}")
            print(f"   ✅ Плюсы: {info['pros']}")
            print(f"   ❌ Минусы: {info['cons']}")
    
    def run(self):
        """Основной цикл программы"""
        if not self.check_requirements():
            print("❌ Приложение не готово к развертыванию!")
            return
        
        while True:
            self.show_menu()
            
            try:
                choice = input("\nВыберите платформу (1-8): ").strip()
                
                if choice == "1":
                    self.deploy_to_heroku()
                elif choice == "2":
                    self.deploy_to_railway()
                elif choice == "3":
                    self.deploy_to_render()
                elif choice == "4":
                    self.deploy_to_vercel()
                elif choice == "5":
                    self.deploy_to_netlify()
                elif choice == "6":
                    self.deploy_to_replit()
                elif choice == "7":
                    self.show_all_instructions()
                elif choice == "8":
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
    print("🚀 Развертывание EduPlat")
    print("Версия 1.0")
    
    deployer = EduPlatDeployer()
    deployer.run()

if __name__ == "__main__":
    main()
