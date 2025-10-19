#!/usr/bin/env python3
"""
Автоматическое развертывание EduPlat на публичном хостинге
"""

import webbrowser
import time

def show_railway_guide():
    """Показывает пошаговое руководство для Railway"""
    print("🚂 ПОШАГОВОЕ РАЗВЕРТЫВАНИЕ НА RAILWAY")
    print("="*50)
    print()
    print("📍 ШАГ 1: Откройте Railway")
    print("1. 🌐 Перейдите на: https://railway.app/")
    print("2. 📝 Нажмите 'Login' и войдите через GitHub")
    print("3. 🆕 Нажмите 'New Project'")
    print()
    print("📍 ШАГ 2: Подключите GitHub репозиторий")
    print("4. 🔗 Выберите 'Deploy from GitHub repo'")
    print("5. 🔍 Найдите репозиторий: angelinchiktttom/virtuoso")
    print("6. ✅ Выберите его и нажмите 'Deploy'")
    print()
    print("📍 ШАГ 3: Настройка проекта")
    print("7. ⚙️ Railway автоматически определит Python приложение")
    print("8. 🔧 В настройках проекта добавьте переменные окружения:")
    print("   • FLASK_ENV=production")
    print("   • SESSION_SECRET=eduplat_secret_key_2024")
    print()
    print("📍 ШАГ 4: Получите публичный URL")
    print("9. 🌐 Railway автоматически развернет приложение")
    print("10. 📋 Скопируйте URL вашего приложения")
    print("11. 🎉 Ваш сайт будет доступен в интернете!")
    print()
    print("⏱️ ВРЕМЯ РАЗВЕРТЫВАНИЯ: 2-3 минуты")
    print("💰 СТОИМОСТЬ: Бесплатно до 500 часов в месяц")
    print()

def show_heroku_guide():
    """Показывает пошаговое руководство для Heroku"""
    print("🌟 ПОШАГОВОЕ РАЗВЕРТЫВАНИЕ НА HEROKU")
    print("="*45)
    print()
    print("📍 ШАГ 1: Установите Heroku CLI")
    print("1. 💻 Скачайте: https://devcenter.heroku.com/articles/heroku-cli")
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
    print("⏱️ ВРЕМЯ РАЗВЕРТЫВАНИЯ: 3-5 минут")
    print("💰 СТОИМОСТЬ: Бесплатный план (с ограничениями)")
    print()

def show_render_guide():
    """Показывает пошаговое руководство для Render"""
    print("🎨 ПОШАГОВОЕ РАЗВЕРТЫВАНИЕ НА RENDER")
    print("="*45)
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
    print("⏱️ ВРЕМЯ РАЗВЕРТЫВАНИЯ: 2-4 минуты")
    print("💰 СТОИМОСТЬ: Бесплатный план")
    print()

def show_vercel_guide():
    """Показывает пошаговое руководство для Vercel"""
    print("⚡ ПОШАГОВОЕ РАЗВЕРТЫВАНИЕ НА VERCEL")
    print("="*45)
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
    print("⏱️ ВРЕМЯ РАЗВЕРТЫВАНИЯ: 1-2 минуты")
    print("💰 СТОИМОСТЬ: Бесплатный план")
    print()

def show_project_summary():
    """Показывает сводку проекта"""
    print("📋 СВОДКА ПРОЕКТА EDUPLAT")
    print("="*30)
    print("📁 Название: EduPlat - Интерактивная платформа обучения истории")
    print("🔗 GitHub: https://github.com/angelinchiktttom/virtuoso")
    print("🐍 Язык: Python (Flask)")
    print("📦 Размер: ~244KB (оптимизирован)")
    print("🎯 Тип: Веб-приложение")
    print()
    print("📁 ГОТОВЫЕ ФАЙЛЫ ДЛЯ РАЗВЕРТЫВАНИЯ:")
    print("✅ requirements.txt - зависимости Python")
    print("✅ Procfile - команда запуска (Heroku)")
    print("✅ runtime.txt - версия Python")
    print("✅ railway.json - конфигурация Railway")
    print("✅ app.py - основное приложение")
    print("✅ static/ - статические файлы (CSS, JS, изображения)")
    print("✅ templates/ - HTML шаблоны")
    print("✅ .gitignore - игнорируемые файлы")
    print("✅ LICENSE - лицензия MIT")
    print()

def show_platform_comparison():
    """Показывает сравнение платформ"""
    print("🔍 СРАВНЕНИЕ ПЛАТФОРМ ХОСТИНГА")
    print("="*40)
    print()
    print("🚂 RAILWAY:")
    print("   ✅ Рекомендуется для Python")
    print("   ✅ Автоматическое определение типа приложения")
    print("   ✅ Простая настройка")
    print("   ✅ Бесплатно до 500 часов/месяц")
    print("   ⏱️ Время: 2-3 минуты")
    print()
    print("🌟 HEROKU:")
    print("   ✅ Популярная платформа")
    print("   ✅ Много документации")
    print("   ✅ Бесплатный план (с ограничениями)")
    print("   ⏱️ Время: 3-5 минут")
    print()
    print("🎨 RENDER:")
    print("   ✅ Современный интерфейс")
    print("   ✅ Хорошо подходит для Python")
    print("   ✅ Бесплатный план")
    print("   ⏱️ Время: 2-4 минуты")
    print()
    print("⚡ VERCEL:")
    print("   ✅ Очень быстрый")
    print("   ✅ Отлично для статических сайтов")
    print("   ✅ Бесплатный план")
    print("   ⏱️ Время: 1-2 минуты")
    print()

def main():
    """Главная функция"""
    print("🌐 АВТОМАТИЧЕСКОЕ РАЗВЕРТЫВАНИЕ EDUPLAT")
    print("Версия 1.0 - Публичный хостинг")
    print()
    
    # Показываем сводку проекта
    show_project_summary()
    
    # Показываем сравнение платформ
    show_platform_comparison()
    
    print("🎯 РЕКОМЕНДАЦИЯ: Railway (лучше всего для Python)")
    print("="*55)
    print()
    
    # Показываем руководство для Railway
    show_railway_guide()
    
    print("🌐 ОТКРЫТИЕ RAILWAY В БРАУЗЕРЕ...")
    webbrowser.open("https://railway.app/")
    print("✅ Railway открыт в браузере")
    
    print("\n" + "="*60)
    print("📋 АЛЬТЕРНАТИВНЫЕ ПЛАТФОРМЫ:")
    print("="*60)
    
    # Показываем альтернативные платформы
    show_heroku_guide()
    print("\n" + "="*60)
    show_render_guide()
    print("\n" + "="*60)
    show_vercel_guide()
    
    print("\n🎉 ГОТОВО! Выберите любую платформу выше")
    print("🌐 Ваш сайт EduPlat будет доступен в интернете!")
    print("📱 После развертывания вы получите публичный URL")

if __name__ == "__main__":
    main()


