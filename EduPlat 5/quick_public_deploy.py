#!/usr/bin/env python3
"""
Быстрое развертывание EduPlat на публичном хостинге
"""

import os
import webbrowser
import time

class PublicDeployer:
    def __init__(self):
        self.project_name = "EduPlat"
        self.github_repo = "https://github.com/angelinchiktttom/virtuoso"
        
    def show_deployment_options(self):
        """Показывает варианты развертывания"""
        print("🌐 РАЗВЕРТЫВАНИЕ EDUPLAT НА ПУБЛИЧНОМ ХОСТИНГЕ")
        print("="*60)
        print()
        print("🚀 РЕКОМЕНДУЕМЫЕ ПЛАТФОРМЫ:")
        print()
        print("1. 🚂 RAILWAY (РЕКОМЕНДУЕТСЯ)")
        print("   ✅ Бесплатно до 500 часов в месяц")
        print("   ✅ Автоматическое развертывание из GitHub")
        print("   ✅ Простая настройка")
        print("   ✅ Время развертывания: 2-3 минуты")
        print()
        print("2. 🌟 HEROKU")
        print("   ✅ Популярная платформа")
        print("   ✅ Бесплатный план (с ограничениями)")
        print("   ✅ Время развертывания: 3-5 минут")
        print()
        print("3. 🎨 RENDER")
        print("   ✅ Современный интерфейс")
        print("   ✅ Бесплатный план")
        print("   ✅ Время развертывания: 2-4 минуты")
        print()
        print("4. ⚡ VERCEL")
        print("   ✅ Очень быстрый")
        print("   ✅ Отлично для статических сайтов")
        print("   ✅ Время развертывания: 1-2 минуты")
        print()
        
    def show_railway_instructions(self):
        """Показывает инструкции для Railway"""
        print("🚂 РАЗВЕРТЫВАНИЕ НА RAILWAY")
        print("="*40)
        print()
        print("📍 ШАГ 1: Откройте Railway")
        print("1. 🌐 Перейдите на: https://railway.app/")
        print("2. 📝 Нажмите 'Login' и войдите через GitHub")
        print("3. 🆕 Нажмите 'New Project'")
        print()
        print("📍 ШАГ 2: Подключите GitHub")
        print("4. 🔗 Выберите 'Deploy from GitHub repo'")
        print("5. 🔍 Найдите репозиторий: angelinchiktttom/virtuoso")
        print("6. ✅ Выберите его и нажмите 'Deploy'")
        print()
        print("📍 ШАГ 3: Настройка")
        print("7. ⚙️ Railway автоматически определит Python приложение")
        print("8. 🔧 В настройках проекта добавьте переменные:")
        print("   • FLASK_ENV=production")
        print("   • SESSION_SECRET=eduplat_secret_key_2024")
        print()
        print("📍 ШАГ 4: Получите URL")
        print("9. 🌐 Railway автоматически развернет приложение")
        print("10. 📋 Скопируйте URL вашего приложения")
        print("11. 🎉 Ваш сайт будет доступен в интернете!")
        print()
        
    def show_heroku_instructions(self):
        """Показывает инструкции для Heroku"""
        print("🌟 РАЗВЕРТЫВАНИЕ НА HEROKU")
        print("="*35)
        print()
        print("📍 ШАГ 1: Установите Heroku CLI")
        print("1. 💻 Установите: https://devcenter.heroku.com/articles/heroku-cli")
        print("2. 🔑 Войдите: heroku login")
        print()
        print("📍 ШАГ 2: Создайте приложение")
        print("3. 🆕 Создайте: heroku create eduplat-history")
        print("4. 🔗 Подключите GitHub: heroku git:remote -a eduplat-history")
        print()
        print("📍 ШАГ 3: Развертывание")
        print("5. 📤 Загрузите: git push heroku main")
        print("6. 🌐 Откройте: heroku open")
        print()
        
    def show_render_instructions(self):
        """Показывает инструкции для Render"""
        print("🎨 РАЗВЕРТЫВАНИЕ НА RENDER")
        print("="*35)
        print()
        print("📍 ШАГ 1: Откройте Render")
        print("1. 🌐 Перейдите на: https://render.com/")
        print("2. 📝 Войдите через GitHub")
        print("3. 🆕 Нажмите 'New +' -> 'Web Service'")
        print()
        print("📍 ШАГ 2: Подключите репозиторий")
        print("4. 🔗 Выберите 'Build and deploy from a Git repository'")
        print("5. 🔍 Найдите: angelinchiktttom/virtuoso")
        print("6. ✅ Выберите его")
        print()
        print("📍 ШАГ 3: Настройка")
        print("7. 📝 Название: eduplat-history")
        print("8. 🐍 Runtime: Python 3")
        print("9. 🔧 Build Command: pip install -r requirements.txt")
        print("10. 🚀 Start Command: gunicorn app:app")
        print()
        print("📍 ШАГ 4: Переменные окружения")
        print("11. ⚙️ Добавьте переменные:")
        print("    • FLASK_ENV=production")
        print("    • SESSION_SECRET=eduplat_secret_key_2024")
        print("12. 🎉 Нажмите 'Create Web Service'")
        print()
        
    def show_vercel_instructions(self):
        """Показывает инструкции для Vercel"""
        print("⚡ РАЗВЕРТЫВАНИЕ НА VERCEL")
        print("="*35)
        print()
        print("📍 ШАГ 1: Откройте Vercel")
        print("1. 🌐 Перейдите на: https://vercel.com/")
        print("2. 📝 Войдите через GitHub")
        print("3. 🆕 Нажмите 'New Project'")
        print()
        print("📍 ШАГ 2: Подключите репозиторий")
        print("4. 🔍 Найдите: angelinchiktttom/virtuoso")
        print("5. ✅ Выберите его")
        print()
        print("📍 ШАГ 3: Настройка")
        print("6. 🐍 Framework: Other")
        print("7. 🔧 Build Command: pip install -r requirements.txt")
        print("8. 🚀 Output Directory: .")
        print("9. 🎉 Нажмите 'Deploy'")
        print()
        
    def open_railway(self):
        """Открывает Railway"""
        print("🚂 Открытие Railway...")
        webbrowser.open("https://railway.app/")
        print("✅ Railway открыт в браузере")
        
    def open_heroku(self):
        """Открывает Heroku"""
        print("🌟 Открытие Heroku...")
        webbrowser.open("https://heroku.com/")
        print("✅ Heroku открыт в браузере")
        
    def open_render(self):
        """Открывает Render"""
        print("🎨 Открытие Render...")
        webbrowser.open("https://render.com/")
        print("✅ Render открыт в браузере")
        
    def open_vercel(self):
        """Открывает Vercel"""
        print("⚡ Открытие Vercel...")
        webbrowser.open("https://vercel.com/")
        print("✅ Vercel открыт в браузере")
        
    def show_project_info(self):
        """Показывает информацию о проекте"""
        print("\n📋 ИНФОРМАЦИЯ О ПРОЕКТЕ")
        print("="*30)
        print(f"📁 Название: {self.project_name}")
        print(f"🔗 GitHub: {self.github_repo}")
        print("🐍 Язык: Python (Flask)")
        print("📦 Размер: ~244KB (оптимизирован)")
        print("🎯 Тип: Веб-приложение")
        print()
        print("📁 ФАЙЛЫ ДЛЯ РАЗВЕРТЫВАНИЯ:")
        print("✅ requirements.txt - зависимости Python")
        print("✅ Procfile - команда запуска (Heroku)")
        print("✅ runtime.txt - версия Python")
        print("✅ railway.json - конфигурация Railway")
        print("✅ app.py - основное приложение")
        print("✅ static/ - статические файлы")
        print("✅ templates/ - HTML шаблоны")
        print()
        
    def run(self):
        """Главная функция"""
        print("🌐 Развертывание EduPlat на публичном хостинге")
        print("Версия 1.0")
        print()
        
        # Показываем информацию о проекте
        self.show_project_info()
        
        # Показываем варианты развертывания
        self.show_deployment_options()
        
        print("🎯 ВЫБЕРИТЕ ПЛАТФОРМУ ДЛЯ РАЗВЕРТЫВАНИЯ:")
        print("="*50)
        print("1. 🚂 Railway (РЕКОМЕНДУЕТСЯ)")
        print("2. 🌟 Heroku")
        print("3. 🎨 Render")
        print("4. ⚡ Vercel")
        print("5. 📋 Показать все инструкции")
        print()
        
        choice = input("Введите номер (1-5): ").strip()
        
        if choice == "1":
            self.show_railway_instructions()
            self.open_railway()
        elif choice == "2":
            self.show_heroku_instructions()
            self.open_heroku()
        elif choice == "3":
            self.show_render_instructions()
            self.open_render()
        elif choice == "4":
            self.show_vercel_instructions()
            self.open_vercel()
        elif choice == "5":
            self.show_railway_instructions()
            print("\n" + "="*60 + "\n")
            self.show_heroku_instructions()
            print("\n" + "="*60 + "\n")
            self.show_render_instructions()
            print("\n" + "="*60 + "\n")
            self.show_vercel_instructions()
        else:
            print("❌ Неверный выбор. Показываю Railway (рекомендуется)...")
            self.show_railway_instructions()
            self.open_railway()
            
        print("\n🎉 ГОТОВО! Следуйте инструкциям выше")
        print("🌐 Ваш сайт будет доступен в интернете через несколько минут!")

if __name__ == "__main__":
    deployer = PublicDeployer()
    deployer.run()


